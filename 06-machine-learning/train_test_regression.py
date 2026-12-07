import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

X = np.array([
    [18], [19], [20], [21], [22],
    [23], [24], [25], [26], [27],
    [28], [29], [30], [31], [32]
])

y = np.array([
    0.7, 0.9, 1.0, 1.3, 1.5,
    1.5, 1.9, 2.0, 2.3, 2.3,
    2.7, 2.8, 3.1, 3.2, 3.5

])

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

# print(model.coef_)
# print(model.intercept_)

y_pred = model.predict(X_test)

pred_error = y_test - y_pred
pred_error_squared = pred_error**2
pred_error_squared_mean = mean_squared_error(y_test,y_pred)

# print(pred_error_squared)
# print(pred_error_squared_mean)
# print(pred_error)

pred_error_abs = mean_absolute_error(y_test,y_pred)

print(pred_error_squared_mean)
print(pred_error_abs)

# print(pred_error_abs)

pred_error_abs_mean = np.mean(np.abs(y_test - y_pred))

# print (pred_error_abs_mean)


# print(y_pred)
# print(y_test)

# print(np.shape(X_train))
# print(np.shape(X_test))
# print(np.shape(y_train))
# print(np.shape(y_test))

# print((len(y) ==(len(y_test) + len(y_train))))

# print(len(y))
# print(np.shape(X))
# print(np.shape(y))

# print(X.shape[1])

