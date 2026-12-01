"""
Customer Segmentation using K-Means Clustering
Groups synthetic customers into segments based on annual income
and spending score, using unsupervised K-Means clustering.
"""

import numpy as np
import pandas as pd
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# --- Generate synthetic customer data ---
# Simulates: annual income (k INR) and spending score (1-100)
np.random.seed(42)
X, _ = make_blobs(
    n_samples=200, centers=5, n_features=2, cluster_std=1.2, random_state=42
)

df = pd.DataFrame(X, columns=["income_scaled", "spending_scaled"])
# Rescale to realistic ranges: income in lakhs INR, spending score 1-100
df["annual_income_lakhs"] = (df["income_scaled"] * 5 + 15).round(1).clip(lower=1)
df["spending_score"] = (df["spending_scaled"] * 15 + 50).round(0).clip(1, 100)

print("Sample customer data:")
print(df[["annual_income_lakhs", "spending_score"]].head())

# --- Clustering ---
features = df[["annual_income_lakhs", "spending_score"]]
scaler = StandardScaler()
features_scaled = scaler.fit_transform(features)

# Find optimal k using silhouette score
best_k, best_score = 2, -1
for k in range(2, 8):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(features_scaled)
    score = silhouette_score(features_scaled, labels)
    if score > best_score:
        best_k, best_score = k, score

print(f"\nOptimal number of clusters: {best_k} (silhouette score: {best_score:.3f})")

# Final model
model = KMeans(n_clusters=best_k, random_state=42, n_init=10)
df["segment"] = model.fit_predict(features_scaled)

print("\nCustomer segment summary:")
print(df.groupby("segment")[["annual_income_lakhs", "spending_score"]].mean())
print("\nCustomers per segment:")
print(df["segment"].value_counts().sort_index())
