import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error, r2_score


# ---------------------------------------
# 1. Generate Nonlinear Dataset
# ---------------------------------------

np.random.seed(42)

X = np.linspace(0, 10, 200)

y = (
    3 * X**2
    + 2 * X
    + 5
    + np.random.normal(0, 15, 200)
)

X = X.reshape(-1, 1)

print("DATASET OVERVIEW")
print("----------------")

print("Input Shape:", X.shape)
print("Output Shape:", y.shape)


# ---------------------------------------
# 2. Split Dataset
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ---------------------------------------
# 3. Train Linear Regression
# ---------------------------------------

linear_model = LinearRegression()

linear_model.fit(X_train, y_train)

linear_predictions = linear_model.predict(X_test)


# ---------------------------------------
# 4. Create Polynomial Features
# ---------------------------------------

degree = 2

poly = PolynomialFeatures(
    degree=degree,
    include_bias=False
)

X_train_poly = poly.fit_transform(X_train)

X_test_poly = poly.transform(X_test)


# ---------------------------------------
# 5. Train Polynomial Regression
# ---------------------------------------

poly_model = LinearRegression()

poly_model.fit(X_train_poly, y_train)

poly_predictions = poly_model.predict(X_test_poly)


# ---------------------------------------
# 6. Evaluate Linear Regression
# ---------------------------------------

linear_rmse = np.sqrt(
    mean_squared_error(y_test, linear_predictions)
)

linear_r2 = r2_score(
    y_test,
    linear_predictions
)


# ---------------------------------------
# 7. Evaluate Polynomial Regression
# ---------------------------------------

poly_rmse = np.sqrt(
    mean_squared_error(y_test, poly_predictions)
)

poly_r2 = r2_score(
    y_test,
    poly_predictions
)


# ---------------------------------------
# 8. Compare Models
# ---------------------------------------

comparison = pd.DataFrame({
    "Model": [
        "Linear Regression",
        "Polynomial Regression"
    ],

    "RMSE": [
        linear_rmse,
        poly_rmse
    ],

    "R2 Score": [
        linear_r2,
        poly_r2
    ]
})

print("\nMODEL COMPARISON")
print("----------------")

print(comparison.round(3).to_string(index=False))


# ---------------------------------------
# 9. Display Polynomial Coefficients
# ---------------------------------------

print("\nPOLYNOMIAL MODEL PARAMETERS")
print("---------------------------")

print("Intercept:", poly_model.intercept_)

print(
    "Coefficients:",
    poly_model.coef_
)


# ---------------------------------------
# 10. Visualize Both Models
# ---------------------------------------

X_plot = np.linspace(
    X.min(),
    X.max(),
    300
).reshape(-1, 1)

linear_plot_predictions = linear_model.predict(
    X_plot
)

poly_plot_predictions = poly_model.predict(
    poly.transform(X_plot)
)

plt.figure(figsize=(10, 6))

plt.scatter(
    X,
    y,
    alpha=0.5,
    label="Original Data"
)

plt.plot(
    X_plot,
    linear_plot_predictions,
    label="Linear Regression"
)

plt.plot(
    X_plot,
    poly_plot_predictions,
    label="Polynomial Regression"
)

plt.title("Linear vs Polynomial Regression")

plt.xlabel("X")

plt.ylabel("Y")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig("day61_regression_comparison.png")

plt.show()


# ---------------------------------------
# 11. Compare Different Polynomial Degrees
# ---------------------------------------

degrees = [1, 2, 3, 5, 10]

results = []

for degree in degrees:

    polynomial = PolynomialFeatures(
        degree=degree,
        include_bias=False
    )

    X_train_transformed = polynomial.fit_transform(
        X_train
    )

    X_test_transformed = polynomial.transform(
        X_test
    )

    model = LinearRegression()

    model.fit(
        X_train_transformed,
        y_train
    )

    train_predictions = model.predict(
        X_train_transformed
    )

    test_predictions = model.predict(
        X_test_transformed
    )

    train_rmse = np.sqrt(
        mean_squared_error(
            y_train,
            train_predictions
        )
    )

    test_rmse = np.sqrt(
        mean_squared_error(
            y_test,
            test_predictions
        )
    )

    results.append({
        "Degree": degree,
        "Training RMSE": train_rmse,
        "Testing RMSE": test_rmse
    })


degree_results = pd.DataFrame(results)

print("\nPOLYNOMIAL DEGREE COMPARISON")
print("----------------------------")

print(degree_results.round(3).to_string(index=False))