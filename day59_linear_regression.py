import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ---------------------------------------
# 1. Create Dataset
# ---------------------------------------

np.random.seed(42)

house_area = np.random.randint(500, 2500, 100)

house_price = (
    0.05 * house_area
    + 10
    + np.random.normal(0, 5, 100)
)

df = pd.DataFrame({
    "Area": house_area,
    "Price": house_price
})

print("DATASET OVERVIEW")
print("----------------")

print(df.head())

print("\nDataset Shape:", df.shape)


# ---------------------------------------
# 2. Define X and Y
# ---------------------------------------

X = df[["Area"]]

y = df["Price"]


# ---------------------------------------
# 3. Split Dataset
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTRAINING AND TESTING DATA")
print("-------------------------")

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# ---------------------------------------
# 4. Create Linear Regression Model
# ---------------------------------------

model = LinearRegression()


# ---------------------------------------
# 5. Train Model
# ---------------------------------------

model.fit(X_train, y_train)

print("\nMODEL PARAMETERS")
print("----------------")

print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)


# ---------------------------------------
# 6. Make Predictions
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
# 7. Evaluate Model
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
# 8. Predict New House Price
# ---------------------------------------

new_house = pd.DataFrame({
    "Area": [1500]
})

predicted_price = model.predict(new_house)

print("\nNEW HOUSE PREDICTION")
print("--------------------")

print(
    "Predicted Price:",
    round(predicted_price[0], 2),
    "Lakhs"
)


# ---------------------------------------
# 9. Visualize Regression Line
# ---------------------------------------

plt.figure(figsize=(9, 6))

plt.scatter(
    X,
    y,
    label="Actual Data"
)

plt.plot(
    X,
    model.predict(X),
    label="Regression Line"
)

plt.title("House Price Prediction - Linear Regression")

plt.xlabel("House Area (sq. ft.)")

plt.ylabel("House Price (Lakhs)")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig("day59_linear_regression.png")

plt.show()


# ---------------------------------------
# 10. Actual vs Predicted
# ---------------------------------------

plt.figure(figsize=(8, 6))

plt.scatter(
    y_test,
    y_pred
)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--"
)

plt.title("Actual vs Predicted House Prices")

plt.xlabel("Actual Price")

plt.ylabel("Predicted Price")

plt.tight_layout()

plt.savefig("day59_actual_vs_predicted.png")

plt.show()