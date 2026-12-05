import numpy as np

normal_readings = np.array([20, 22, 24, 26, 28])

unusual_readings = np.array([20, 22, 24, 26, 80])

temperatures = np.array([20, 22, 24, 26, 28])

failed_logins = np.array([3, 5, 7, 12, 1, 15])

baseline_mean = 5
baseline_std = 2
threshold = 3

failed_z_scores = (failed_logins - baseline_mean) / baseline_std

print(failed_z_scores)

anomaly_mask = np.abs(failed_z_scores) >= threshold

print(failed_logins[anomaly_mask])

# temp_mean = np.mean(temperatures)

# temp_std = np.std(temperatures)

# temp_z_normalization = (temperatures - temp_mean) / temp_std

# print(temp_z_normalization)
# print(np.mean(temp_z_normalization))
# print(np.std(temp_z_normalization))

# print(np.mean(normal_readings))
# print(np.median(normal_readings))
# print(np.var(normal_readings))
# print(np.std(normal_readings))
# print(np.mean(unusual_readings))
# print(np.median(unusual_readings))
# print(np.var(unusual_readings))
# print(np.std(unusual_readings))