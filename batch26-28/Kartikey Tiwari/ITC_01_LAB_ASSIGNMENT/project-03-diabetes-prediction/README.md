# Diabetes Progression Prediction

## Problem Statement
Predict a quantitative measure of diabetes disease progression one
year after baseline, using 10 baseline physiological variables — a
regression problem relevant to healthcare analytics.

## Dataset
**Source:** `sklearn.datasets.load_diabetes` (built-in, no download required)
- 442 samples, 10 features (age, sex, BMI, blood pressure, 6 serum
  measurements), all mean-centered and scaled
- Target: continuous disease progression score

## Approach
1. Load the built-in Diabetes dataset
2. Split into 80% train / 20% test
3. Train a simple Linear Regression model
4. Evaluate using RMSE and R² score
5. Rank feature coefficients to interpret which physiological
   factors most strongly predict progression

## Result
- **R² Score:** ~0.45–0.50 (typical for this dataset with linear models)
- BMI and serum measurement s5 (a lipid marker) show the strongest
  positive correlation with disease progression

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
