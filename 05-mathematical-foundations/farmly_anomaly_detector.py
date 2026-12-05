import numpy as np

readings = np.array([
    [26, 7.0, 6.5],
    [28, 6.8, 6.0],
    [27, 7.2, 6.8],
    [40, 7.0, 3.0],
    [25, 6.9, 7.0],
    [29, 7.1, 6.2]
])

baseline_means = np.array([27, 7.0, 6.5])
baseline_stds = np.array([2, 0.2, 0.5])

threshold = 3

print(np.shape(readings))
print(np.mean(readings, axis=0))
print(((readings -baseline_means)/baseline_stds))

readings_z_normalization = (readings - baseline_means)/baseline_stds

readings_mask = np.abs(readings_z_normalization) >= threshold

print(readings_mask)

print((readings[np.any(readings_mask, axis=1)]))

print(len((readings[np.any(readings_mask, axis=1)])))

print((len((readings[np.any(readings_mask, axis=1)]))/len(readings)))


