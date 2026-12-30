from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
rows = 600

regions = ["North", "South", "East", "West", "Central"]
products = [
    ("Cloud Suite", 1200, 420),
    ("Analytics Pro", 800, 260),
    ("CRM Starter", 350, 140),
    ("Data Connector", 500, 290),
]

dates = pd.date_range("2025-01-01", "2025-12-31", periods=rows)
chosen_idx = rng.integers(0, len(products), size=rows)

df = pd.DataFrame({
    "order_id": [f"ORD-{1000 + i}" for i in range(rows)],
    "order_date": dates.strftime("%Y-%m-%d"),
    "region": rng.choice(regions, size=rows, p=[0.28, 0.16, 0.20, 0.22, 0.14]),
    "product": [products[i][0] for i in chosen_idx],
    "units_sold": rng.integers(1, 15, size=rows),
    "unit_price": [products[i][1] for i in chosen_idx],
    "unit_cost": [products[i][2] for i in chosen_idx],
})

# Make Q1 and late-summer slightly weaker to clearly surface weakest months
month_factor = df["order_date"].str.slice(5, 7).map({
    "01": 0.65, "02": 0.70, "03": 0.85, "04": 1.00, "05": 1.05, "06": 1.10,
    "07": 0.95, "08": 0.72, "09": 1.00, "10": 1.15, "11": 1.25, "12": 1.35
}).astype(float)

df["units_sold"] = np.maximum(1, np.round(df["units_sold"] * month_factor).astype(int))
df["revenue"] = df["units_sold"] * df["unit_price"]
df["cost"] = df["units_sold"] * df["unit_cost"]
df["profit"] = df["revenue"] - df["cost"]

# Inject dirty rows for Project 2 cleaning demo
df.loc[3, "region"] = " north "
df.loc[12, "revenue"] = np.nan
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

out_path = Path(__file__).resolve().parent / "sales_data.csv"
df.to_csv(out_path, index=False)
print(f"Saved {len(df)} rows to {out_path}")
