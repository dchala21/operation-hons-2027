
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


# ==================================================
# 1. SYNTHETIC LOGIN DATASET
# ==================================================

# Features:
# Failed login attempts
# Requests per minute
# Session duration in seconds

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

# 0 = Normal
# 1 = Malicious

y = np.array([
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1
])


# ==================================================
# 2. REUSABLE MODEL EVALUATION FUNCTION
# ==================================================

def evaluate_model(model_name, y_true, y_pred):
    print("\n" + "=" * 55)
    print(model_name)
    print("=" * 55)

    m_cm = confusion_matrix(
        y_true, y_pred, labels=[0, 1]
    )

    m_acc = accuracy_score(y_true, y_pred)

    m_prec = precision_score(
        y_true, y_pred, zero_division=0
    )

    m_recall = recall_score(
        y_true, y_pred, zero_division=0
    )

    m_f1 = f1_score(
        y_true, y_pred, zero_division=0
    )

    tn, fp, fn, tp = m_cm.ravel()

    print("\nConfusion Matrix:")
    print(m_cm)

    print(f"\nTrue Negatives:  {tn}")
    print(f"False Positives: {fp}")
    print(f"False Negatives: {fn}")
    print(f"True Positives:  {tp}")

    print("\nPerformance Metrics:")
    print(f"Accuracy:  {m_acc:.2%}")
    print(f"Precision: {m_prec:.2%}")
    print(f"Recall:    {m_recall:.2%}")
    print(f"F1-score:  {m_f1:.2%}")

    print("\nClassification Report:")

    print(classification_report(
        y_true,
        y_pred,
        target_names=["Normal", "Malicious"],
        labels=[0, 1],
        zero_division=0
    ))


# ==================================================
# 3. TRAIN-TEST SPLIT
# ==================================================

x_train, x_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)


# ==================================================
# 4. MODEL INITIALISATION
# ==================================================

dt_model = DecisionTreeClassifier(
    criterion="gini",
    max_depth=3,
    random_state=42
)

rf_model = RandomForestClassifier(
    criterion="gini",
    n_estimators=100,
    max_depth=3,
    random_state=42
)


# ==================================================
# 5. MODEL TRAINING AND PREDICTIONS
# ==================================================

dt_model.fit(x_train, y_train)
rf_model.fit(x_train, y_train)

dt_predictions = dt_model.predict(x_test)
rf_predictions = rf_model.predict(x_test)


# ==================================================
# 6. BASELINE MODEL EVALUATION
# ==================================================

evaluate_model(
    "Decision Tree",
    y_test,
    dt_predictions
)

evaluate_model(
    "Random Forest",
    y_test,
    rf_predictions
)


# ==================================================
# 7. CLASSIFICATION PROBABILITIES
# ==================================================

rf_probabilities = rf_model.predict_proba(x_test)

print("\nRandom Forest Probability Matrix:")
print(rf_probabilities)

rf_malicious_probs = rf_probabilities[:, 1]

print("\nMalicious Class Probabilities:")
print(rf_malicious_probs)

print(f"\nProbability Matrix Shape: {rf_probabilities.shape}")


# ==================================================
# 8. CLASSIFICATION THRESHOLD EXPERIMENTS
# ==================================================

# Educational demonstration using synthetic test data.
# Real-world threshold selection should use validation
# data rather than the final test dataset.

thresholds = [0.2, 0.5, 0.8]

for threshold in thresholds:

    class_pred = (
        rf_malicious_probs >= threshold
    ).astype(int)

    evaluate_model(
        f"Random Forest - Threshold {threshold}",
        y_test,
        class_pred
    )


# ==================================================
# 9. CLASS IMBALANCE EXPERIMENT
# ==================================================

# 90 normal sessions and 10 malicious sessions.

actual_labels = np.array([0] * 90 + [1] * 10)

# Model A predicts every session as normal.

model_a_predictions = np.array([0] * 100)

# Model B detects 8 attacks but produces 10 false alarms.

model_b_predictions = np.array(
    [0] * 80 + [1] * 10 + [0] * 2 + [1] * 8
)

evaluate_model(
    "Imbalanced Dataset - Model A",
    actual_labels,
    model_a_predictions
)

evaluate_model(
    "Imbalanced Dataset - Model B",
    actual_labels,
    model_b_predictions
)


# ==================================================
# 10. EXPERIMENT CONCLUSION
# ==================================================

print("\n" + "=" * 55)
print("EXPERIMENT CONCLUSION")
print("=" * 55)

print(
    "Model A achieves higher accuracy but fails "
    "to detect any malicious sessions."
)

print(
    "Model B achieves higher recall and F1-score "
    "and detects most malicious sessions."
)

print(
    "Model B is preferable when attack detection "
    "is the primary security objective, provided "
    "its false alarm rate is acceptable."
)

print(
    "Accuracy alone is insufficient when evaluating "
    "cybersecurity classifiers on imbalanced datasets."
)

print(
    "\nThese experiments use small synthetic datasets "
    "and do not establish real-world model reliability."
)
