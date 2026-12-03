import numpy as np

temperatures = np.array([24,32,35,28,40])

readings = np.array([12, 18, 24, 30, 36, 42, 48, 54])

morning = np.array([24, 26, 28, 25, 27])
evening = np.array([30, 29, 35, 28, 32])

stable = np.array([28, 29, 30, 31, 32])
unstable = np.array([20, 25, 30, 35, 40])

sensor_data = np.array([
    [24, 6.5, 7.2],
    [32, 7.1, 6.8],
    [35, 6.8, 5.9]
])

daily_readings = np.array([
    [24, 26, 28],
    [30, 32, 34],
    [36, 38, 40]
])


print(np.mean(daily_readings, axis=0))
print(np.mean(daily_readings, axis=1))
print(np.max(daily_readings, axis=0))
print(np.min(daily_readings, axis=1))
print(np.std(daily_readings, axis=1))

