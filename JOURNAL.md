## 2026-12-11

- Wrote `learning/modbus/snapshot.py`: converts raw Modbus register values
  into engineering values (voltage, current, frequency, ...).
- Learned: Modbus registers hold 16-bit integers, so decimals are stored
  scaled (4000 → 400.0 V). Values above 65535 use two registers:
  `value = high * 65536 + low`.
- Next: read these values from a real Modbus server instead of typing them.

## 2026-12-16

-Wrote `scr/read.once.py`: Control about threshold alarms
-Learned: make system read, convert and interpret (status + alarms)

## 2026-12-18

- Added the missing `else` so the overall check prints `CHECK`.
- Tested with `--scenario overheat`: status became FAULT, my alarm `HIGH TEMP` triggered and `Overall: CHECK` appeared.
- The last register (11) showed `2`, which is the device's own high-temperature alarm bit. Next I want to decode it and compare it with my own alarms.
- Next: read several times with a `for` loop and `time.sleep`, then decode the alarm bits with `&`.
 