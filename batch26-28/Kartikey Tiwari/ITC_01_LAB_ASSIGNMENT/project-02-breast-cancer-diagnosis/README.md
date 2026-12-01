# Breast Cancer Diagnosis Prediction

## Problem Statement
Predict whether a breast tumor is **malignant** or **benign** based
on 30 numerical features computed from digitized images of a fine
needle aspirate (FNA) of breast mass — a real-world binary
classification problem in medical diagnostics.

## Dataset
**Source:** `sklearn.datasets.load_breast_cancer` (built-in, no download required)
- 569 samples, 30 features (radius, texture, perimeter, area, etc.)
- 2 classes: malignant (212), benign (357)

## Approach
1. Load the built-in Breast Cancer Wisconsin dataset
2. Split into 80% train / 20% test (stratified to preserve class ratio)
3. Standardize features using `StandardScaler` — critical for
   Logistic Regression to converge properly
4. Train a Logistic Regression classifier
5. Evaluate using accuracy, confusion matrix, and classification report

## Result
- **Accuracy:** ~97–98%
- High recall on malignant cases is prioritized in medical contexts
  since false negatives are more costly than false positives

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
