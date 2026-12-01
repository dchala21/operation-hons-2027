import pandas as pd

df = pd.read_csv("01-python-foundations/sensor_readings.csv")

total_readings =  df["temperature"].count()
av_temp = df["temperature"].mean()
min_temp = df["temperature"].min()
max_temp = df["temperature"].max()

high_temps = df[df["temperature"] >= 30]

high_temps_per_sensors = high_temps["sensor"].value_counts()

high_count_sensors = high_temps_per_sensors[high_temps_per_sensors>= 2]

# for high_temps_per_sensor in high_temps_per_sensors:
#     if high_temps_per_sensor["temperature"] >= 2:
#         high_count_sensors.append(high_temps_per_sensor)


print(high_count_sensors)

