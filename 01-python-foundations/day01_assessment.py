readings = [
    {"sensor": "S01", "temperature": 24},
    {"sensor": "S02", "temperature": 31},
    {"sensor": "S01", "temperature": 26},
    {"sensor": "S03", "temperature": 35},
    {"sensor": "S02", "temperature": 33},
    {"sensor": "S03", "temperature": 28},
    {"sensor": "S01", "temperature": 32}
]

def detect_problem_sensors(high_counts, threshold=2):
      sensors_w_high_counts = []

      for sensor, count in high_counts.items():
            if count >= threshold:
                  sensors_w_high_counts.append(sensor)

      return sensors_w_high_counts

      


def count_high_temperatures(readings, threshold=30):
       high_temperature_alert = {}

       for reading in readings:
              if reading["temperature"] >= threshold:
                     if reading["sensor"] in high_temperature_alert:
                            high_temperature_alert[reading["sensor"]] += 1
                     else:
                        high_temperature_alert[reading["sensor"]] = 1
    
       return high_temperature_alert


def calculate_average_temperature(readings):
    total = 0
    count = 0

    if len(readings) == 0:
            return 0

    for reading in readings:
            count += 1
            total += reading["temperature"]

    average = total / count

    return average

average_temperature = calculate_average_temperature(readings)
high_temp_readings = count_high_temperatures(readings)
problem_sensors = detect_problem_sensors(high_temp_readings)

print("===== FARMLY SENSOR MONITORING =====")

print(f"Total readings {len(readings)}")
print(f"The average temperature is: {average_temperature:.2f}")
print(f"High temperature readings are: {high_temp_readings}")


print("Sensor alerts:")

for problem_sensor in problem_sensors:
      print(f"[ALERT] Sensor {problem_sensor} has {high_temp_readings[problem_sensor]} high-temperature readings")