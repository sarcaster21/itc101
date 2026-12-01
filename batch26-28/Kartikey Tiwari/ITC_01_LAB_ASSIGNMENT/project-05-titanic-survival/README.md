# Titanic Survival Prediction

## Problem Statement
Predict whether a Titanic passenger survived based on demographic
and travel features (class, sex, age, fare, etc.) — a well-known
introductory classification problem combining EDA with modeling.

## Dataset
**Source:** `seaborn.load_dataset("titanic")` (fetched from seaborn's
public data repository, no manual download required)
- 891 passenger records, 15 original columns (8 used after cleaning)

## Approach
1. Load the Titanic dataset via seaborn
2. Perform EDA: survival rate by sex and passenger class
3. Clean data: fill missing age with median, missing embarked with
   mode, encode categorical variables (sex, embarked) numerically
4. Split into 80% train / 20% test (stratified)
5. Train a Random Forest Classifier
6. Evaluate using accuracy, classification report, and feature
   importance ranking

## Result
- **Accuracy:** ~80–83%
- EDA reveals women had ~74% survival rate vs ~19% for men
- Sex, fare, and passenger class emerge as the strongest predictors
  — consistent with the "women and children first" historical policy

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
