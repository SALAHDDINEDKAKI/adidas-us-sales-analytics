from dotenv import load_dotenv
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine


load_dotenv()

file_path = Path(__file__).parent.parent / "data" / "cleaned" / "adidas_us_sales.csv"
df = pd.read_csv(file_path)

engine = create_engine("postgresql://salahddine:salahdkaki2001@localhost:5432/sales")
df.to_sql("sales", engine, if_exists="replace", index=False)

print("Data loaded into Postgres database.")