# Handwritten Digit Recognition

## Problem Statement
Classify handwritten digits (0–9) from low-resolution 8x8 pixel
grayscale images — a classic multi-class classification problem
and a simplified entry point into computer vision.

## Dataset
**Source:** `sklearn.datasets.load_digits` (built-in, no download required)
- 1,797 samples, 64 features (flattened 8x8 pixel intensity values)
- 10 balanced classes (digits 0 through 9)

## Approach
1. Load the built-in Digits dataset
2. Split into 80% train / 20% test
3. Train a Support Vector Machine with RBF kernel (well-suited for
   high-dimensional, non-linear image data)
4. Evaluate using accuracy and per-class classification report

## Result
- **Accuracy:** ~98–99%
- SVM with RBF kernel performs strongly on this dataset even
  without deep learning, showing well-tuned classical ML can rival
  neural approaches on small, clean image datasets

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
