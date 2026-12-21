raw_temps = [820, -1, 965, 890, 1120, 840]

if not raw_temps:
    raise SystemExit("No readings for successive instances")

try:
    for i in range(
        len(raw_temps)
    ):  # len returns the number of the items the (length) in an object
        print(f"Reading {i + 1} of {len(raw_temps)}")
        if raw_temps[i] < 0:
            print("Invalid reading — ignored")
            continue

        temp = raw_temps[i] / 10
        print(f"Temperature: {temp:.1f} °C")

        if temp >= 110:
            print("EMERGENCY STOP")

            break

finally:
    print("Monitoring session ended.")
