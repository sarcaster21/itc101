"""
Simple Sentiment Analysis
Classifies short text reviews as positive or negative using
a Naive Bayes classifier on TF-IDF features.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# --- Small curated sentiment dataset (self-contained, no download needed) ---
reviews = [
    ("The product quality is amazing, I love it!", 1),
    ("Absolutely fantastic experience, highly recommend.", 1),
    ("Best purchase I've made this year.", 1),
    ("Great value for money, works perfectly.", 1),
    ("I am extremely satisfied with the service.", 1),
    ("Wonderful design and very easy to use.", 1),
    ("Exceeded my expectations, truly impressive.", 1),
    ("Fast delivery and excellent packaging.", 1),
    ("This is exactly what I needed, perfect fit.", 1),
    ("Superb quality, will buy again.", 1),
    ("Terrible product, completely broke in a day.", 0),
    ("Waste of money, do not recommend.", 0),
    ("Very disappointed with the quality.", 0),
    ("The service was slow and unhelpful.", 0),
    ("Poor design, difficult to use.", 0),
    ("Not worth the price at all.", 0),
    ("Awful experience, would not buy again.", 0),
    ("The item arrived damaged and late.", 0),
    ("Completely useless, does not work as advertised.", 0),
    ("Worst customer service I have ever faced.", 0),
]

df = pd.DataFrame(reviews, columns=["text", "label"])
print(f"Dataset size: {len(df)} labeled reviews")
print(f"Positive: {sum(df.label == 1)}, Negative: {sum(df.label == 0)}")

X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.3, random_state=42, stratify=df["label"]
)

# TF-IDF vectorization
vectorizer = TfidfVectorizer(stop_words="english")
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Predict and evaluate
y_pred = model.predict(X_test_vec)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["negative", "positive"]))

# Test on new custom sentences
new_reviews = [
    "This is the best thing I have ever bought.",
    "Horrible quality, very upset with this purchase.",
]
new_vec = vectorizer.transform(new_reviews)
predictions = model.predict(new_vec)
print("\nPredictions on new reviews:")
for text, pred in zip(new_reviews, predictions):
    label = "Positive" if pred == 1 else "Negative"
    print(f"  '{text}' -> {label}")
