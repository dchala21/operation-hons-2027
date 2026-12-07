import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array([
    [20],
    [22],
    [24],
    [26],
    [28]
])

y = np.array([1.0, 1.4, 1.8, 2.2, 2.6])

pred_list = np.array([
    [21],
    [23],
    [27]
])

model = LinearRegression()
model.fit(X, y)

print(model.coef_)
print(model.intercept_)

print(model.predict(np.array([[20]])))
print(model.predict(np.array([[30]])))
print(model.predict(pred_list))

# print(np.shape(X))
# print(np.shape(y))
# print(len(y))
# print(X.shape[1])