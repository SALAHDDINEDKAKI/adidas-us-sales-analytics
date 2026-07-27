"""
Cleans the raw Adidas US Sales dataset and builds the star-schema tables
(dim_date, dim_retailer, dim_product, dim_location, fact_sales) ready
for loading into PostgreSQL.
"""

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "data" / "raw" / "adidas_us_sales.xlsx"
CLEANED_DIR = BASE_DIR / "data" / "cleaned"

COLUMN_MAP = {
    "Retailer": "retailer",
    "Retailer ID": "retailer_id",
    "Invoice Date": "invoice_date",
    "Region": "region",
    "State": "state",
    "City": "city",
    "Product": "product",
    "Price per Unit": "price_per_unit",
    "Units Sold": "units_sold",
    "Total Sales": "total_sales",
    "Operating Profit": "operating_profit",
    "Operating Margin": "operating_margin",
    "Sales Method": "sales_method",
}

log_lines: list[str] = []


def log(msg) -> None:
    print(msg)
    log_lines.append(str(msg))


def load_data(file_path: Path) -> pd.DataFrame:
    df = pd.read_excel(file_path, skiprows=4, engine="openpyxl")
    df = df.loc[:, ~df.columns.astype(str).str.startswith("Unnamed")]
    log(f"Loaded {len(df)} rows, {len(df.columns)} columns.")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns=COLUMN_MAP)
    log(f"Columns found in this file: {list(df.columns)}")

    for col in COLUMN_MAP.values():
        if col not in df.columns:
            log(f"WARNING: '{col}' not found in this file - filling with empty values.")
            df[col] = None

    log(f"Sample raw invoice_date values: {df['invoice_date'].head(5).tolist()}")

    df = df.dropna(how="all")
    before = len(df)
    df = df.drop_duplicates()
    log(f"Removed {before - len(df)} exact duplicate rows.")

    raw_dates = df["invoice_date"].copy()
    df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
    failed_dates = df["invoice_date"].isna() & raw_dates.notna()
    if failed_dates.any():
        log(f"WARNING: {failed_dates.sum()} invoice_date values failed to parse. Examples:")
        log(raw_dates[failed_dates].unique()[:10])
    df = df[df["invoice_date"].notna()]

    # Total Sales: known data-quality issue in this dataset - some rows
    # have an extra trailing zero on Total Sales. Recalculate from
    # Price per Unit x Units Sold and flag any disagreement rather than
    # trusting either the source value or the recalculation blindly.
    df["total_sales_calculated"] = (df["price_per_unit"] * df["units_sold"]).round(2)
    df["total_sales_mismatch"] = (
        (df["total_sales"] - df["total_sales_calculated"]).abs() > 0.01
    )
    mismatch_count = df["total_sales_mismatch"].sum()
    if mismatch_count:
        # The bug isn't isolated to Total Sales - Operating Profit was
        # calculated from that same inflated figure, so it's overstated
        # by the same ratio in these rows (confirmed: consistently ~10x
        # in this dataset). Scale Profit back down consistently instead
        # of fixing Total Sales alone and leaving Profit still wrong -
        # that mistake alone can turn a normal ~35% margin into an
        # impossible 350%.
        mism = df["total_sales_mismatch"]
        scale_ratio = df.loc[mism, "total_sales"] / df.loc[mism, "total_sales_calculated"]
        df.loc[mism, "operating_profit"] = (df.loc[mism, "operating_profit"] / scale_ratio).round(2)
        log(f"WARNING: {mismatch_count} rows had a Total Sales value that "
            f"disagreed with Price x Units (median overstatement: "
            f"{scale_ratio.median():.1f}x). Both Total Sales and Operating "
            f"Profit in those rows were corrected, since Profit was derived "
            f"from the same inflated source figure.")
    df["total_sales"] = df["total_sales_calculated"]
    df = df.drop(columns=["total_sales_calculated"])

    before = len(df)
    invalid = (df["price_per_unit"] <= 0) | (df["units_sold"] <= 0)
    if invalid.any():
        log(f"Dropped {invalid.sum()} rows with non-positive price or units "
            f"(data-entry errors, not legitimate transactions).")
        df = df[~invalid]

    df["operating_margin"] = (df["operating_profit"] / df["total_sales"]).round(4)

    text_cols = ["retailer", "region", "state", "city", "product", "sales_method"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()

    nulls = df.isnull().sum()
    log("Missing values per column:")
    log(nulls[nulls > 0].to_string() if nulls.any() else "None")

    log(f"\nClean transaction row count: {len(df)} (was {before} before this step)")
    return df


def build_star_schema(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Splits the cleaned flat table into dim_date, dim_retailer,
    dim_product, dim_location, and fact_sales."""

    dim_retailer = (
        df[["retailer"]]
        .drop_duplicates()
        .rename(columns={"retailer": "retailer_name"})
        .reset_index(drop=True)
    )
    log(f"dim_retailer: {len(dim_retailer)} retailers")

    products = df["product"].drop_duplicates().sort_values().reset_index(drop=True)
    dim_product = pd.DataFrame({
        "product_key": [f"P-{i+1:03d}" for i in range(len(products))],
        "product_name": products.values,
    })
    product_key_map = dict(zip(dim_product["product_name"], dim_product["product_key"]))
    log(f"dim_product: {len(dim_product)} products")

    dim_location = (
        df[["region", "state", "city"]]
        .drop_duplicates()
        .sort_values(["region", "state", "city"])
        .reset_index(drop=True)
    )
    dim_location.insert(0, "location_key", [f"L-{i+1:03d}" for i in range(len(dim_location))])
    location_key_map = {
        (r, s, c): k for r, s, c, k in
        zip(dim_location["region"], dim_location["state"], dim_location["city"], dim_location["location_key"])
    }
    log(f"dim_location: {len(dim_location)} region/state/city combinations")

    date_min = df["invoice_date"].min().replace(day=1)
    date_max = df["invoice_date"].max()
    dim_date = pd.DataFrame({"full_date": pd.date_range(date_min, date_max, freq="D")})
    dim_date["date_key"] = dim_date["full_date"].dt.strftime("%Y%m%d").astype(int)
    dim_date["day"] = dim_date["full_date"].dt.day
    dim_date["month"] = dim_date["full_date"].dt.month
    dim_date["month_name"] = dim_date["full_date"].dt.strftime("%B")
    dim_date["quarter"] = dim_date["full_date"].dt.quarter
    dim_date["year"] = dim_date["full_date"].dt.year
    dim_date["day_of_week"] = dim_date["full_date"].dt.strftime("%A")
    dim_date["is_weekend"] = dim_date["full_date"].dt.dayofweek >= 5
    dim_date["year_month"] = dim_date["full_date"].dt.strftime("%Y-%m")
    log(f"dim_date: {len(dim_date)} days ({date_min.date()} to {date_max.date()})")

    fact_sales = df.copy()
    fact_sales["sale_id"] = [f"S-{i+1:06d}" for i in range(len(fact_sales))]
    fact_sales["date_key"] = fact_sales["invoice_date"].dt.strftime("%Y%m%d").astype(int)
    fact_sales["product_key"] = fact_sales["product"].map(product_key_map)
    fact_sales["location_key"] = list(zip(fact_sales["region"], fact_sales["state"], fact_sales["city"]))
    fact_sales["location_key"] = fact_sales["location_key"].map(location_key_map)
    fact_sales = fact_sales.rename(columns={"retailer": "retailer_name"})
    fact_sales = fact_sales[[
        "sale_id", "date_key", "retailer_name", "product_key", "location_key",
        "sales_method", "price_per_unit", "units_sold", "total_sales",
        "operating_profit", "operating_margin", "total_sales_mismatch",
    ]]
    log(f"fact_sales: {len(fact_sales)} transaction lines")

    return {
        "dim_date": dim_date,
        "dim_retailer": dim_retailer,
        "dim_product": dim_product,
        "dim_location": dim_location,
        "fact_sales": fact_sales,
    }


def save_data(tables: dict[str, pd.DataFrame]) -> None:
    CLEANED_DIR.mkdir(parents=True, exist_ok=True)
    for name, table_df in tables.items():
        path = CLEANED_DIR / f"{name}.csv"
        table_df.to_csv(path, index=False)
        log(f"Saved {len(table_df)} rows to {path}")

    with open(CLEANED_DIR / "etl_log.txt", "w") as f:
        f.write("\n".join(log_lines))


def main() -> None:
    df = load_data(RAW_FILE)
    df = clean_data(df)
    tables = build_star_schema(df)
    save_data(tables)
    print("\nDone. Next: run sql/schema/ against your database, then python src/load_to_postgres.py")


if __name__ == "__main__":
    main()