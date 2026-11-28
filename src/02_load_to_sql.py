import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine


file_path = Path(__file__).parent.parent / "data" / "cleaned" / "adidas_us_sales.csv"
df = pd.read_csv(file_path)
print(df.head())

df["total_sales"] = df["price_per_unit"] * df["units_sold"]
df["operating_profit"] = df["total_sales"] * df["operating_margin"]

engine = create_engine("postgresql://postgres:salahdkaki@localhost:5432/adidas_sales")

df.to_sql("sales", engine, if_exists="replace", index=False)

print("Data loaded into Postgres database.")