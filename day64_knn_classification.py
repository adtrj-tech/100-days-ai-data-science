# Day 64 - K-Nearest Neighbors Classification

# -----------------------------------------
# 1. Import Libraries
# -----------------------------------------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import (
    train_test_split,
    cross_val_score
)

from sklearn.preprocessing import StandardScaler

from sklearn.neighbors import KNeighborsClassifier

from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# -----------------------------------------
# 2. Load Dataset
# -----------------------------------------

data = load_breast_cancer()

X = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

y = pd.Series(data.target, name="target")

print("Dataset Shape:", X.shape)

print("\nFirst Five Rows:")
print(X.head())

print("\nTarget Distribution:")
print(y.value_counts())


# -----------------------------------------
# 3. Train-Test Split
# -----------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Shape:", X_train.shape)
print("Testing Shape:", X_test.shape)


# -----------------------------------------
# 4. Test Different K Values
# -----------------------------------------

k_values = range(1, 21)

cv_scores = []

for k in k_values:

    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("knn", KNeighborsClassifier(n_neighbors=k))
    ])

    scores = cross_val_score(
        pipeline,
        X_train,
        y_train,
        cv=5,
        scoring="accuracy"
    )

    cv_scores.append(scores.mean())


# -----------------------------------------
# 5. Find Best K
# -----------------------------------------

best_k = list(k_values)[np.argmax(cv_scores)]

print("\nBest K:", best_k)

print(
    "Best Cross-Validation Accuracy:",
    round(max(cv_scores), 4)
)


# -----------------------------------------
# 6. Visualize K Values
# -----------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    list(k_values),
    cv_scores,
    marker="o"
)

plt.xlabel("Number of Neighbors (K)")
plt.ylabel("Cross-Validation Accuracy")

plt.title("KNN - Selecting the Best K")

plt.xticks(list(k_values))

plt.grid(True)

plt.show()


# -----------------------------------------
# 7. Build Final KNN Pipeline
# -----------------------------------------

knn_model = Pipeline([
    ("scaler", StandardScaler()),
    ("knn", KNeighborsClassifier(n_neighbors=best_k))
])

knn_model.fit(X_train, y_train)


# -----------------------------------------
# 8. Make Predictions
# -----------------------------------------

y_pred = knn_model.predict(X_test)


# -----------------------------------------
# 9. Model Evaluation
# -----------------------------------------

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(y_test, y_pred)

recall = recall_score(y_test, y_pred)

f1 = f1_score(y_test, y_pred)


print("\nMODEL PERFORMANCE")

print("--------------------------")

print("Accuracy:", round(accuracy, 4))

print("Precision:", round(precision, 4))

print("Recall:", round(recall, 4))

print("F1 Score:", round(f1, 4))


# -----------------------------------------
# 10. Classification Report
# -----------------------------------------

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=data.target_names
    )
)


# -----------------------------------------
# 11. Confusion Matrix
# -----------------------------------------

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 4))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=data.target_names,
    yticklabels=data.target_names
)

plt.xlabel("Predicted Label")

plt.ylabel("Actual Label")

plt.title("KNN Confusion Matrix")

plt.show()


# -----------------------------------------
# 12. Actual vs Predicted
# -----------------------------------------

comparison = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

print("\nActual vs Predicted:")

print(comparison.head(15))


# -----------------------------------------
# 13. Final Summary
# -----------------------------------------

print("\nKNN MODEL SUMMARY")

print("--------------------------")

print("Selected K:", best_k)

print("Test Accuracy:", round(accuracy, 4))

print("Test Precision:", round(precision, 4))

print("Test Recall:", round(recall, 4))

print("Test F1 Score:", round(f1, 4))