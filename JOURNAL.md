## 2026-12-11

- Wrote `learning/modbus/snapshot.py`: converts raw Modbus register values
  into engineering values (voltage, current, frequency, ...).
- Learned: Modbus registers hold 16-bit integers, so decimals are stored
  scaled (4000 → 400.0 V). Values above 65535 use two registers:
  `value = high * 65536 + low`.
- Next: read these values from a real Modbus server instead of typing them.