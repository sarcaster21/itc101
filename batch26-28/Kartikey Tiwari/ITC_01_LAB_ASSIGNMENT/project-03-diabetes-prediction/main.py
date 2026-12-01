"""
Diabetes Progression Prediction
Predicts a quantitative measure of disease progression one year
after baseline using Linear Regression.
"""

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# Load dataset
data = load_diabetes()
X, y = data.data, data.target

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print(f"RMSE: {rmse:.2f}")
print(f"R^2 Score: {r2:.3f}")

# Coefficient interpretation
print("\nFeature Coefficients (impact on disease progression):")
for name, coef in sorted(
    zip(data.feature_names, model.coef_), key=lambda x: abs(x[1]), reverse=True
):
    print(f"  {name}: {coef:.2f}")
