
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

print("=" * 55)
print("CUSTOMER SEGMENTATION - DATA VISUALIZATION")
print("=" * 55)

# Load customer data
df = pd.read_csv("customer_segments.csv")
summary = pd.read_csv("segment_summary.csv")
category = pd.read_csv("category_preference_analysis.csv")
frequency = pd.read_csv("purchase_frequency_analysis.csv")

# 1. Customer Segment Distribution
plt.figure(figsize=(9, 6))
plt.bar(
    summary["Cluster"].astype(str),
    summary["Customer_Count"]
)
plt.title("Customer Segment Distribution")
plt.xlabel("Customer Cluster")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("01_customer_segment_distribution.png", dpi=300)
plt.close()

# 2. Income vs Spending Score
plt.figure(figsize=(9, 6))
for cluster in sorted(df["Cluster"].unique()):
    data = df[df["Cluster"] == cluster]
    plt.scatter(
        data["Annual_Income"],
        data["Spending_Score"],
        label=f"Cluster {cluster}",
        alpha=0.7
    )

plt.title("Annual Income vs Spending Score")
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.legend()
plt.tight_layout()
plt.savefig("02_income_vs_spending.png", dpi=300)
plt.close()

# 3. Product Category Preferences
plt.figure(figsize=(10, 6))
plt.bar(
    category["Product_Category_Preference"],
    category["Customer_Count"]
)
plt.title("Customer Product Category Preferences")
plt.xlabel("Product Category")
plt.ylabel("Number of Customers")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig("03_category_preferences.png", dpi=300)
plt.close()

# 4. Purchase Frequency by Segment
plt.figure(figsize=(9, 6))
plt.bar(
    summary["Cluster"].astype(str),
    summary["Average_Purchase_Frequency"]
)
plt.title("Average Purchase Frequency by Customer Segment")
plt.xlabel("Customer Cluster")
plt.ylabel("Average Purchase Frequency")
plt.tight_layout()
plt.savefig("04_purchase_frequency_by_segment.png", dpi=300)
plt.close()

# 5. Average Order Value by Segment
plt.figure(figsize=(9, 6))
plt.bar(
    summary["Cluster"].astype(str),
    summary["Average_Order_Value"]
)
plt.title("Average Order Value by Customer Segment")
plt.xlabel("Customer Cluster")
plt.ylabel("Average Order Value")
plt.tight_layout()
plt.savefig("05_average_order_value_by_segment.png", dpi=300)
plt.close()

# 6. Spending Level Distribution
plt.figure(figsize=(9, 6))
plt.bar(
    ["Low", "Medium", "High"],
    [
        len(df[df["Spending_Score"] <= 40]),
        len(df[(df["Spending_Score"] > 40) & (df["Spending_Score"] <= 70)]),
        len(df[df["Spending_Score"] > 70])
    ]
)
plt.title("Customer Spending Level Distribution")
plt.xlabel("Spending Level")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("06_spending_level_distribution.png", dpi=300)
plt.close()

# 7. Customer Clusters - PCA Visualization
features = [
    "Age",
    "Annual_Income",
    "Spending_Score",
    "Purchase_Frequency",
    "Average_Order_Value",
    "Recency_Days"
]

scaler = StandardScaler()
scaled_data = scaler.fit_transform(df[features])

pca = PCA(n_components=2)
pca_data = pca.fit_transform(scaled_data)

plt.figure(figsize=(9, 6))

for cluster in sorted(df["Cluster"].unique()):
    mask = df["Cluster"] == cluster
    plt.scatter(
        pca_data[mask, 0],
        pca_data[mask, 1],
        label=f"Cluster {cluster}",
        alpha=0.7
    )

plt.title("Customer Segmentation Visualization using PCA")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()
plt.tight_layout()
plt.savefig("07_customer_clusters_pca.png", dpi=300)
plt.close()

# Save visualization information
visualization_summary = [
    "CUSTOMER SEGMENTATION - VISUALIZATION REPORT",
    "=" * 55,
    "",
    f"Total customers visualized: {len(df)}",
    f"Number of customer clusters: {df['Cluster'].nunique()}",
    f"Number of product categories: {df['Product_Category_Preference'].nunique()}",
    "",
    "Charts Generated:",
    "1. Customer Segment Distribution",
    "2. Annual Income vs Spending Score",
    "3. Product Category Preferences",
    "4. Purchase Frequency by Segment",
    "5. Average Order Value by Segment",
    "6. Spending Level Distribution",
    "7. Customer Clusters using PCA",
    "",
    "Note: Dataset contains simulated customer information."
]

with open("visualization_report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(visualization_summary))

print("\nVISUALIZATION FILES GENERATED:")

files = [
    "01_customer_segment_distribution.png",
    "02_income_vs_spending.png",
    "03_category_preferences.png",
    "04_purchase_frequency_by_segment.png",
    "05_average_order_value_by_segment.png",
    "06_spending_level_distribution.png",
    "07_customer_clusters_pca.png",
    "visualization_report.txt"
]

for filename in files:
    print(filename)

print("\nAll customer visualization charts created successfully!")
