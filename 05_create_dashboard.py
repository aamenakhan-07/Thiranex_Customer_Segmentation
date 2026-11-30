
import pandas as pd
import json

print("=" * 55)
print("CREATING CUSTOMER SEGMENTATION DASHBOARD")
print("=" * 55)

# Load project datasets
df = pd.read_csv("customer_segments.csv")
summary = pd.read_csv("segment_summary.csv")
category = pd.read_csv("category_preference_analysis.csv")
frequency = pd.read_csv("purchase_frequency_analysis.csv")

# Prepare data for dashboard
customers = df.to_dict(orient="records")
segments = summary.to_dict(orient="records")
categories = category.to_dict(orient="records")
frequencies = frequency.to_dict(orient="records")

dashboard_data = {
    "customers": customers,
    "segments": segments,
    "categories": categories,
    "frequencies": frequencies
}

data_json = json.dumps(dashboard_data, ensure_ascii=False)

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Customer Segmentation Dashboard</title>

<style>
* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: Arial, sans-serif;
    background: #f3f5fa;
    color: #20283d;
}

header {
    background: #182544;
    color: white;
    padding: 25px 5%;
}

header h1 {
    font-size: 27px;
    margin-bottom: 8px;
}

header p {
    color: #c7d2e8;
}

.container {
    padding: 25px 5%;
}

.filters {
    display: flex;
    gap: 15px;
    flex-wrap: wrap;
    margin-bottom: 22px;
}

select {
    padding: 11px;
    border: 1px solid #ccd3e0;
    border-radius: 7px;
    background: white;
    min-width: 190px;
}

.kpis {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 16px;
    margin-bottom: 25px;
}

.kpi {
    background: white;
    padding: 21px;
    border-radius: 12px;
    box-shadow: 0 3px 12px #0000000c;
}

.kpi p {
    color: #68738a;
    font-size: 14px;
    margin-bottom: 12px;
}

.kpi h2 {
    font-size: 25px;
    color: #263d70;
}

.section-title {
    margin: 25px 0 15px;
    font-size: 21px;
}

.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 18px;
}

.panel {
    background: white;
    border-radius: 12px;
    padding: 20px;
    box-shadow: 0 3px 12px #0000000c;
    min-width: 0;
}

.panel h3 {
    margin-bottom: 18px;
    font-size: 17px;
}

canvas {
    width: 100%;
    height: 250px;
    display: block;
}

table {
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
}

th, td {
    padding: 12px 9px;
    text-align: left;
    border-bottom: 1px solid #edf0f5;
}

th {
    background: #f0f3fa;
}

.table-wrap {
    overflow-x: auto;
}

footer {
    text-align: center;
    padding: 25px;
    color: #758098;
    font-size: 13px;
}

.note {
    color: #68738a;
    margin-top: 12px;
    font-size: 12px;
}

@media(max-width:600px) {
    header h1 { font-size: 22px; }
    .container { padding: 18px 4%; }
    .kpi h2 { font-size: 21px; }
}
</style>
</head>

<body>

<header>
    <h1>Customer Segmentation Dashboard</h1>
    <p>Data Analytics Project | Customer Behavior & Clustering Analysis</p>
</header>

<div class="container">

    <div class="filters">
        <select id="clusterFilter">
            <option value="all">All Customer Segments</option>
            <option value="0">Cluster 0</option>
            <option value="1">Cluster 1</option>
            <option value="2">Cluster 2</option>
        </select>

        <select id="categoryFilter">
            <option value="all">All Product Categories</option>
            <option value="Electronics">Electronics</option>
            <option value="Fashion">Fashion</option>
            <option value="Groceries">Groceries</option>
            <option value="Home & Lifestyle">Home & Lifestyle</option>
            <option value="Beauty">Beauty</option>
        </select>
    </div>

    <div class="kpis">
        <div class="kpi">
            <p>Total Customers</p>
            <h2 id="totalCustomers">500</h2>
        </div>

        <div class="kpi">
            <p>Average Income</p>
            <h2 id="avgIncome">₹0</h2>
        </div>

        <div class="kpi">
            <p>Average Spending Score</p>
            <h2 id="avgSpending">0</h2>
        </div>

        <div class="kpi">
            <p>Average Order Value</p>
            <h2 id="avgOrder">₹0</h2>
        </div>
    </div>

    <h2 class="section-title">Customer Analytics</h2>

    <div class="grid">
        <div class="panel">
            <h3>Customer Segment Distribution</h3>
            <canvas id="segmentChart"></canvas>
        </div>

        <div class="panel">
            <h3>Product Category Preferences</h3>
            <canvas id="categoryChart"></canvas>
        </div>

        <div class="panel">
            <h3>Average Spending by Segment</h3>
            <canvas id="spendingChart"></canvas>
        </div>

        <div class="panel">
            <h3>Purchase Frequency by Segment</h3>
            <canvas id="frequencyChart"></canvas>
        </div>

        <div class="panel">
            <h3>Annual Income by Segment</h3>
            <canvas id="incomeChart"></canvas>
        </div>

        <div class="panel">
            <h3>Average Order Value by Segment</h3>
            <canvas id="orderChart"></canvas>
        </div>
    </div>

    <h2 class="section-title">Customer Segment Details</h2>

    <div class="panel table-wrap">
        <table>
            <thead>
                <tr>
                    <th>Cluster</th>
                    <th>Customers</th>
                    <th>Avg Income</th>
                    <th>Spending Score</th>
                    <th>Purchase Frequency</th>
                    <th>Avg Order Value</th>
                </tr>
            </thead>
            <tbody id="segmentTable"></tbody>
        </table>
    </div>

    <p class="note">
        Note: This dashboard uses a simulated customer dataset for educational
        and analytical purposes. Values update according to the selected filters.
    </p>
</div>

<footer>
    Customer Segmentation & Behavior Analysis | Python | Pandas | Scikit-learn
</footer>

<script>
const DATA = __DATA__;

const money = value =>
    "₹" + Number(value).toLocaleString("en-IN", {
        maximumFractionDigits: 0
    });

function filteredCustomers() {
    const cluster = document.getElementById("clusterFilter").value;
    const category = document.getElementById("categoryFilter").value;

    return DATA.customers.filter(c =>
        (cluster === "all" || String(c.Cluster) === cluster) &&
        (category === "all" || c.Product_Category_Preference === category)
    );
}

function average(rows, key) {
    if (!rows.length) return 0;
    return rows.reduce((sum, row) => sum + Number(row[key]), 0) / rows.length;
}

function drawBar(canvasId, labels, values, format = "number") {
    const canvas = document.getElementById(canvasId);
    const ctx = canvas.getContext("2d");
    const rect = canvas.getBoundingClientRect();
    const width = Math.max(260, rect.width);
    const height = 250;
    const ratio = window.devicePixelRatio || 1;

    canvas.width = width * ratio;
    canvas.height = height * ratio;
    ctx.scale(ratio, ratio);

    ctx.clearRect(0, 0, width, height);

    const left = 42;
    const right = 12;
    const top = 15;
    const bottom = 55;
    const chartHeight = height - top - bottom;
    const chartWidth = width - left - right;
    const maxValue = Math.max(1, ...values) * 1.15;

    ctx.strokeStyle = "#e5e9f1";
    ctx.lineWidth = 1;
    ctx.fillStyle = "#68738a";
    ctx.font = "11px Arial";

    for (let i = 0; i <= 4; i++) {
        const y = top + chartHeight - (chartHeight * i / 4);
        ctx.beginPath();
        ctx.moveTo(left, y);
        ctx.lineTo(width - right, y);
        ctx.stroke();

        const value = maxValue * i / 4;
        const label = format === "money"
            ? "₹" + Math.round(value / 1000) + "k"
            : Math.round(value).toString();

        ctx.textAlign = "right";
        ctx.fillText(label, left - 7, y + 4);
    }

    const slot = chartWidth / Math.max(labels.length, 1);
    const barWidth = Math.min(42, slot * 0.58);

    labels.forEach((label, i) => {
        const barHeight = (values[i] / maxValue) * chartHeight;
        const x = left + slot * i + (slot - barWidth) / 2;
        const y = top + chartHeight - barHeight;

        ctx.fillStyle = "#526fc5";
        ctx.fillRect(x, y, barWidth, barHeight);

        ctx.fillStyle = "#263d70";
        ctx.textAlign = "center";
        ctx.font = "11px Arial";
        ctx.fillText(
            format === "money"
                ? "₹" + Math.round(values[i] / 1000) + "k"
                : Number(values[i]).toFixed(1),
            x + barWidth / 2,
            Math.max(top + 10, y - 5)
        );

        ctx.fillStyle = "#59647a";
        ctx.font = "11px Arial";
        ctx.fillText(String(label), x + barWidth / 2, height - 30);
    });
}

function updateDashboard() {
    const rows = filteredCustomers();

    document.getElementById("totalCustomers").textContent =
        rows.length.toLocaleString("en-IN");

    document.getElementById("avgIncome").textContent =
        money(average(rows, "Annual_Income"));

    document.getElementById("avgSpending").textContent =
        average(rows, "Spending_Score").toFixed(1);

    document.getElementById("avgOrder").textContent =
        money(average(rows, "Average_Order_Value"));

    const clusters = [0, 1, 2];
    const segmentRows = clusters.map(cluster =>
        rows.filter(c => Number(c.Cluster) === cluster)
    );

    const labels = clusters.map(c => "Cluster " + c);

    drawBar(
        "segmentChart",
        labels,
        segmentRows.map(group => group.length)
    );

    const categoryNames = [
        "Electronics",
        "Fashion",
        "Groceries",
        "Home & Lifestyle",
        "Beauty"
    ];

    drawBar(
        "categoryChart",
        ["Electronics", "Fashion", "Groceries", "Home", "Beauty"],
        categoryNames.map(name =>
            rows.filter(c => c.Product_Category_Preference === name).length
        )
    );

    drawBar(
        "spendingChart",
        labels,
        segmentRows.map(group => average(group, "Spending_Score"))
    );

    drawBar(
        "frequencyChart",
        labels,
        segmentRows.map(group => average(group, "Purchase_Frequency"))
    );

    drawBar(
        "incomeChart",
        labels,
        segmentRows.map(group => average(group, "Annual_Income")),
        "money"
    );

    drawBar(
        "orderChart",
        labels,
        segmentRows.map(group => average(group, "Average_Order_Value")),
        "money"
    );

    document.getElementById("segmentTable").innerHTML =
        clusters.map((cluster, index) => {
            const group = segmentRows[index];

            return `
            <tr>
                <td>Cluster ${cluster}</td>
                <td>${group.length}</td>
                <td>${money(average(group, "Annual_Income"))}</td>
                <td>${average(group, "Spending_Score").toFixed(2)}</td>
                <td>${average(group, "Purchase_Frequency").toFixed(2)}</td>
                <td>${money(average(group, "Average_Order_Value"))}</td>
            </tr>`;
        }).join("");
}

document.getElementById("clusterFilter")
    .addEventListener("change", updateDashboard);

document.getElementById("categoryFilter")
    .addEventListener("change", updateDashboard);

window.addEventListener("resize", updateDashboard);

updateDashboard();
</script>

</body>
</html>'''

html = html.replace("__DATA__", data_json)

with open("customer_segmentation_dashboard.html", "w", encoding="utf-8") as file:
    file.write(html)

print("\nDashboard created successfully!")
print("File: customer_segmentation_dashboard.html")
print("Total customers included:", len(df))
print("Total segments:", df["Cluster"].nunique())
print("Total product categories:", df["Product_Category_Preference"].nunique())
print("\nOpen customer_segmentation_dashboard.html in your browser.")
print("\nDashboard generation completed!")
