
import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

# Different customer behavior patterns used to create
# a realistic simulated dataset
profiles = [
    {"income": 85000, "score": 82, "freq": 24, "aov": 8000, "recency": 8},
    {"income": 35000, "score": 30, "freq": 6, "aov": 1500, "recency": 75},
    {"income": 65000, "score": 48, "freq": 14, "aov": 3500, "recency": 30},
    {"income": 110000, "score": 25, "freq": 4, "aov": 12000, "recency": 90},
    {"income": 45000, "score": 90, "freq": 28, "aov": 2500, "recency": 5}
]

categories = [
    "Electronics",
    "Fashion",
    "Groceries",
    "Home & Lifestyle",
    "Beauty"
]

category_weights = [
    [0.40, 0.15, 0.10, 0.25, 0.10],
    [0.10, 0.25, 0.35, 0.15, 0.15],
    [0.20, 0.20, 0.20, 0.25, 0.15],
    [0.45, 0.10, 0.10, 0.25, 0.10],
    [0.10, 0.35, 0.20, 0.10, 0.25]
]

rows = []

for i in range(n):

    profile_id = np.random.choice(5)

    p = profiles[profile_id]

    age = np.random.randint(18, 71)

    gender = np.random.choice(["Male", "Female"])

    annual_income = int(np.clip(
        np.random.normal(p["income"], p["income"] * 0.18),
        15000, 200000
    ))

    spending_score = int(np.clip(
        np.random.normal(p["score"], 12),
        1, 100
    ))

    purchase_frequency = int(np.clip(
        np.random.normal(p["freq"], 4),
        1, 40
    ))

    average_order_value = int(np.clip(
        np.random.normal(p["aov"], p["aov"] * 0.25),
        300, 25000
    ))

    recency_days = int(np.clip(
        np.random.normal(p["recency"], 15),
        0, 180
    ))

    category = np.random.choice(
        categories,
        p=category_weights[profile_id]
    )

    rows.append({
        "Customer_ID": f"CUST_{i+1:04d}",
        "Age": age,
        "Gender": gender,
        "Annual_Income": annual_income,
        "Spending_Score": spending_score,
        "Purchase_Frequency": purchase_frequency,
        "Average_Order_Value": average_order_value,
        "Recency_Days": recency_days,
        "Product_Category_Preference": category
    })

df = pd.DataFrame(rows)

df.to_csv("customer_data.csv", index=False)

print("Customer dataset created.")
print("Total customers:", len(df))
print("Total columns:", len(df.columns))
print("File saved: customer_data.csv")
