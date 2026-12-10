import numpy as np

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

from sklearn.tree import export_text, plot_tree
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier

X = np.array([
    [1, 2],
    [2, 3],
    [1, 1],
    [3, 4],
    [2, 2],
    [4, 5],
    [6, 12],
    [8, 15],
    [10, 20],
    [7, 14],
    [12, 25],
    [9, 18],
    [3, 2],
    [2, 4],
    [11, 22],
    [8, 19]
])

y = np.array([
    0, 0, 0, 0,
    0, 0, 1, 1,
    1, 1, 1, 1,
    0, 0, 1, 1
])

train_x , test_x , train_y ,test_y = train_test_split(
    X,
    y,
    test_size= 0.25,
    stratify= y,
    random_state= 42
)

print(np.shape(train_x))
print(np.shape(train_y))
print(np.shape(test_x))
print(np.shape(test_y))

model = DecisionTreeClassifier(
    criterion= "gini",
    max_depth=3,
    random_state=42
)

model.fit(train_x,train_y)

print(model.predict(test_x))
print(test_y)

print(model.get_depth())
print(model.get_n_leaves())


feature_names = [
    "failed_logins",
    "requests_per_minute"
]


print(export_text(
    model,
    feature_names= feature_names
))

plt.figure(figsize=(10,6))

plot_tree(
    model,
    feature_names=feature_names,
    class_names= ["Normal", "Suspicious"],
    filled= True,
    rounded= True
)

forest_model = RandomForestClassifier(
    n_estimators= 100,
    criterion= "gini",
    max_depth=3,
    random_state= 42
)

# plt.show()

forest_model.fit(train_x, train_y)

print(forest_model.predict(test_x))
print(test_y)

print(forest_model.score(test_x, test_y))

print(len(forest_model.estimators_))

print("Decision tree importance:")
print(model.feature_importances_)

print("Random forest importance:")
print(forest_model.feature_importances_)


