import pandas as pd
from pathlib import Path

# Load raw data
file_path = Path(__file__).parent.parent / "data" / "raw" / "adidas_us_sales.xlsx"
df = pd.read_excel(file_path, skiprows=4, engine="openpyxl", usecols="B:N")
print(df.head())

# clean up column names (lowercase, no spaces)
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)

# show data types and check for missing values
print(df.info())
print(df.isnull().sum())

# count exact duplicate rows
duplicates = df.duplicated().sum()
print(f"Duplicate rows: {duplicates}")

# flag rows with impossible price/units
invalid = (df["price_per_unit"] <= 0) | (df["units_sold"] <= 0)
print(f"Invalid rows: {invalid.sum()}")

# drop invalid rows
df = df[~invalid]
print(f"Remaining rows: {len(df)}")

# save the cleaned data
output_path = Path(__file__).parent.parent / "data" / "cleaned" / "adidas_us_sales.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)