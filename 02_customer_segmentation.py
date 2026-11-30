
import pandas as pd
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# ==========================================
# 1. LOAD CUSTOMER DATASET
# ==========================================

df = pd.read_csv("customer_data.csv")

# ==========================================
# 2. SELECT FEATURES FOR CLUSTERING
# ==========================================

features = [
    "Age",
    "Annual_Income",
    "Spending_Score",
    "Purchase_Frequency",
    "Average_Order_Value",
    "Recency_Days"
]

X = df[features]

# ==========================================
# 3. SCALE FEATURES
# ==========================================

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ==========================================
# 4. EVALUATE CLUSTER COUNTS
# ==========================================

scores = []

for k in range(2, 7):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    score = silhouette_score(X_scaled, labels)

    scores.append({
        "Number_of_Clusters": k,
        "Silhouette_Score": score
    })

score_df = pd.DataFrame(scores)

# Select cluster count with highest silhouette score
best_k = int(
    score_df.loc[
        score_df["Silhouette_Score"].idxmax(),
        "Number_of_Clusters"
    ]
)

# ==========================================
# 5. TRAIN FINAL K-MEANS MODEL
# ==========================================

final_model = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

df["Cluster"] = final_model.fit_predict(X_scaled)

# ==========================================
# 6. SAVE CLUSTERED CUSTOMER DATA
# ==========================================

df.to_csv("customer_segments.csv", index=False)

# ==========================================
# 7. CREATE CUSTOMER SEGMENT SUMMARY
# ==========================================

summary = df.groupby("Cluster").agg(
    Customer_Count=("Customer_ID", "count"),
    Average_Age=("Age", "mean"),
    Average_Income=("Annual_Income", "mean"),
    Average_Spending_Score=("Spending_Score", "mean"),
    Average_Purchase_Frequency=("Purchase_Frequency", "mean"),
    Average_Order_Value=("Average_Order_Value", "mean"),
    Average_Recency=("Recency_Days", "mean")
).round(2)

summary["Customer_Percentage"] = (
    summary["Customer_Count"] / len(df) * 100
).round(2)

summary = summary.reset_index()

summary.to_csv("segment_summary.csv", index=False)

# ==========================================
# 8. SAVE CLUSTER EVALUATION SCORES
# ==========================================

score_df.to_csv("cluster_evaluation.csv", index=False)

# ==========================================
# 9. DISPLAY RESULTS
# ==========================================

print("=" * 50)
print("CUSTOMER SEGMENTATION ANALYSIS")
print("=" * 50)

print("\nOptimal Number of Clusters:", best_k)

print("\nCluster Evaluation Scores:")
print(score_df.to_string(index=False))

print("\nCustomer Segment Summary:")
print(summary.to_string(index=False))

print("\nGenerated Files:")
print("1. customer_segments.csv")
print("2. segment_summary.csv")
print("3. cluster_evaluation.csv")

print("\nCustomer segmentation analysis completed!")
