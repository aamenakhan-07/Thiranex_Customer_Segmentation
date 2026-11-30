
import pandas as pd
import numpy as np

print("=" * 55)
print("CUSTOMER BEHAVIOR ANALYSIS")
print("=" * 55)

# Load the segmented customer dataset
df = pd.read_csv("customer_segments.csv")

# 1. Overall customer behavior
overall_summary = pd.DataFrame({
    "Metric": [
        "Total Customers",
        "Average Age",
        "Average Annual Income",
        "Average Spending Score",
        "Average Purchase Frequency",
        "Average Order Value",
        "Average Recency Days"
    ],
    "Value": [
        len(df),
        round(df["Age"].mean(), 2),
        round(df["Annual_Income"].mean(), 2),
        round(df["Spending_Score"].mean(), 2),
        round(df["Purchase_Frequency"].mean(), 2),
        round(df["Average_Order_Value"].mean(), 2),
        round(df["Recency_Days"].mean(), 2)
    ]
})

overall_summary.to_csv("overall_customer_summary.csv", index=False)

# 2. Product category preferences
category_analysis = (
    df.groupby("Product_Category_Preference")
    .agg(
        Customer_Count=("Customer_ID", "count"),
        Average_Income=("Annual_Income", "mean"),
        Average_Spending_Score=("Spending_Score", "mean"),
        Average_Purchase_Frequency=("Purchase_Frequency", "mean"),
        Average_Order_Value=("Average_Order_Value", "mean")
    )
    .round(2)
    .reset_index()
    .sort_values("Customer_Count", ascending=False)
)

category_analysis.to_csv("category_preference_analysis.csv", index=False)

# 3. Customer segment behavior
segment_analysis = (
    df.groupby("Cluster")
    .agg(
        Customer_Count=("Customer_ID", "count"),
        Average_Income=("Annual_Income", "mean"),
        Average_Spending_Score=("Spending_Score", "mean"),
        Average_Purchase_Frequency=("Purchase_Frequency", "mean"),
        Average_Order_Value=("Average_Order_Value", "mean"),
        Average_Recency_Days=("Recency_Days", "mean")
    )
    .round(2)
    .reset_index()
)

segment_analysis.to_csv("segment_behavior_analysis.csv", index=False)

# 4. Spending and purchase frequency groups
df["Spending_Level"] = pd.cut(
    df["Spending_Score"],
    bins=[-1, 40, 70, 100],
    labels=["Low", "Medium", "High"]
)

spending_analysis = (
    df.groupby("Spending_Level", observed=False)
    .agg(
        Customer_Count=("Customer_ID", "count"),
        Average_Income=("Annual_Income", "mean"),
        Average_Purchase_Frequency=("Purchase_Frequency", "mean"),
        Average_Order_Value=("Average_Order_Value", "mean")
    )
    .round(2)
    .reset_index()
)

spending_analysis.to_csv("spending_level_analysis.csv", index=False)

# 5. Purchase frequency groups
df["Purchase_Frequency_Level"] = pd.cut(
    df["Purchase_Frequency"],
    bins=[-1, 8, 18, np.inf],
    labels=["Low", "Medium", "High"]
)

frequency_analysis = (
    df.groupby("Purchase_Frequency_Level", observed=False)
    .agg(
        Customer_Count=("Customer_ID", "count"),
        Average_Spending_Score=("Spending_Score", "mean"),
        Average_Order_Value=("Average_Order_Value", "mean"),
        Average_Recency_Days=("Recency_Days", "mean")
    )
    .round(2)
    .reset_index()
)

frequency_analysis.to_csv("purchase_frequency_analysis.csv", index=False)

# 6. Generate business insights from actual results
top_category = category_analysis.iloc[0]
highest_spending_segment = segment_analysis.loc[
    segment_analysis["Average_Spending_Score"].idxmax()
]
highest_frequency_segment = segment_analysis.loc[
    segment_analysis["Average_Purchase_Frequency"].idxmax()
]
highest_order_value_segment = segment_analysis.loc[
    segment_analysis["Average_Order_Value"].idxmax()
]

insights = [
    "CUSTOMER BEHAVIOR ANALYSIS - BUSINESS INSIGHTS",
    "=" * 55,
    "",
    f"1. Total customers analyzed: {len(df)}",
    f"2. Most preferred product category: {top_category['Product_Category_Preference']} "
    f"({int(top_category['Customer_Count'])} customers).",
    f"3. Highest spending score: Cluster {int(highest_spending_segment['Cluster'])} "
    f"with average score {highest_spending_segment['Average_Spending_Score']:.2f}.",
    f"4. Highest purchase frequency: Cluster {int(highest_frequency_segment['Cluster'])} "
    f"with average frequency {highest_frequency_segment['Average_Purchase_Frequency']:.2f}.",
    f"5. Highest average order value: Cluster {int(highest_order_value_segment['Cluster'])} "
    f"with average order value Rs. {highest_order_value_segment['Average_Order_Value']:.2f}.",
    "",
    "RECOMMENDATIONS",
    "-" * 55,
    "- Use loyalty programs to encourage repeat purchases.",
    "- Create targeted offers based on customer spending behavior.",
    "- Promote popular product categories through relevant campaigns.",
    "- Develop re-engagement campaigns for customers with older recency.",
    "- Offer personalized recommendations based on customer preferences.",
    "",
    "Note: This project uses a simulated customer dataset."
]

with open("customer_behavior_insights.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(insights))

# Display results
print("\nOVERALL CUSTOMER SUMMARY")
print(overall_summary.to_string(index=False))

print("\nPRODUCT CATEGORY PREFERENCE")
print(category_analysis.to_string(index=False))

print("\nCUSTOMER SEGMENT BEHAVIOR")
print(segment_analysis.to_string(index=False))

print("\nSPENDING LEVEL ANALYSIS")
print(spending_analysis.to_string(index=False))

print("\nPURCHASE FREQUENCY ANALYSIS")
print(frequency_analysis.to_string(index=False))

print("\nGenerated Files:")
print("1. overall_customer_summary.csv")
print("2. category_preference_analysis.csv")
print("3. segment_behavior_analysis.csv")
print("4. spending_level_analysis.csv")
print("5. purchase_frequency_analysis.csv")
print("6. customer_behavior_insights.txt")

print("\nCustomer behavior analysis completed!")
