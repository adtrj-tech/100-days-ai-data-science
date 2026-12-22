# Day 67 - Support Vector Machine (SVM) Classification

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# --------------------------------------------------
# 1. Load Dataset
# --------------------------------------------------

data = load_breast_cancer()

X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

print("Dataset Shape:", X.shape)
print("\nTarget Distribution:")
print(y.value_counts())

# Target:
# 0 = Malignant
# 1 = Benign

# --------------------------------------------------
# 2. Train-Test Split
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Shape:", X_train.shape)
print("Testing Shape:", X_test.shape)

# --------------------------------------------------
# 3. Create SVM Pipelines
# --------------------------------------------------

linear_svm = Pipeline([
    ("scaler", StandardScaler()),
    ("svm", SVC(kernel="linear", C=1.0))
])

rbf_svm = Pipeline([
    ("scaler", StandardScaler()),
    ("svm", SVC(kernel="rbf", C=1.0, gamma="scale"))
])

# --------------------------------------------------
# 4. Cross-Validation
# --------------------------------------------------

linear_cv = cross_val_score(
    linear_svm,
    X_train,
    y_train,
    cv=5,
    scoring="accuracy"
)

rbf_cv = cross_val_score(
    rbf_svm,
    X_train,
    y_train,
    cv=5,
    scoring="accuracy"
)

print("\nCross-Validation Results")

print("Linear SVM Mean Accuracy:", linear_cv.mean())
print("RBF SVM Mean Accuracy:", rbf_cv.mean())

# --------------------------------------------------
# 5. Train Models
# --------------------------------------------------

linear_svm.fit(X_train, y_train)
rbf_svm.fit(X_train, y_train)

# --------------------------------------------------
# 6. Predictions
# --------------------------------------------------

y_pred_linear = linear_svm.predict(X_test)
y_pred_rbf = rbf_svm.predict(X_test)

# --------------------------------------------------
# 7. Evaluation Function
# --------------------------------------------------

def evaluate_model(name, y_true, y_pred):

    print(f"\n{name} Evaluation")

    print("Accuracy:", accuracy_score(y_true, y_pred))

    print(
        "Precision:",
        precision_score(y_true, y_pred)
    )

    print(
        "Recall:",
        recall_score(y_true, y_pred)
    )

    print(
        "F1 Score:",
        f1_score(y_true, y_pred)
    )

    print("\nClassification Report:")
    print(
        classification_report(
            y_true,
            y_pred,
            target_names=data.target_names
        )
    )


# --------------------------------------------------
# 8. Evaluate Both Models
# --------------------------------------------------

evaluate_model(
    "Linear SVM",
    y_test,
    y_pred_linear
)

evaluate_model(
    "RBF SVM",
    y_test,
    y_pred_rbf
)

# --------------------------------------------------
# 9. Confusion Matrices
# --------------------------------------------------

cm_linear = confusion_matrix(y_test, y_pred_linear)
cm_rbf = confusion_matrix(y_test, y_pred_rbf)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sns.heatmap(
    cm_linear,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=data.target_names,
    yticklabels=data.target_names,
    ax=axes[0]
)

axes[0].set_title("Linear SVM Confusion Matrix")
axes[0].set_xlabel("Predicted")
axes[0].set_ylabel("Actual")

sns.heatmap(
    cm_rbf,
    annot=True,
    fmt="d",
    cmap="Greens",
    xticklabels=data.target_names,
    yticklabels=data.target_names,
    ax=axes[1]
)

axes[1].set_title("RBF SVM Confusion Matrix")
axes[1].set_xlabel("Predicted")
axes[1].set_ylabel("Actual")

plt.tight_layout()
plt.show()

# --------------------------------------------------
# 10. Model Comparison
# --------------------------------------------------

comparison = pd.DataFrame({
    "Model": ["Linear SVM", "RBF SVM"],

    "Accuracy": [
        accuracy_score(y_test, y_pred_linear),
        accuracy_score(y_test, y_pred_rbf)
    ],

    "Precision": [
        precision_score(y_test, y_pred_linear),
        precision_score(y_test, y_pred_rbf)
    ],

    "Recall": [
        recall_score(y_test, y_pred_linear),
        recall_score(y_test, y_pred_rbf)
    ],

    "F1 Score": [
        f1_score(y_test, y_pred_linear),
        f1_score(y_test, y_pred_rbf)
    ]
})

print("\nModel Comparison:")
print(comparison)

# --------------------------------------------------
# 11. Visualize Model Comparison
# --------------------------------------------------

comparison.set_index("Model").plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Linear SVM vs RBF SVM")
plt.ylabel("Score")
plt.ylim(0, 1.05)
plt.xticks(rotation=0)
plt.legend(loc="lower right")
plt.tight_layout()
plt.show()