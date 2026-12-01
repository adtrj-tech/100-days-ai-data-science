import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ---------------------------------------
# 1. Generate Dataset
# ---------------------------------------

np.random.seed(42)

number_of_houses = 300

area = np.random.randint(500, 3000, number_of_houses)

bedrooms = np.random.randint(1, 6, number_of_houses)

bathrooms = np.random.randint(1, 4, number_of_houses)

age = np.random.randint(1, 30, number_of_houses)

parking = np.random.randint(0, 3, number_of_houses)


# Generate house prices

price = (
    0.04 * area
    + 8 * bedrooms
    + 5 * bathrooms
    - 0.5 * age
    + 3 * parking
    + 10
    + np.random.normal(0, 8, number_of_houses)
)


# Create DataFrame

df = pd.DataFrame({
    "Area": area,
    "Bedrooms": bedrooms,
    "Bathrooms": bathrooms,
    "Age": age,
    "Parking": parking,
    "Price": price
})


# ---------------------------------------
# 2. Explore Dataset
# ---------------------------------------

print("\nDATASET OVERVIEW")
print("----------------")

print(df.head())

print("\nDataset Shape:", df.shape)

print("\nStatistical Summary")

print(df.describe().round(2))


# ---------------------------------------
# 3. Define Independent and Dependent Variables
# ---------------------------------------

X = df[
    ["Area", "Bedrooms", "Bathrooms", "Age", "Parking"]
]

y = df["Price"]


# ---------------------------------------
# 4. Split Dataset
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
# 5. Create Model
# ---------------------------------------

model = LinearRegression()


# ---------------------------------------
# 6. Train Model
# ---------------------------------------

model.fit(X_train, y_train)

print("\nMODEL COEFFICIENTS")
print("------------------")

for feature, coefficient in zip(
    X.columns,
    model.coef_
):
    print(feature, ":", round(coefficient, 4))

print("\nIntercept:", round(model.intercept_, 4))


# ---------------------------------------
# 7. Make Predictions
# ---------------------------------------

y_pred = model.predict(X_test)

results = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

print("\nPREDICTION RESULTS")
print("------------------")

print(results.head(10).round(2))


# ---------------------------------------
# 8. Model Evaluation
# ---------------------------------------

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("\nMODEL EVALUATION")
print("----------------")

print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))


# ---------------------------------------
# 9. Predict New House Price
# ---------------------------------------

new_house = pd.DataFrame({
    "Area": [1800],
    "Bedrooms": [3],
    "Bathrooms": [2],
    "Age": [5],
    "Parking": [1]
})

predicted_price = model.predict(new_house)

print("\nNEW HOUSE PRICE PREDICTION")
print("--------------------------")

print(
    "Predicted House Price:",
    round(predicted_price[0], 2),
    "Lakhs"
)


# ---------------------------------------
# 10. Feature Coefficient Visualization
# ---------------------------------------

coefficients = pd.Series(
    model.coef_,
    index=X.columns
)

plt.figure(figsize=(9, 5))

coefficients.plot(kind="bar")

plt.title("Multiple Linear Regression Coefficients")

plt.xlabel("Features")

plt.ylabel("Coefficient Value")

plt.tight_layout()

plt.savefig("day60_feature_coefficients.png")

plt.show()


# ---------------------------------------
# 11. Actual vs Predicted Visualization
# ---------------------------------------

plt.figure(figsize=(8, 6))

plt.scatter(y_test, y_pred)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--"
)

plt.title("Actual vs Predicted House Prices")

plt.xlabel("Actual Price (Lakhs)")

plt.ylabel("Predicted Price (Lakhs)")

plt.tight_layout()

plt.savefig("day60_actual_vs_predicted.png")

plt.show()