raw_voltage = 4000  # voltage (V)
raw_current = 950  # current (A)
raw_frequency = 5000  # frequency (Hz)
raw_power = 560  # power (kW)
raw_speed = 1500  # speed (RPM)
raw_coolant_temp = 650  # coolant temperature (°C)
raw_oil_pressure = 420  # oil pressure (bar)
raw_fuel_level = 850  # fuel level (%)
raw_hours_high = 0  # high-order bits for hours
raw_hours_low = 1200  # low-order bits for hours


# --- Convert to engineering values ---

voltage = raw_voltage / 10
current = raw_current / 10
frequency = raw_frequency / 100
power = raw_power / 10
speed = raw_speed
coolant_temp = raw_coolant_temp / 10
oil_pressure = raw_oil_pressure / 100
fuel_level = raw_fuel_level / 10
operating_time = (raw_hours_high * 65536 + raw_hours_low) / 10


# --- Display formatted values ---

print("Generator snapshot")
print("-" * 18)
print(f"Voltage: {voltage} V")
print(f"Current: {current} A")
print(f"Frequency: {frequency:.2f} Hz")
print(f"Power: {power} kW")
print(f"Speed: {speed} rpm")  # no scale
print(f"Coolant Temperature: {coolant_temp} °C")
print(f"Oil Pressure: {oil_pressure:.2f} bar")
print(f"Fuel Level: {fuel_level} %")
print(f"Operating Time: {operating_time:.1f} h")
