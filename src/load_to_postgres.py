"""
load_to_postgres.py
----------------------
Loads the cleaned Adidas star-schema tables from data/cleaned/ into
PostgreSQL, using the shared connection helper in db_connection.py.
"""

import os
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from db_connection import get_engine, get_connection  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLEANED_DIR = PROJECT_ROOT / "data" / "cleaned"
DB_SCHEMA = os.getenv("DB_SCHEMA", "retail")

LOAD_ORDER = [
    ("dim_date", "dim_date.csv"),
    ("dim_retailer", "dim_retailer.csv"),
    ("dim_product", "dim_product.csv"),
    ("dim_location", "dim_location.csv"),
    ("fact_sales", "fact_sales.csv"),
]


def load_all() -> None:
    engine = get_engine()
    for table, filename in LOAD_ORDER:
        path = CLEANED_DIR / filename
        if not path.exists():
            raise FileNotFoundError(
                f"{path} not found. Run data_cleaning.py first — "
                f"it should produce this file in data/cleaned/."
            )
        df = pd.read_csv(path)
        df.to_sql(table, engine, schema=DB_SCHEMA, if_exists="append",
                  index=False, chunksize=5000, method="multi")
        print(f"Loaded {len(df):,} rows into {DB_SCHEMA}.{table}")
    print("\nAll tables loaded. Verifying row counts...\n")
    verify_row_counts()


def verify_row_counts() -> None:
    with get_connection() as conn:
        with conn.cursor() as cur:
            for table, _ in LOAD_ORDER:
                cur.execute(f"SELECT COUNT(*) FROM {DB_SCHEMA}.{table};")
                print(f"{DB_SCHEMA}.{table}: {cur.fetchone()[0]:,} rows")


if __name__ == "__main__":
    load_all()
    print("\nDone. Run sql/views/ next, then sql/analysis/.")