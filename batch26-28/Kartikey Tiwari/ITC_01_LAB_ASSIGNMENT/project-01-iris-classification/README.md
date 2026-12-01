# Iris Flower Classification

## Problem Statement
Classify iris flowers into three species — Setosa, Versicolor,
and Virginica — based on four physical measurements: sepal length,
sepal width, petal length, and petal width.

## Dataset
**Source:** `sklearn.datasets.load_iris` (built-in, no download required)
- 150 samples, 4 features, 3 balanced classes (50 each)
- Classic beginner dataset introduced by R.A. Fisher (1936)

## Approach
1. Load the built-in Iris dataset
2. Split into 80% train / 20% test
3. Train a Decision Tree Classifier (max_depth=4 to avoid overfitting)
4. Evaluate using accuracy and classification report
5. Inspect feature importance to identify which measurement matters most

## Result
- **Accuracy:** ~93–100% (varies slightly with random_state)
- Petal length and petal width are consistently the most important
  features for classification — sepal measurements contribute less

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
