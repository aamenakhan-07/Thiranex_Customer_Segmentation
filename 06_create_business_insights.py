
import pandas as pd

print("=" * 60)
print("CUSTOMER SEGMENTATION - BUSINESS INSIGHTS")
print("=" * 60)

# Load actual project data
df = pd.read_csv("customer_segments.csv")
segments = pd.read_csv("segment_summary.csv")
categories = pd.read_csv("category_preference_analysis.csv")
frequency = pd.read_csv("purchase_frequency_analysis.csv")

# Overall metrics
total_customers = len(df)
avg_income = df["Annual_Income"].mean()
avg_spending = df["Spending_Score"].mean()
avg_frequency = df["Purchase_Frequency"].mean()
avg_order_value = df["Average_Order_Value"].mean()
avg_recency = df["Recency_Days"].mean()

# Identify important findings
largest_segment = segments.loc[segments["Customer_Count"].idxmax()]
highest_spending = segments.loc[segments["Average_Spending_Score"].idxmax()]
highest_frequency = segments.loc[
    segments["Average_Purchase_Frequency"].idxmax()
]
highest_order_value = segments.loc[
    segments["Average_Order_Value"].idxmax()
]
highest_income = segments.loc[segments["Average_Income"].idxmax()]

top_category = categories.iloc[0]
highest_category_income = categories.loc[
    categories["Average_Income"].idxmax()
]
highest_category_frequency = categories.loc[
    categories["Average_Purchase_Frequency"].idxmax()
]

low_frequency = frequency.loc[
    frequency["Purchase_Frequency_Level"] == "Low"
].iloc[0]

high_frequency = frequency.loc[
    frequency["Purchase_Frequency_Level"] == "High"
].iloc[0]

# Build detailed report
report = f"""
CUSTOMER SEGMENTATION PROJECT
BUSINESS INSIGHTS AND RECOMMENDATIONS
{"=" * 65}

1. PROJECT OVERVIEW
{"-" * 65}

This project analyzes customer demographic and purchasing behavior
using Python, Pandas, Scikit-learn and K-Means clustering.

The dataset contains {total_customers} simulated customer records.
Customers were grouped into {df["Cluster"].nunique()} segments
based on their income, spending and purchasing characteristics.

2. OVERALL CUSTOMER INSIGHTS
{"-" * 65}

Total Customers: {total_customers}
Average Annual Income: Rs. {avg_income:,.2f}
Average Spending Score: {avg_spending:.2f}
Average Purchase Frequency: {avg_frequency:.2f}
Average Order Value: Rs. {avg_order_value:,.2f}
Average Recency: {avg_recency:.2f} days

3. CUSTOMER SEGMENT ANALYSIS
{"-" * 65}

Largest Customer Segment:
Cluster {int(largest_segment["Cluster"])}
Customers: {int(largest_segment["Customer_Count"])}
Customer Percentage: {largest_segment["Customer_Percentage"]:.2f}%

Highest Spending Segment:
Cluster {int(highest_spending["Cluster"])}
Average Spending Score: {highest_spending["Average_Spending_Score"]:.2f}

Highest Purchase Frequency Segment:
Cluster {int(highest_frequency["Cluster"])}
Average Purchase Frequency: {highest_frequency["Average_Purchase_Frequency"]:.2f}

Highest Average Order Value Segment:
Cluster {int(highest_order_value["Cluster"])}
Average Order Value: Rs. {highest_order_value["Average_Order_Value"]:,.2f}

Highest Income Segment:
Cluster {int(highest_income["Cluster"])}
Average Income: Rs. {highest_income["Average_Income"]:,.2f}

4. PRODUCT CATEGORY INSIGHTS
{"-" * 65}

Most Preferred Category:
{top_category["Product_Category_Preference"]}
Customer Count: {int(top_category["Customer_Count"])}

Highest Average Income Category:
{highest_category_income["Product_Category_Preference"]}
Average Income: Rs. {highest_category_income["Average_Income"]:,.2f}

Highest Purchase Frequency Category:
{highest_category_frequency["Product_Category_Preference"]}
Average Frequency: {highest_category_frequency["Average_Purchase_Frequency"]:.2f}

5. CUSTOMER PURCHASE BEHAVIOR
{"-" * 65}

Low Purchase Frequency Group:
Customers: {int(low_frequency["Customer_Count"])}
Average Spending Score: {low_frequency["Average_Spending_Score"]:.2f}
Average Recency: {low_frequency["Average_Recency_Days"]:.2f} days

High Purchase Frequency Group:
Customers: {int(high_frequency["Customer_Count"])}
Average Spending Score: {high_frequency["Average_Spending_Score"]:.2f}
Average Recency: {high_frequency["Average_Recency_Days"]:.2f} days

6. BUSINESS RECOMMENDATIONS
{"-" * 65}

1. Customer Retention:
   Introduce loyalty programs and rewards to encourage repeat purchases.

2. Personalized Marketing:
   Create targeted marketing campaigns based on customer segments.

3. Customer Re-engagement:
   Send suitable offers and product recommendations to customers
   with longer periods since their last purchase.

4. Category-Based Promotion:
   Focus on popular categories while exploring opportunities
   to increase interest in less preferred categories.

5. High-Value Customer Engagement:
   Provide personalized product recommendations and relevant
   services to customers with higher average order values.

6. Purchase Frequency Improvement:
   Use reminders, seasonal campaigns and loyalty benefits
   to encourage customers to purchase more regularly.

7. CONCLUSION
{"-" * 65}

The analysis identified meaningful differences in customer income,
spending scores, purchase frequency and product preferences.

K-Means clustering helped divide the customers into distinct
groups, making it easier to understand purchasing patterns.

These findings can support customer-focused marketing strategies,
retention planning and data-driven business decisions.

8. TOOLS AND TECHNOLOGIES
{"-" * 65}

Python
Pandas
NumPy
Scikit-learn
Matplotlib
K-Means Clustering
PCA
HTML
CSS
JavaScript

9. DATASET INFORMATION
{"-" * 65}

The dataset used in this project is simulated and created for
educational and analytical purposes. It does not represent
real customer records.

{"=" * 65}
END OF BUSINESS INSIGHTS REPORT
"""

# Save complete report
with open(
    "business_insights_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report)

# Display important findings
print("\nOVERALL INSIGHTS")
print("-" * 60)
print("Total Customers:", total_customers)
print("Average Annual Income:", round(avg_income, 2))
print("Average Spending Score:", round(avg_spending, 2))
print("Average Purchase Frequency:", round(avg_frequency, 2))

print("\nCUSTOMER SEGMENT FINDINGS")
print("-" * 60)
print(
    "Largest Segment: Cluster",
    int(largest_segment["Cluster"])
)
print(
    "Highest Spending Segment: Cluster",
    int(highest_spending["Cluster"])
)
print(
    "Highest Purchase Frequency: Cluster",
    int(highest_frequency["Cluster"])
)
print(
    "Highest Order Value: Cluster",
    int(highest_order_value["Cluster"])
)

print("\nPRODUCT CATEGORY FINDINGS")
print("-" * 60)
print("Most Preferred Category:",
      top_category["Product_Category_Preference"])
print("Customers:", int(top_category["Customer_Count"]))

print("\nGenerated File:")
print("business_insights_report.txt")

print("\nBusiness insights report created successfully!")
