import time

from pymodbus.client import ModbusTcpClient

readings = 5

# Create a Modbus TCP client and connect to the server...

client = ModbusTcpClient("127.0.0.1", port=5020)

if not client.connect():
    raise SystemExit("Cannot connect to 127.0.0.1:5020. Is the simulator running?")

try:
    for number in range(readings):
        print(f"Reading {number + 1} of {readings}")
        print("Generator snapshot") 
        print("-" * 18)

        response = client.read_holding_registers(0, count=12, device_id=1)
        if response.isError(): # isError is a Pymodbus response method
            print(f"Modbus read error: {response}")
            if number < readings - 1:
                time.sleep(1)
            continue

        registers = response.registers
        print("Raw register values:", registers)

        # Positions on the list...

        raw_status = registers[0]
        raw_voltage = registers[1]
        raw_current = registers[2]
        raw_frequency = registers[3]
        raw_power = registers[4]
        raw_speed = registers[5]
        raw_coolant_temp = registers[6]
        raw_oil_pressure = registers[7]
        raw_fuel_level = registers[8]
        raw_hours_high = registers[9]
        raw_hours_low = registers[10]

        # Convert to engineering values

        voltage = raw_voltage / 10
        current = raw_current / 10
        frequency = raw_frequency / 100
        power = raw_power / 10
        speed = raw_speed
        coolant_temp = raw_coolant_temp / 10
        oil_pressure = raw_oil_pressure / 100
        fuel_level = raw_fuel_level / 10
        operating_time = (raw_hours_high * 65536 + raw_hours_low) / 10  # 65536 = 2**16, the number of values a 16-bit register can hold

        # Status...

        if raw_status == 0:
            print("STATUS: STOPPED")

        elif raw_status == 1:
            print("STATUS: RUNNING")

        elif raw_status == 2:
            print("STATUS: FAULT")

        else:
            print("STATUS: UNKNOWN")


        # Report

        print(f"Voltage: {voltage:.1f} V")
        print(f"Current: {current:.1f} A")
        print(f"Frequency: {frequency:.2f} Hz")
        print(f"Power: {power:.1f} kW")
        print(f"Temperature: {coolant_temp:.1f} °C")
        print(f"Speed: {speed:.0f} rpm")
        print(f"Oil Pressure: {oil_pressure:.2f} bar")
        print(f"Fuel Level: {fuel_level:.1f} %")
        print(f"Operating Time: {operating_time:.1f} h")

        # Alarms

        alarm_active = False

        if fuel_level < 20:
            print(f"ALARM: LOW FUEL {fuel_level:.1f} %")
            alarm_active = True

        if coolant_temp > 95:
            print(f"ALARM: HIGH TEMP {coolant_temp:.1f} °C")
            alarm_active = True

        if oil_pressure < 1.5:
            print(f"ALARM: LOW OIL PRESSURE {oil_pressure:.2f} bar")
            alarm_active = True

        if not alarm_active:
            print("Alarms: none")


        # CHECK

        if raw_status == 1 and not alarm_active:
            print("Overall: OK")

        else:
            print("Overall: CHECK")

        if number < 4:
            time.sleep(1)

finally:
    client.close()
    print("Call ended.")

