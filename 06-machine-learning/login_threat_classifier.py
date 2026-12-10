import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

X = np.array([
    [1, 3, 120],
    [2, 5, 180],
    [0, 2, 240],
    [3, 8, 90],
    [2, 10, 150],
    [4, 7, 200],
    [1, 12, 300],
    [5, 9, 160],
    [2, 4, 220],
    [3, 11, 110],
    [8, 25, 10],
    [10, 30, 5],
    [6, 20, 15],
    [12, 40, 8],
    [7, 18, 20],
    [4, 35, 12],
    [3, 28, 6],
    [9, 12, 25],
    [5, 15, 10],
    [2, 32, 8]
])

y = np.array([
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1
])

x_train , x_test , y_train ,y_test = train_test_split(
    X,
    y,
    test_size= 0.30,
    random_state=42,
    stratify=y
)

dt_model = DecisionTreeClassifier(
    criterion= "gini",
    max_depth=3,
    random_state=42
)

rf_model = RandomForestClassifier(
    criterion= "gini",
    n_estimators= 100,
    max_depth=3,
    random_state=42
)

dt_model.fit(x_train,y_train)
rf_model.fit(x_train,y_train)

dt_predictions = dt_model.predict(x_test)
rf_predictions = rf_model.predict(x_test)

dt_score = dt_model.score(x_test,y_test)
rf_score = rf_model.score(x_test,y_test)
print(dt_score)
print(rf_score)

print(dt_model.feature_importances_)
print(rf_model.feature_importances_)

dt_class_predictions = dt_model.predict([[5, 22, 15]])
rf_class_predictions = rf_model.predict([[5, 22, 15]])

print("DT prediction:", dt_class_predictions)
print("RF prediction:", rf_class_predictions)

if dt_score > rf_score:
    print("DT for the win")
elif rf_score > dt_score:
    print("RF for the win")
else:
    print("A tie i suppose")
