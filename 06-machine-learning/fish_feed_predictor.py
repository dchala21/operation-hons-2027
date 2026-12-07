import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


X = np.array([
    [10, 22],
    [15, 23],
    [20, 24],
    [25, 25],
    [30, 26],
    [35, 24],
    [40, 25],
    [45, 27],
    [50, 26],
    [55, 28]
])

y = np.array([
    0.5, 0.8, 1.0, 1.3, 1.5,
    1.7, 2.1, 2.3, 2.5, 2.9
])

print(np.shape(X))
print(np.shape(y))
print(X.shape[1])

train_X , test_X , train_y , test_y = train_test_split(
    X,
    y,
    test_size= 0.2,
    random_state= 21
)

model = LinearRegression()
model.fit(train_X,train_y)

print(model.coef_)
print(model.intercept_)

test_pred = model.predict(test_X)

mean_abs_error = mean_absolute_error(test_y,test_pred)

mean_sqrt_error = mean_squared_error(test_y,test_pred)

r_score = r2_score(test_y, test_pred)

print(model.predict(np.array([[60,25]])))