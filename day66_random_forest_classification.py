# Day 66 - Random Forest Classification

# -----------------------------------------
# 1. Import Libraries
# -----------------------------------------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier

from sklearn.ensemble import RandomForestClassifier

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
# 4. Build Decision Tree Model
# -----------------------------------------

dt_model = DecisionTreeClassifier(
    criterion="gini",
    max_depth=4,
    random_state=42
)


# -----------------------------------------
# 5. Build Random Forest Model
# -----------------------------------------

rf_model = RandomForestClassifier(
    n_estimators=100,
    max_depth=5,
    min_samples_split=2,
    min_samples_leaf=1,
    max_features="sqrt",
    bootstrap=True,
    random_state=42,
    n_jobs=-1
)


# -----------------------------------------
# 6. Train Models
# -----------------------------------------

dt_model.fit(X_train, y_train)

rf_model.fit(X_train, y_train)

print("\nBoth Models Trained Successfully!")


# -----------------------------------------
# 7. Make Predictions
# -----------------------------------------

dt_pred = dt_model.predict(X_test)

rf_pred = rf_model.predict(X_test)


# -----------------------------------------
# 8. Evaluation Function
# -----------------------------------------

def evaluate_model(name, y_true, y_pred):

    print(f"\n{name} PERFORMANCE")

    print("--------------------------")

    print(
        "Accuracy:",
        round(accuracy_score(y_true, y_pred), 4)
    )

    print(
        "Precision:",
        round(precision_score(y_true, y_pred), 4)
    )

    print(
        "Recall:",
        round(recall_score(y_true, y_pred), 4)
    )

    print(
        "F1 Score:",
        round(f1_score(y_true, y_pred), 4)
    )


# -----------------------------------------
# 9. Evaluate Decision Tree
# -----------------------------------------

evaluate_model(
    "Decision Tree",
    y_test,
    dt_pred
)


# -----------------------------------------
# 10. Evaluate Random Forest
# -----------------------------------------

evaluate_model(
    "Random Forest",
    y_test,
    rf_pred
)


# -----------------------------------------
# 11. Classification Report
# -----------------------------------------

print("\nRANDOM FOREST CLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        rf_pred,
        target_names=data.target_names
    )
)


# -----------------------------------------
# 12. Random Forest Confusion Matrix
# -----------------------------------------

cm = confusion_matrix(y_test, rf_pred)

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

plt.title("Random Forest Confusion Matrix")

plt.show()


# -----------------------------------------
# 13. Feature Importance
# -----------------------------------------

feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": rf_model.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 10 Important Features:")

print(feature_importance.head(10))


plt.figure(figsize=(10, 6))

sns.barplot(
    data=feature_importance.head(10),
    x="Importance",
    y="Feature"
)

plt.title("Random Forest - Feature Importance")

plt.xlabel("Importance")

plt.ylabel("Feature")

plt.show()


# -----------------------------------------
# 14. Compare Model Performance
# -----------------------------------------

comparison = pd.DataFrame({

    "Model": [
        "Decision Tree",
        "Random Forest"
    ],

    "Accuracy": [
        accuracy_score(y_test, dt_pred),
        accuracy_score(y_test, rf_pred)
    ],

    "Precision": [
        precision_score(y_test, dt_pred),
        precision_score(y_test, rf_pred)
    ],

    "Recall": [
        recall_score(y_test, dt_pred),
        recall_score(y_test, rf_pred)
    ],

    "F1 Score": [
        f1_score(y_test, dt_pred),
        f1_score(y_test, rf_pred)
    ]

})

print("\nMODEL COMPARISON")

print(comparison.round(4))


# -----------------------------------------
# 15. Visualize Model Comparison
# -----------------------------------------

comparison.set_index("Model").plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Decision Tree vs Random Forest")

plt.ylabel("Score")

plt.ylim(0, 1.05)

plt.xticks(rotation=0)

plt.grid(axis="y")

plt.legend(loc="lower right")

plt.show()


# -----------------------------------------
# 16. Final Summary
# -----------------------------------------

print("\nRANDOM FOREST SUMMARY")

print("--------------------------")

print("Number of Trees:", rf_model.n_estimators)

print("Number of Features:", X.shape[1])

print(
    "Random Forest Accuracy:",
    round(accuracy_score(y_test, rf_pred), 4)
)

print(
    "Decision Tree Accuracy:",
    round(accuracy_score(y_test, dt_pred), 4)
)