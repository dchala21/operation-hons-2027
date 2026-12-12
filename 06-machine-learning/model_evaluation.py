import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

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

def evaluate_model(model_name, y_true, y_pred):
    print(model_name)

    m_cm = confusion_matrix(y_true,y_pred)

    print(model_name + "'s Confusion Matrix:")
    print(m_cm)

    m_acc = accuracy_score(y_true,y_pred)

    print(model_name + "'s Accuracy:")
    print(m_acc)

    m_prec = precision_score(y_true,  y_pred)

    print(model_name + "'s Precision:")
    print(m_prec)

    m_recall = recall_score(y_true,y_pred)

    print(model_name + "'s Recall:")
    print(m_recall)

    m_f1 = f1_score(y_true,y_pred)

    print(model_name + "'s F1:")
    print(m_f1)

    print(classification_report(
        y_true,
        y_pred,
        target_names=["Normal","Malicious"],
        labels=[0,1],
        zero_division= 0
    ))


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
# print(dt_score)
# print(rf_score)

# print(dt_model.feature_importances_)
# print(rf_model.feature_importances_)

dt_class_predictions = dt_model.predict([[5, 22, 15]])
rf_class_predictions = rf_model.predict([[5, 22, 15]])

# print("DT prediction:", dt_class_predictions)
# print("RF prediction:", rf_class_predictions)

# if dt_score > rf_score:
#     print("DT for the win")
# elif rf_score > dt_score:
#     print("RF for the win")
# else:
#     print("A tie i suppose")

dt_cm = confusion_matrix(y_test,dt_predictions)
rf_cm = confusion_matrix(y_test,rf_predictions)

# print("Decision Tree Confusion Matrix")
# print(dt_cm)

# print("Random Forest Confusion Matrix")
# print(rf_cm)

# dt_tn = dt_cm[0,0]
# dt_fp = dt_cm[0,1]
# dt_fn= dt_cm[1,0]
# dt_tp= dt_cm[1,1]

dt_tn, dt_fp,dt_fn, dt_tp = dt_cm.ravel()


# rf_tn = dt_cm[0,0]
# rf_fp = dt_cm[0,1]
# rf_fn= dt_cm[1,0]
# rf_tp= dt_cm[1,1]

rf_tn, rf_fp,rf_fn, rf_tp = rf_cm.ravel()

# dt_accuracy = (dt_tp + dt_tn)/(dt_tp+dt_fp+dt_tn+dt_fn)
# dt_precision = (dt_tp)/(dt_tp+dt_fp)
# dt_recall = (dt_tp)/(dt_tp+dt_fn)
# dt_f1 = (2*dt_tp)/(2*dt_tp + dt_fn +dt_fp)

# print(dt_accuracy)
# print(dt_predictions)
# print(dt_recall)
# print(dt_f1)

# dt_accuracy_2 = accuracy_score(y_test, dt_predictions)
# dt_recall_2 = recall_score(y_test,dt_predictions)
# dt_f1_2 = f1_score(y_test, dt_predictions)

# print(dt_accuracy_2)
# print(dt_precision_2)
# print(dt_recall_2)
# print(dt_f1_2)

evaluate_model("Decision Tree", y_test, dt_predictions)
evaluate_model("Random Forest", y_test, rf_predictions)

rf_probabilities = rf_model.predict_proba(x_test)

print(rf_probabilities)

rf_malicious_probs = rf_probabilities[:,1]

print(rf_malicious_probs)

print(np.shape(rf_probabilities))

thresholds = [0.2 , 0.5, 0.8]
counter =0

for threshold in thresholds:
    class_pred = (rf_malicious_probs >= threshold).astype(int)
    print(class_pred)
    counter +=1

    evaluate_model("Model ",y_test,class_pred)



actual_labels = np.array([0] * 90 + [1] * 10)

model_a_predictions = np.array([0] * 100)

model_b_predictions = np.array(
    [0] * 80 + [1] * 10 + [0] * 2 + [1] * 8
)

evaluate_model("Model A", actual_labels, model_a_predictions)

evaluate_model("Model B", actual_labels, model_b_predictions)

