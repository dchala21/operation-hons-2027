import numpy as np
import pandas as pd


from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

def evaluate_model(model_name,y_true,y_pred,class_names):

    m_cm = confusion_matrix(y_true, y_pred,labels=[1,0])
    print(f"{model_name}'s Confusion Matrix")
    print(m_cm)

    m_ps = precision_score(y_true, y_pred, pos_label=0, zero_division=0)

    m_recall = recall_score(y_true,y_pred,pos_label=0,zero_division=0)

    m_f1 = f1_score(y_true,y_pred,pos_label=0,zero_division=0)

    print(f"Precision: {m_ps:.2%}")
    print(f"Recall: {m_recall:.2%}")
    print(f"F1-score: {m_f1:.2%}")

    print(classification_report(
        y_true,
        y_pred,
        target_names=class_names,
        labels=[0,1],
        zero_division= 0
    ))


dataset = load_breast_cancer()

X = dataset.data 

y= dataset.target

print(np.shape(X))
print(np.shape(y))

print(X[:5,:])

x_feature_names = dataset.feature_names

print(x_feature_names)

class_names = dataset.target_names

print(class_names)

for index, name in enumerate(class_names):
    print(index, name)

x_pd = pd.DataFrame(X,columns=x_feature_names)

print(x_pd.duplicated().sum())
print(x_pd.isna().sum().sum())

y_pd = pd.Series(y)

print(y_pd.value_counts())

print(y_pd.value_counts(normalize=True))


x_train , x_temp, y_train , y_temp = train_test_split(
    X,
    y,
    test_size= 0.4,
    random_state= 42,
    stratify= y
)

x_val , x_test , y_val , y_test = train_test_split(
    x_temp,
    y_temp,
    test_size= 0.5,
    random_state= 42,
    stratify= y_temp
)

print(np.shape(x_train))
print(np.shape(y_train))
print(np.shape(x_val))
print(np.shape(y_val))
print(np.shape(x_test))
print(np.shape(y_test))

dt_model = DecisionTreeClassifier(
    criterion= "gini",
    max_depth= 5,
    random_state= 42
)

rf_model = RandomForestClassifier(
    criterion= "gini",
    max_depth= 5,
    n_estimators= 100,
    random_state= 42
)

dt_model.fit(x_train,y_train)
rf_model.fit(x_train,y_train)

dt_pred = dt_model.predict(x_val)
rf_pred = rf_model.predict(x_val)

dt_acc_val = accuracy_score(y_val, dt_pred)
rf_acc_val = accuracy_score(y_val,rf_pred)

dt_acc_train = dt_model.score(x_train,y_train)
rf_acc_train = rf_model.score(x_train,y_train)

print(dt_acc_train)
print(rf_acc_train)

print(dt_acc_val)
print(rf_acc_val)

evaluate_model("Decision Matrix",y_val,dt_pred,class_names)
evaluate_model("Random Forest", y_val,rf_pred,class_names)

dt_test_pred = dt_model.predict(x_test)

dt_test_acc = accuracy_score(dt_test_pred, y_test)

print(dt_test_acc)

evaluate_model("Decision Tree",y_test, dt_test_pred,class_names)

rf_test_pred = rf_model.predict(x_test)

rf_test_acc = accuracy_score(y_test, rf_test_pred)

print(rf_test_acc)

evaluate_model("Random Forest",y_test, rf_test_pred,class_names)
