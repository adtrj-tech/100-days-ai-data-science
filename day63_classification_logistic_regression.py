import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)


# ---------------------------------------
# 1. Load Dataset
# ---------------------------------------

cancer = load_breast_cancer()

X = pd.DataFrame(
    cancer.data,
    columns=cancer.feature_names
)

y = pd.Series(cancer.target)

print("\nDATASET OVERVIEW")
print("----------------")

print(X.head())

print("\nDataset Shape:", X.shape)

print("\nTarget Distribution")

print(y.value_counts())


# ---------------------------------------
# 2. Understand Target Labels
# ---------------------------------------

print("\nCLASS LABELS")
print("------------")

for label, name in enumerate(cancer.target_names):

    print(label, ":", name)


# ---------------------------------------
# 3. Train-Test Split
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nDATA SPLITTING")
print("--------------")

print("Training Samples:", len(X_train))

print("Testing Samples:", len(X_test))


# ---------------------------------------
# 4. Feature Scaling
# ---------------------------------------

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)


# ---------------------------------------
# 5. Create Logistic Regression Model
# ---------------------------------------

model = LogisticRegression(
    max_iter=1000,
    random_state=42
)


# ---------------------------------------
# 6. Train Model
# ---------------------------------------

model.fit(
    X_train_scaled,
    y_train
)

print("\nMODEL TRAINED SUCCESSFULLY")


# ---------------------------------------
# 7. Make Predictions
# ---------------------------------------

y_pred = model.predict(X_test_scaled)

y_prob = model.predict_proba(X_test_scaled)

print("\nPREDICTION RESULTS")
print("------------------")

results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred,
    "Probability_Class_0": y_prob[:, 0],
    "Probability_Class_1": y_prob[:, 1]
})

print(results.head(10).round(3))


# ---------------------------------------
# 8. Model Evaluation
# ---------------------------------------

accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(y_test, y_pred)

recall = recall_score(y_test, y_pred)

f1 = f1_score(y_test, y_pred)

print("\nMODEL EVALUATION")
print("----------------")

print("Accuracy:", round(accuracy, 4))

print("Precision:", round(precision, 4))

print("Recall:", round(recall, 4))

print("F1 Score:", round(f1, 4))


# ---------------------------------------
# 9. Classification Report
# ---------------------------------------

print("\nCLASSIFICATION REPORT")
print("---------------------")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=cancer.target_names
    )
)


# ---------------------------------------
# 10. Confusion Matrix
# ---------------------------------------

cm = confusion_matrix(y_test, y_pred)

print("\nCONFUSION MATRIX")
print("----------------")

print(cm)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=cancer.target_names
)

disp.plot(cmap="Blues")

plt.title("Breast Cancer Classification")

plt.tight_layout()

plt.savefig("day63_confusion_matrix.png")

plt.show()


# ---------------------------------------
# 11. Probability Distribution
# ---------------------------------------

plt.figure(figsize=(9, 5))

plt.hist(
    y_prob[:, 1],
    bins=20,
    edgecolor="black"
)

plt.title("Predicted Probability Distribution")

plt.xlabel("Probability of Benign Class")

plt.ylabel("Number of Samples")

plt.tight_layout()

plt.savefig("day63_probability_distribution.png")

plt.show()


# ---------------------------------------
# 12. Custom Threshold
# ---------------------------------------

threshold = 0.6

y_pred_custom = (
    y_prob[:, 1] >= threshold
).astype(int)

print("\nCUSTOM THRESHOLD EVALUATION")
print("---------------------------")

print("Threshold:", threshold)

print(
    "Accuracy:",
    round(accuracy_score(y_test, y_pred_custom), 4)
)

print(
    "Precision:",
    round(precision_score(y_test, y_pred_custom), 4)
)

print(
    "Recall:",
    round(recall_score(y_test, y_pred_custom), 4)
)

print(
    "F1 Score:",
    round(f1_score(y_test, y_pred_custom), 4)
)