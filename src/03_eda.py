import pandas as pd
from pathlib import Path

# Load cleaned data
file_path = Path(__file__).parent.parent / "data" / "cleaned" / "adidas_us_sales.csv"
df = pd.read_csv(file_path)

# instead of trusting the raw columns
df["total_sales"] = df["price_per_unit"] * df["units_sold"]
df["operating_profit"] = df["total_sales"] * df["operating_margin"]

# Overall totals
total_revenue = df["total_sales"].sum()
total_profit = df["operating_profit"].sum()
print(f"Total revenue: {total_revenue:,.2f}")
print(f"Total profit: {total_profit:,.2f}")

# Revenue by product
print("\nRevenue by product:")
print(df.groupby("product")["total_sales"].sum().sort_values(ascending=False))

# Revenue by region
print("\nRevenue by region:")
print(df.groupby("region")["total_sales"].sum().sort_values(ascending=False))

# Revenue by retailer
print("\nRevenue by retailer:")
print(df.groupby("retailer")["total_sales"].sum().sort_values(ascending=False))

# Average margin by region
print("\nAverage margin by region:")
print(df.groupby("region")["operating_margin"].mean().sort_values(ascending=False))

# Monthly revenue trend
df["invoice_date"] = pd.to_datetime(df["invoice_date"])
monthly_revenue = df.groupby(df["invoice_date"].dt.to_period("M"))["total_sales"].sum()
print("\nMonthly revenue trend:")
print(monthly_revenue)