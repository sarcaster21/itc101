"""
Titanic Survival Prediction
Predicts passenger survival using demographic and ticket features,
with exploratory data analysis (EDA) and a Random Forest classifier.
"""

import seaborn as sns
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset (fetched from seaborn's built-in data repository)
df = sns.load_dataset("titanic")

print("Dataset shape:", df.shape)
print("\nSurvival rate by sex:")
print(df.groupby("sex")["survived"].mean())
print("\nSurvival rate by passenger class:")
print(df.groupby("pclass")["survived"].mean())

# --- Preprocessing ---
df = df[["survived", "pclass", "sex", "age", "sibsp", "parch", "fare", "embarked"]].copy()
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["sex"] = df["sex"].map({"male": 0, "female": 1})
df["embarked"] = df["embarked"].map({"S": 0, "C": 1, "Q": 2})

X = df.drop("survived", axis=1)
y = df["survived"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train model
model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nFeature Importances:")
for name, importance in sorted(
    zip(X.columns, model.feature_importances_), key=lambda x: x[1], reverse=True
):
    print(f"  {name}: {importance:.3f}")
