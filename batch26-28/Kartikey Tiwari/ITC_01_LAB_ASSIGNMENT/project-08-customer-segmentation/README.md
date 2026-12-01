# Customer Segmentation using K-Means Clustering

## Problem Statement
Group customers into distinct segments based on annual income and
spending behavior, without predefined labels — a classic
unsupervised learning problem used in marketing analytics for
targeted campaigns.

## Dataset
**Source:** Synthetically generated using `sklearn.datasets.make_blobs`
- 200 synthetic customers with two features: annual income (in
  lakhs INR) and spending score (1–100)
- Generated with 5 underlying cluster centers to simulate realistic
  customer segments

## Approach
1. Generate synthetic customer data with realistic income/spending ranges
2. Standardize features (critical for K-Means, which is distance-based)
3. Determine the optimal number of clusters using silhouette score
   across k = 2 to 7
4. Fit final K-Means model with the optimal k
5. Summarize each segment's average income and spending profile

## Result
- Optimal cluster count identified automatically via silhouette
  analysis (typically converges to 5, matching the underlying
  synthetic structure)
- Produces clearly separated customer segments — e.g., high income/
  high spending, low income/high spending, average across the board
  — the kind of insight used to design targeted marketing strategies

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
