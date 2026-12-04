import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_california_housing

from sklearn.model_selection import (
    train_test_split,
    KFold,
    cross_val_score
)

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ---------------------------------------
# 1. Load Dataset
# ---------------------------------------

housing = fetch_california_housing()

X = pd.DataFrame(
    housing.data,
    columns=housing.feature_names
)

y = pd.Series(housing.target)

print("DATASET OVERVIEW")
print("----------------")

print(X.head())

print("\nDataset Shape:", X.shape)

print("\nTarget Description:")
print(housing.DESCR[:500])


# ---------------------------------------
# 2. Train-Test Split
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nDATA SPLITTING")
print("--------------")

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# ---------------------------------------
# 3. Define Models
# ---------------------------------------

models = {
    "Linear Regression": LinearRegression(),

    "Decision Tree": DecisionTreeRegressor(
        random_state=42,
        max_depth=10
    ),

    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        max_depth=15,
        n_jobs=-1
    )
}


# ---------------------------------------
# 4. K-Fold Cross-Validation
# ---------------------------------------

kfold = KFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

cv_results = []

for name, model in models.items():

    scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=kfold,
        scoring="r2",
        n_jobs=-1
    )

    cv_results.append({
        "Model": name,
        "Mean CV R2": scores.mean(),
        "Standard Deviation": scores.std()
    })

    print(f"\n{name}")
    print("Fold Scores:", np.round(scores, 3))
    print("Mean R2:", round(scores.mean(), 4))
    print("Standard Deviation:", round(scores.std(), 4))


# ---------------------------------------
# 5. Compare Cross-Validation Results
# ---------------------------------------

cv_df = pd.DataFrame(cv_results)

print("\nCROSS-VALIDATION COMPARISON")
print("---------------------------")

print(cv_df.round(4).to_string(index=False))


# ---------------------------------------
# 6. Train and Evaluate Models
# ---------------------------------------

evaluation_results = []

for name, model in models.items():

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)

    mse = mean_squared_error(y_test, y_pred)

    rmse = np.sqrt(mse)

    r2 = r2_score(y_test, y_pred)

    evaluation_results.append({
        "Model": name,
        "MAE": mae,
        "RMSE": rmse,
        "R2 Score": r2
    })


# ---------------------------------------
# 7. Display Test Results
# ---------------------------------------

evaluation_df = pd.DataFrame(evaluation_results)

print("\nTEST DATASET EVALUATION")
print("-----------------------")

print(evaluation_df.round(4).to_string(index=False))


# ---------------------------------------
# 8. Visualize CV Scores
# ---------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(
    cv_df["Model"],
    cv_df["Mean CV R2"]
)

plt.title("Model Comparison Using Cross-Validation")

plt.xlabel("Machine Learning Models")

plt.ylabel("Mean Cross-Validation R2")

plt.tight_layout()

plt.savefig("day62_cross_validation_comparison.png")

plt.show()


# ---------------------------------------
# 9. Visualize Test R2 Scores
# ---------------------------------------

plt.figure(figsize=(9, 5))

plt.bar(
    evaluation_df["Model"],
    evaluation_df["R2 Score"]
)

plt.title("Model Performance on Test Dataset")

plt.xlabel("Machine Learning Models")

plt.ylabel("Test R2 Score")

plt.tight_layout()

plt.savefig("day62_test_performance.png")

plt.show()