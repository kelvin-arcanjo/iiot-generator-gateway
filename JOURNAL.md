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

## 2026-12-21

## Focus
Python control flow, timed polling loops, cleanup guarantees, and error handling applied to `pymodbus` generator telemetry (`learning/python/raise_system_exit.py`).

## Concepts Learned

| Concept | What it does | Key rule |
| :--- | :--- | :--- |
| **`for` loop** | Iterates item by item over sequences (`list`, `str`, `dict`, `range`) | Use `enumerate()` or `range(len(items))` when the index is needed |
| **`range(start, stop, step)`** | Generates integers lazily | `stop` is never included (`range(5)` produces `0, 1, 2, 3, 4`) |
| **`time.sleep(seconds)`** | Pauses the current thread in seconds (`int` or `float`) | Requires `import time`; guard with `if number < total - 1:` to skip trailing sleep |
| **`break`** | Stops the loop immediately | Ignores the current item and every remaining item |
| **`continue`** | Skips only the current iteration | Moves directly to the next item in the loop |
| **`try ... finally`** | Guarantees cleanup runs on exit | `finally` executes after normal completion, exceptions, `break`, `continue`, or `SystemExit` |
| **`response.isError()`** | `pymodbus` response method (not built-in) | Checks protocol-level Modbus error responses; `try / except` catches transport/connection exceptions |
| **`raise SystemExit(msg)`** | Built-in Python exception (no `import` needed) | Prints `msg` to `stderr` and exits with code `1` without a long traceback (`sys.exit()` wraps this) |

 