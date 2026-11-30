
from pathlib import Path

print("=" * 55)
print("CREATING PROJECT README")
print("=" * 55)

readme = r"""
# Customer Segmentation Project

## Project Overview

This project focuses on customer segmentation using Python
and Machine Learning. It analyzes customer demographic and
purchasing behavior to identify meaningful customer groups.

The project uses the K-Means clustering algorithm to segment
customers based on their income, spending score, purchase
frequency, average order value, age and recency.

An interactive HTML dashboard is also developed to explore
customer segments and purchasing patterns.

## Project Objectives

- Analyze customer demographic information.
- Understand customer purchasing behavior.
- Identify customer groups using K-Means clustering.
- Compare spending patterns across customer segments.
- Analyze product category preferences.
- Create visualizations for customer behavior.
- Develop an interactive customer analytics dashboard.
- Generate data-driven business insights.

## Dataset Description

The project uses a simulated dataset containing 500 customer
records and 9 columns.

| Column | Description |
|---|---|
| Customer_ID | Unique customer identifier |
| Age | Customer age |
| Gender | Customer gender |
| Annual_Income | Annual customer income |
| Spending_Score | Customer spending score |
| Purchase_Frequency | Purchase frequency |
| Average_Order_Value | Average order value |
| Recency_Days | Days since last purchase |
| Product_Category_Preference | Preferred product category |

Product categories include Electronics, Fashion, Groceries,
Home & Lifestyle and Beauty.

**Dataset Note:** The dataset is simulated and created for
educational and analytical purposes. It does not contain
real customer records.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- HTML
- CSS
- JavaScript

## Machine Learning Methodology

### 1. Data Generation
Created a simulated dataset of 500 customers.

### 2. Data Preparation
Selected relevant numerical customer attributes for clustering.

### 3. Feature Scaling
Used StandardScaler to standardize numerical features.

### 4. Cluster Evaluation
Evaluated K-Means clustering for cluster counts from 2 to 6
using the Silhouette Score.

### 5. Customer Segmentation
Selected 3 clusters based on the highest Silhouette Score.

### 6. Visualization
Used Matplotlib and PCA to visualize customer segments
and purchasing patterns.

## Model Evaluation

The best Silhouette Score was obtained with 3 clusters.

| Number of Clusters | Silhouette Score |
|---|---:|
| 2 | 0.324891 |
| 3 | 0.390611 |
| 4 | 0.328406 |
| 5 | 0.338902 |
| 6 | 0.327696 |

**Selected Clusters:** 3

**Best Silhouette Score:** 0.390611

## Customer Segmentation Results

A total of 500 customers were divided into three clusters.

| Cluster | Customers | Percentage |
|---|---:|---:|
| Cluster 0 | 186 | 37.2% |
| Cluster 1 | 219 | 43.8% |
| Cluster 2 | 95 | 19.0% |

### Cluster 0
- Average income: Rs. 47,977.09
- Average spending score: 38.17
- Average purchase frequency: 9.06
- Average order value: Rs. 2,459.33

### Cluster 1
- Average income: Rs. 65,708.45
- Average spending score: 82.71
- Average purchase frequency: 24.81
- Average order value: Rs. 5,237.34

### Cluster 2
- Average income: Rs. 112,172.23
- Average spending score: 24.97
- Average purchase frequency: 4.55
- Average order value: Rs. 12,213.43

## Customer Behavior Analysis

The analysis identified differences in customer spending,
purchase frequency, income and product preferences.

Key findings:

- Electronics was the most preferred category with 129 customers.
- Cluster 1 had the highest average spending score.
- Cluster 1 had the highest purchase frequency.
- Cluster 2 had the highest average order value.
- High-frequency customers formed the largest frequency group.

## Data Visualizations

The project includes seven visualizations:

1. Customer Segment Distribution
2. Annual Income vs Spending Score
3. Product Category Preferences
4. Purchase Frequency by Segment
5. Average Order Value by Segment
6. Spending Level Distribution
7. Customer Clusters using PCA

## Interactive Dashboard

The project includes a standalone HTML dashboard.

Dashboard features:

- Total customer count
- Average income
- Average spending score
- Average order value
- Customer segment distribution
- Product category analysis
- Purchase frequency comparison
- Income and order value comparisons
- Interactive customer segment filter
- Interactive product category filter

Open `customer_segmentation_dashboard.html` in a web browser
to explore the dashboard.

No external chart library or internet connection is required.

## Business Insights and Recommendations

### Customer Retention
Introduce loyalty programs and rewards to encourage repeat purchases.

### Personalized Marketing
Create targeted campaigns based on customer segments.

### Customer Re-engagement
Develop suitable campaigns for customers with longer periods
since their last purchase.

### Category-Based Promotion
Focus on popular categories while exploring opportunities
in less preferred categories.

### High-Value Customer Engagement
Provide relevant recommendations and services to customers
with higher average order values.

## Project Files

```text
TASK 2/
|
|-- 01_create_customer_dataset.py
|-- 02_customer_segmentation.py
|-- 03_customer_behavior_analysis.py
|-- 04_create_visualizations.py
|-- 05_create_dashboard.py
|-- 06_create_business_insights.py
|-- 07_create_readme.py
|
|-- customer_data.csv
|-- customer_segments.csv
|-- segment_summary.csv
|-- cluster_evaluation.csv
|
|-- overall_customer_summary.csv
|-- category_preference_analysis.csv
|-- segment_behavior_analysis.csv
|-- spending_level_analysis.csv
|-- purchase_frequency_analysis.csv
|-- customer_behavior_insights.txt
|
|-- 01_customer_segment_distribution.png
|-- 02_income_vs_spending.png
|-- 03_category_preferences.png
|-- 04_purchase_frequency_by_segment.png
|-- 05_average_order_value_by_segment.png
|-- 06_spending_level_distribution.png
|-- 07_customer_clusters_pca.png
|
|-- visualization_report.txt
|-- customer_segmentation_dashboard.html
|-- business_insights_report.txt
|-- README.md
```

## How to Run the Project

1. Install the required Python libraries:

```bash
pip install pandas numpy scikit-learn matplotlib
```

2. Run the Python scripts in numerical order.
3. The scripts generate the dataset, clustering results,
   analysis files, visualizations and dashboard.
4. Open `customer_segmentation_dashboard.html` in a browser.

## Conclusion

This project demonstrates how Python and machine learning
can be used to understand customer behavior and identify
customer segments.

K-Means clustering, data analysis and visualization help
transform customer data into useful business insights.

The project provides practical experience in data analytics,
machine learning and dashboard development.

---

**Project Category:** Data Analytics and Machine Learning

**Algorithm:** K-Means Clustering

**Dataset Size:** 500 Simulated Customers

**Number of Segments:** 3
"""

Path("README.md").write_text(readme.strip() + "\n", encoding="utf-8")

print("\nREADME.md created successfully!")
print("Project: Customer Segmentation")
print("Dataset: 500 simulated customers")
print("Algorithm: K-Means Clustering")
print("Selected clusters: 3")
print("\nGenerated File: README.md")
print("\nREADME generation completed!")
