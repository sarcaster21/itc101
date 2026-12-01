"""
Restaurant Tips Prediction
Predicts the tip amount a customer will leave based on bill amount,
party size, and other dining context, using Linear Regression.
"""

import seaborn as sns
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset (fetched from seaborn's built-in data repository)
df = sns.load_dataset("tips")

print("Dataset shape:", df.shape)
print("\nAverage tip percentage:", (df["tip"] / df["total_bill"] * 100).mean(), "%")

# --- Preprocessing ---
df_encoded = pd.get_dummies(
    df, columns=["sex", "smoker", "day", "time"], drop_first=True
)

X = df_encoded.drop("tip", axis=1)
y = df_encoded["tip"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"\nMean Absolute Error: ${mae:.2f}")
print(f"R^2 Score: {r2:.3f}")

print("\nFeature Coefficients:")
for name, coef in sorted(
    zip(X.columns, model.coef_), key=lambda x: abs(x[1]), reverse=True
):
    print(f"  {name}: {coef:.3f}")
