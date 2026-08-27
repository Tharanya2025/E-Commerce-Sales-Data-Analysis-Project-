import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_FILE = "data/ecommerce_transactions.csv"
OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(
        "Dataset not found. Run 'python generate_data.py' first."
    )

df = pd.read_csv(
    DATA_FILE,
    parse_dates=["order_date"]
)

# -----------------------------
# Data Quality Checks
# -----------------------------
duplicate_rows = int(df.duplicated().sum())
missing_values = int(df.isna().sum().sum())

# -----------------------------
# KPI Calculations
# -----------------------------
total_revenue = df["revenue"].sum()
total_profit = df["profit"].sum()
total_orders = df["order_id"].nunique()
total_customers = df["customer_id"].nunique()
average_order_value = df["revenue"].mean()
profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue
    else 0
)

# -----------------------------
# Product Analysis
# -----------------------------
product_summary = (
    df.groupby("product")
    .agg(
        revenue=("revenue", "sum"),
        profit=("profit", "sum"),
        units_sold=("quantity", "sum"),
        orders=("order_id", "nunique")
    )
    .sort_values("revenue", ascending=False)
)

# -----------------------------
# Category Analysis
# -----------------------------
category_summary = (
    df.groupby("category")
    .agg(
        revenue=("revenue", "sum"),
        profit=("profit", "sum"),
        units_sold=("quantity", "sum")
    )
    .sort_values("revenue", ascending=False)
)

# -----------------------------
# Customer Analysis
# -----------------------------
customer_summary = (
    df.groupby("customer_id")
    .agg(
        revenue=("revenue", "sum"),
        orders=("order_id", "nunique"),
        units=("quantity", "sum")
    )
    .sort_values("revenue", ascending=False)
)

# -----------------------------
# Top 20% Revenue Band
# -----------------------------
revenue_cutoff = product_summary["revenue"].quantile(0.80)

top_revenue_products = product_summary[
    product_summary["revenue"] >= revenue_cutoff
]

# -----------------------------
# Monthly Analysis
# -----------------------------
monthly_revenue = (
    df.groupby(df["order_date"].dt.to_period("M"))["revenue"]
    .sum()
)

# -----------------------------
# Save Summary
# -----------------------------
summary_file = os.path.join(OUTPUT_DIR, "summary.txt")

with open(summary_file, "w", encoding="utf-8") as file:
    file.write("E-COMMERCE SALES DATA ANALYSIS\n")
    file.write("=" * 55 + "\n\n")

    file.write("KEY PERFORMANCE INDICATORS\n")
    file.write("-" * 30 + "\n")
    file.write(f"Total Records       : {len(df):,}\n")
    file.write(f"Total Orders        : {total_orders:,}\n")
    file.write(f"Unique Customers    : {total_customers:,}\n")
    file.write(f"Total Revenue       : {total_revenue:,.2f}\n")
    file.write(f"Total Profit        : {total_profit:,.2f}\n")
    file.write(f"Average Order Value : {average_order_value:,.2f}\n")
    file.write(f"Profit Margin       : {profit_margin:.2f}%\n")
    file.write(f"Duplicate Rows      : {duplicate_rows:,}\n")
    file.write(f"Missing Values      : {missing_values:,}\n\n")

    file.write("TOP 10 PRODUCTS BY REVENUE\n")
    file.write("-" * 30 + "\n")
    file.write(
        product_summary.head(10).to_string()
    )
    file.write("\n\n")

    file.write("REVENUE BY CATEGORY\n")
    file.write("-" * 30 + "\n")
    file.write(
        category_summary.to_string()
    )
    file.write("\n\n")

    file.write("TOP 10 CUSTOMERS BY REVENUE\n")
    file.write("-" * 30 + "\n")
    file.write(
        customer_summary.head(10).to_string()
    )
    file.write("\n\n")

    file.write("PRODUCTS IN TOP 20% REVENUE BAND\n")
    file.write("-" * 30 + "\n")
    file.write(
        top_revenue_products.to_string()
    )
    file.write("\n")

# -----------------------------
# Chart 1: Revenue by Category
# -----------------------------
plt.figure(figsize=(9, 5))

sns.barplot(
    data=category_summary.reset_index(),
    x="revenue",
    y="category"
)

plt.title("Revenue by Category")
plt.xlabel("Revenue")
plt.ylabel("Category")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "revenue_by_category.png"),
    dpi=160
)

plt.close()

# -----------------------------
# Chart 2: Monthly Revenue
# -----------------------------
plt.figure(figsize=(10, 5))

monthly_revenue.index = monthly_revenue.index.astype(str)

monthly_revenue.plot(
    marker="o"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "monthly_revenue.png"),
    dpi=160
)

plt.close()

# -----------------------------
# Chart 3: Product Revenue
# -----------------------------
plt.figure(figsize=(10, 6))

sns.barplot(
    data=product_summary.reset_index(),
    x="revenue",
    y="product"
)

plt.title("Revenue by Product")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "product_revenue.png"),
    dpi=160
)

plt.close()

# -----------------------------
# Export analysis tables
# -----------------------------
product_summary.to_csv(
    os.path.join(OUTPUT_DIR, "product_summary.csv")
)

category_summary.to_csv(
    os.path.join(OUTPUT_DIR, "category_summary.csv")
)

customer_summary.head(100).to_csv(
    os.path.join(OUTPUT_DIR, "top_customers.csv")
)

print("=" * 55)
print("E-COMMERCE ANALYSIS COMPLETED")
print("=" * 55)
print(f"Revenue          : {total_revenue:,.2f}")
print(f"Profit           : {total_profit:,.2f}")
print(f"Profit Margin    : {profit_margin:.2f}%")
print(f"Orders           : {total_orders:,}")
print(f"Customers        : {total_customers:,}")
print(f"Duplicate Rows   : {duplicate_rows:,}")
print(f"Missing Values   : {missing_values:,}")
print(f"Results saved to : {OUTPUT_DIR}/")
