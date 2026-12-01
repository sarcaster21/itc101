# Penguin Species Classification

## Problem Statement
Classify penguins into one of three species — Adelie, Chinstrap,
or Gentoo — based on physical measurements (bill length, bill
depth, flipper length, body mass). A modern, cleaner alternative
to the Iris dataset for classification practice.

## Dataset
**Source:** `seaborn.load_dataset("penguins")` (fetched from
seaborn's public data repository, no manual download required)
- 344 samples (333 after dropping missing values), 4 numeric features
- 3 species collected from islands in the Palmer Archipelago, Antarctica

## Approach
1. Load the Penguins dataset via seaborn, drop rows with missing values
2. Select 4 physical measurement features
3. Split into 80% train / 20% test (stratified)
4. Standardize features — essential for distance-based KNN
5. Train a K-Nearest Neighbors classifier (k=5)
6. Evaluate using accuracy and classification report

## Result
- **Accuracy:** ~98–100%
- Flipper length and body mass provide strong separation for
  Gentoo penguins, while bill depth helps distinguish Adelie
  from Chinstrap

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
