# Day 65 - Decision Tree Classification

# -----------------------------------------
# 1. Import Libraries
# -----------------------------------------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer

from sklearn.model_selection import train_test_split

from sklearn.tree import (
    DecisionTreeClassifier,
    plot_tree
)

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
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42
)


# -----------------------------------------
# 5. Train Model
# -----------------------------------------

dt_model.fit(X_train, y_train)

print("\nDecision Tree Training Completed!")


# -----------------------------------------
# 6. Make Predictions
# -----------------------------------------

y_pred = dt_model.predict(X_test)


# -----------------------------------------
# 7. Model Evaluation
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
# 8. Classification Report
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
# 9. Confusion Matrix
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

plt.title("Decision Tree Confusion Matrix")

plt.show()


# -----------------------------------------
# 10. Visualize Decision Tree
# -----------------------------------------

plt.figure(figsize=(24, 12))

plot_tree(
    dt_model,
    feature_names=data.feature_names,
    class_names=data.target_names,
    filled=True,
    rounded=True,
    fontsize=8
)

plt.title("Decision Tree Visualization")

plt.show()


# -----------------------------------------
# 11. Feature Importance
# -----------------------------------------

feature_importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": dt_model.feature_importances_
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

plt.title("Top 10 Feature Importances")

plt.xlabel("Importance")

plt.ylabel("Feature")

plt.show()


# -----------------------------------------
# 12. Experiment with Tree Depth
# -----------------------------------------

depth_values = range(1, 16)

train_scores = []
test_scores = []

for depth in depth_values:

    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    model.fit(X_train, y_train)

    train_scores.append(
        model.score(X_train, y_train)
    )

    test_scores.append(
        model.score(X_test, y_test)
    )


# Visualize Results

plt.figure(figsize=(10, 5))

plt.plot(
    list(depth_values),
    train_scores,
    marker="o",
    label="Training Accuracy"
)

plt.plot(
    list(depth_values),
    test_scores,
    marker="o",
    label="Testing Accuracy"
)

plt.xlabel("Maximum Tree Depth")

plt.ylabel("Accuracy")

plt.title("Decision Tree - Overfitting Analysis")

plt.legend()

plt.grid(True)

plt.show()


# -----------------------------------------
# 13. Final Summary
# -----------------------------------------

print("\nDECISION TREE SUMMARY")

print("--------------------------")

print("Tree Depth:", dt_model.get_depth())

print("Number of Leaves:", dt_model.get_n_leaves())

print("Test Accuracy:", round(accuracy, 4))

print("Test Precision:", round(precision, 4))

print("Test Recall:", round(recall, 4))

print("Test F1 Score:", round(f1, 4))