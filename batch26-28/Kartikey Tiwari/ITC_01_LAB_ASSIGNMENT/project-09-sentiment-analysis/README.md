# Simple Sentiment Analysis

## Problem Statement
Classify short text reviews as **positive** or **negative** using
a basic NLP pipeline — an introductory text classification problem
combining feature extraction (TF-IDF) with a Naive Bayes classifier.

## Dataset
**Source:** Self-curated, hand-labeled dataset (20 short reviews,
10 positive / 10 negative) — built directly into the script to
keep the project fully self-contained with no external download

## Approach
1. Build a small labeled dataset of positive/negative text reviews
2. Split into 70% train / 30% test (stratified)
3. Convert text to numerical features using TF-IDF vectorization
   with English stop-word removal
4. Train a Multinomial Naive Bayes classifier — a standard choice
   for text classification tasks
5. Evaluate on the test split and on two unseen custom sentences

## Result
- **Accuracy:** ~83–100% (varies due to very small dataset size)
- Correctly classifies clearly positive/negative unseen sentences
- Demonstrates the full NLP pipeline: text -> vectorization ->
  classification, foundational for larger sentiment analysis systems

## How to Run
```bash
pip install -r requirements.txt
python main.py
```

## Note
This uses a deliberately small, self-contained dataset for
reproducibility without internet access. For production use,
scale up with a larger labeled corpus (e.g., IMDB reviews, Twitter
sentiment datasets).
