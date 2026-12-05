import numpy as np

features = np.array([8, 12, 3])
weights = np.array([0.6, 0.3, 0.1])

observations = np.array([
    [8, 12, 3],
    [2, 4, 1],
    [10, 15, 5],
    [1, 2, 2]
])

bias = 0.5
threshold = 7
alert_triggered_count = 0

print(np.shape(observations))

biased_matrix_predictions = (observations @ weights) +  bias

print(biased_matrix_predictions)

for prediction in biased_matrix_predictions:
    if prediction >= threshold:
        print("[ALERT] Suspicious activity")
        alert_triggered_count += 1

print(f"There are {alert_triggered_count} alerts")
    

# dot_product = np.dot(features,weights)
# biased_dp = dot_product + bias

# print(biased_dp)

# if biased_dp >= threshold:
#     print("[ALERT] Suspicious activity")
# else:
#     print("[OK] Below risk threshold")