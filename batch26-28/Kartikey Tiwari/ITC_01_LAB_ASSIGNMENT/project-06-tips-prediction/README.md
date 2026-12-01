# Restaurant Tips Prediction

## Problem Statement
Predict the tip amount a restaurant customer will leave, based on
total bill, party size, day of week, and other contextual factors —
a regression problem using real-world tabular data.

## Dataset
**Source:** `seaborn.load_dataset("tips")` (fetched from seaborn's
public data repository, no manual download required)
- 244 records from a single restaurant, 7 original features

## Approach
1. Load the Tips dataset via seaborn
2. One-hot encode categorical variables (sex, smoker, day, time)
3. Split into 80% train / 20% test
4. Train a Linear Regression model
5. Evaluate using Mean Absolute Error and R² score
6. Interpret feature coefficients to see what drives tipping behavior

## Result
- **MAE:** ~$0.65–0.75
- **R² Score:** ~0.45–0.50
- Total bill amount is by far the strongest predictor of tip size,
  as expected — larger bills produce larger absolute tips

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
