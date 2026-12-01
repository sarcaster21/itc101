"""
Handwritten Digit Recognition
Classifies handwritten digits (0-9) from 8x8 pixel images
using a Support Vector Machine (SVM).
"""

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
data = load_digits()
X, y = data.data, data.target

print(f"Dataset shape: {X.shape} (samples x pixels)")
print(f"Image size: 8x8 pixels, {len(set(y))} classes (digits 0-9)")

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = SVC(kernel="rbf", gamma=0.001, C=10)
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
