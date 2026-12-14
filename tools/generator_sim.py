"""Simulated diesel generator: a Modbus TCP server (the "device").

Treat this file as a black box, like a real device. Your gateway talks to it
over Modbus TCP and must NOT import anything from here.

Run:   python generator_sim.py                      (port 5020, scenario normal)
       python generator_sim.py --scenario fuel-theft
       python generator_sim.py --scenario overheat

Modbus TCP, unit id 1, holding registers (function code 03), zero-based:

  0  STATUS        0 stopped, 1 running, 2 fault
  1  VOLTAGE       x0.1   V
  2  CURRENT       x0.1   A
  3  FREQUENCY     x0.01  Hz
  4  POWER_KW      x0.1   kW
  5  RPM           x1     rpm
  6  COOLANT_TEMP  x0.1   degC
  7  OIL_PRESSURE  x0.01  bar
  8  FUEL_LEVEL    x0.1   %
  9  RUN_HOURS_HI  } 32-bit value, x0.1 h: hours = (hi * 65536 + lo) / 10
  10 RUN_HOURS_LO  }
  11 ALARMS        bit field: bit0 low fuel, bit1 high temp,
                   bit2 low oil pressure, bit3 fuel drop (latched 30 s)

Needs: pip install "pymodbus>=3.12"
"""
from __future__ import annotations

import argparse
import asyncio
import logging
import math
import random
from functools import partial

from pymodbus.server import StartAsyncTcpServer
from pymodbus.simulator import DataType, SimData, SimDevice

REGISTER_COUNT = 12
LOW_FUEL_PCT, HIGH_TEMP_C, LOW_OIL_BAR = 20.0, 95.0, 1.5
FUEL_DROP_PCT_PER_TICK, FUEL_DROP_LATCH_S = 2.0, 30.0

log = logging.getLogger("generator_sim")


class Generator:
    """Physics-lite model. No Modbus in here."""

    def __init__(self, scenario: str = "normal") -> None:
        self.scenario = scenario
        self.t = 0.0
        self.fuel = 85.0
        self.coolant = 40.0
        self.run_hours = 120.0
        self.alarms = 0
        self._prev_fuel = self.fuel
        self._fuel_drop_until = -1.0
        self._rng = random.Random()

    def _load(self) -> float:
        return 0.55 + 0.25 * math.sin(self.t / 60.0)

    def _oil(self) -> float:
        return 4.2 - 0.02 * max(0.0, self.coolant - 70.0) + self._rng.uniform(-0.05, 0.05)

    def step(self, dt: float = 1.0) -> None:
        self.t += dt
        self._prev_fuel = self.fuel
        load = self._load()
        self.fuel = max(0.0, self.fuel - 0.004 * load * dt)
        self.run_hours += dt / 3600.0
        target = 70.0 + 18.0 * load
        if self.scenario == "overheat" and self.t > 30:
            target = 110.0
        self.coolant += (target - self.coolant) * 0.03 * dt + self._rng.uniform(-0.05, 0.05)
        if self.scenario == "fuel-theft" and 40 <= self.t < 41:
            self.fuel = max(0.0, self.fuel - 8.0)
        self.alarms = self._alarms()

    def _alarms(self) -> int:
        a = 0
        if self.fuel < LOW_FUEL_PCT:
            a |= 1 << 0
        if self.coolant > HIGH_TEMP_C:
            a |= 1 << 1
        if self._oil() < LOW_OIL_BAR:
            a |= 1 << 2
        if self._prev_fuel - self.fuel >= FUEL_DROP_PCT_PER_TICK:
            self._fuel_drop_until = self.t + FUEL_DROP_LATCH_S
        if self.t < self._fuel_drop_until:
            a |= 1 << 3
        return a

    def registers(self) -> list[int]:
        load = self._load()
        power = 100.0 * load
        current = (power * 1000) / (math.sqrt(3) * 400.0 * 0.85)
        hours10 = int(self.run_hours * 10)
        status = 2 if self.alarms & 0b0110 else 1
        regs = [0] * REGISTER_COUNT
        regs[0] = status
        regs[1] = int((400.0 + self._rng.uniform(-2, 2)) * 10)
        regs[2] = int(current * 10)
        regs[3] = int((50.0 + self._rng.uniform(-0.1, 0.1)) * 100)
        regs[4] = int(power * 10)
        regs[5] = 1500 + self._rng.randint(-5, 5)
        regs[6] = int(self.coolant * 10)
        regs[7] = int(self._oil() * 100)
        regs[8] = int(self.fuel * 10)
        regs[9] = (hours10 >> 16) & 0xFFFF
        regs[10] = hours10 & 0xFFFF
        regs[11] = self.alarms
        return regs


async def on_access(gen: Generator, function_code, start_address, address, count,
                    current_registers, set_values):
    """Runs on every request: refresh the registers from the live model."""
    regs = gen.registers()
    for i in range(len(current_registers)):
        addr = start_address + i
        if 0 <= addr < len(regs):
            current_registers[i] = regs[addr]
    return None


async def tick_loop(gen: Generator, tick: float) -> None:
    while True:
        gen.step(tick)
        await asyncio.sleep(tick)


async def main(host: str, port: int, scenario: str, tick: float) -> None:
    gen = Generator(scenario)
    device = SimDevice(
        id=1,
        simdata=[SimData(0, count=REGISTER_COUNT, values=0, datatype=DataType.REGISTERS)],
        action=partial(on_access, gen),
    )
    log.info("Generator simulator on %s:%d (scenario=%s)", host, port, scenario)
    ticker = asyncio.create_task(tick_loop(gen, tick))
    try:
        await StartAsyncTcpServer(context=device, address=(host, port))
    finally:
        ticker.cancel()


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Modbus TCP diesel generator simulator")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=5020)
    p.add_argument("--scenario", choices=["normal", "fuel-theft", "overheat"], default="normal")
    p.add_argument("--tick", type=float, default=1.0, help="seconds per simulation step")
    args = p.parse_args()
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main(args.host, args.port, args.scenario, args.tick))
