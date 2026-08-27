import os
import numpy as np
import pandas as pd

OUTPUT_DIR = "data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "ecommerce_transactions.csv")

os.makedirs(OUTPUT_DIR, exist_ok=True)

np.random.seed(42)

N = 50000

PRODUCTS = {
    "Laptop": ("Electronics", 900),
    "Smartphone": ("Electronics", 600),
    "Headphones": ("Accessories", 80),
    "Monitor": ("Electronics", 250),
    "Keyboard": ("Accessories", 45),
    "Mouse": ("Accessories", 30),
    "Tablet": ("Electronics", 350),
    "Smartwatch": ("Wearables", 180),
    "Camera": ("Electronics", 500),
    "Printer": ("Office", 220),
}

product_names = list(PRODUCTS.keys())
selected_products = np.random.choice(product_names, size=N)

base_prices = np.array(
    [PRODUCTS[product][1] for product in selected_products]
)

quantity = np.random.randint(1, 6, size=N)

discount = np.round(
    np.random.uniform(0.00, 0.20, size=N),
    2
)

unit_price = np.round(
    base_prices * np.random.uniform(0.75, 1.25, size=N),
    2
)

order_dates = (
    pd.Timestamp("2024-01-01")
    + pd.to_timedelta(
        np.random.randint(0, 366, size=N),
        unit="D"
    )
)

df = pd.DataFrame({
    "order_id": np.arange(100001, 100001 + N),
    "order_date": order_dates,
    "customer_id": np.random.randint(1000, 6000, size=N),
    "product": selected_products,
    "category": [
        PRODUCTS[product][0]
        for product in selected_products
    ],
    "quantity": quantity,
    "unit_price": unit_price,
    "discount": discount,
})

df["revenue"] = (
    df["quantity"]
    * df["unit_price"]
    * (1 - df["discount"])
).round(2)

df["cost"] = (
    df["revenue"]
    * np.random.uniform(0.55, 0.85, size=N)
).round(2)

df["profit"] = (
    df["revenue"] - df["cost"]
).round(2)

df.to_csv(OUTPUT_FILE, index=False)

print("=" * 50)
print("E-COMMERCE DATASET CREATED")
print("=" * 50)
print(f"Records   : {len(df):,}")
print(f"Customers : {df['customer_id'].nunique():,}")
print(f"Products  : {df['product'].nunique():,}")
print(f"Revenue   : {df['revenue'].sum():,.2f}")
print(f"Profit    : {df['profit'].sum():,.2f}")
print(f"Saved to  : {OUTPUT_FILE}")
