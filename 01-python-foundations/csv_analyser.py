import csv

def filter_high_temperatures(readings, threshold=30):
    filtered_list = []

    for reading in readings:
        if reading["temperature"] >= threshold:
            filtered_list.append(reading)

    return filtered_list

def load_sensor_readings(filename):
    with open(filename, "r") as file:
        readings = []
        reader = csv.DictReader(file)

        for row in reader:
            row["temperature"] = float(row["temperature"])
            readings.append(row)
    return readings

readings_list = load_sensor_readings("01-python-foundations/sensor_readings.csv")

high_temperature_readings = filter_high_temperatures(readings_list)


with open("01-python-foundations/sensor_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["sensor", "temperature"]
    )

    writer.writeheader()
    writer.writerows(high_temperature_readings)