# Day 68 - Naive Bayes Classification

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.naive_bayes import GaussianNB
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

X = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

y = pd.Series(data.target)

print("Dataset Shape:", X.shape)

print("\nTarget Distribution:")
print(y.value_counts())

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
# 3. Initialize Gaussian Naive Bayes
# --------------------------------------------------

model = GaussianNB()

# --------------------------------------------------
# 4. Cross-Validation
# --------------------------------------------------

cv_scores = cross_val_score(
    model,
    X_train,
    y_train,
    cv=5,
    scoring="accuracy"
)

print("\nCross-Validation Scores:")
print(cv_scores)

print("Mean CV Accuracy:", cv_scores.mean())

# --------------------------------------------------
# 5. Train Model
# --------------------------------------------------

model.fit(X_train, y_train)

# --------------------------------------------------
# 6. Make Predictions
# --------------------------------------------------

y_pred = model.predict(X_test)

# --------------------------------------------------
# 7. Model Evaluation
# --------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(y_test, y_pred)

recall = recall_score(y_test, y_pred)

f1 = f1_score(y_test, y_pred)

print("\nModel Evaluation")

print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)
print("F1 Score:", f1)

# --------------------------------------------------
# 8. Classification Report
# --------------------------------------------------

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=data.target_names
    )
)

# --------------------------------------------------
# 9. Confusion Matrix
# --------------------------------------------------

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=data.target_names,
    yticklabels=data.target_names
)

plt.title("Naive Bayes Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.tight_layout()
plt.show()

# --------------------------------------------------
# 10. Actual vs Predicted
# --------------------------------------------------

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

print("\nActual vs Predicted:")
print(results.head(15))

# --------------------------------------------------
# 11. Prediction Probabilities
# --------------------------------------------------

probabilities = model.predict_proba(X_test)

probability_results = pd.DataFrame(
    probabilities,
    columns=data.target_names
)

print("\nPrediction Probabilities:")
print(probability_results.head(10))

# --------------------------------------------------
# 12. Feature Importance / Class Statistics
# --------------------------------------------------

print("\nClass-wise Feature Means:")

class_means = pd.DataFrame(
    model.theta_,
    columns=data.feature_names,
    index=data.target_names
)

print(class_means.iloc[:, :5])

print("\nNaive Bayes Training Completed!")