# Adidas US Sales Analytics

End-to-end analysis of Adidas' US retail sales data — from raw Excel export to a cleaned Postgres database, SQL business queries, and a dashboard (Power BI).

## What this is

I wanted a project that covered the full pipeline a data analyst actually works in, not just one tool in isolation. So this one goes: messy Excel file → Python cleaning → PostgreSQL → SQL analysis → Power BI dashboard.

The dataset covers 9,644 transactions (after cleaning) across 6 retailers, 5 US regions, and 6 product categories, from January 2020 to December 2021.

## Key findings

- **West brings in the most revenue ($36.4M) but has the weakest margin (39.67%)** — South does just over half of West's revenue but converts at 46.69%, the best margin of any region.
- **Online is the strongest sales channel on every metric** — highest revenue ($44.97M) and highest margin (46.41%), ahead of both Outlet and In-store.
- **Men's Athletic Footwear is the product to watch** — second-highest unit sales, but the lowest margin (36.14%) of any product.
- **Revenue nearly tripled from 2020 to 2021.** Every single month of 2021 outsold its 2020 counterpart.
- **Found and fixed a data quality issue**: the raw `Total Sales` and `Operating Profit` columns were inflated in a large share of rows. Rather than trust the source values, I recalculated both from `price_per_unit × units_sold` and `operating_margin` before building any of the analysis on top of them. I also dropped 4 rows with a zero or negative price or unit count.

The full write-up is in [`docs/findings.md`](docs/findings.md).

## Tools used

- **Python** (pandas, SQLAlchemy) — cleaning, validation, exploratory analysis, loading into the database
- **PostgreSQL** — storing the cleaned data, running business-question queries
- **Power BI** — interactive dashboard

## Project structure

```
adidas-us-sales-analytics/
├── data/
│   ├── raw/                     # original Excel export
│   └── cleaned/                 # cleaned CSV, output of src/01_data_cleaning.py
├── src/
│   ├── 01_data_cleaning.py      # load, clean, validate, export
│   ├── 02_load_to_sql.py        # loads cleaned data into Postgres
│   ├── 03_eda.py                # exploratory analysis in pandas
│   └── 04_visualize.py          # matplotlib charts
├── sql/
│   ├── schema/
│   │   └── create_sales_table.sql   # table definition
│   └── analysis/                # one .sql file per business question
├── docs/
│   ├── business_questions.md    # the questions the analysis answers
│   ├── methodology.md           # how the analysis was built, step by step
│   ├── findings.md              # results
│   └── recommendations.md       # what to investigate next
├── dashboard/
│   └── adidas-us-sales-dashboard.pbix
├── outputs/
│   └── charts/                  # exported PNGs from 04_visualize.py
├── .env                         # local database connection (not in git)
└── requirements.txt
```

## Documentation

- [`docs/business_questions.md`](docs/business_questions.md) — the seven questions this project answers and which file answers each
- [`docs/methodology.md`](docs/methodology.md) — cleaning steps, loading, SQL checks, and cross-checking
- [`docs/findings.md`](docs/findings.md) — results by product, region, retailer, channel, and year
- [`docs/recommendations.md`](docs/recommendations.md) — angles worth investigating further

## Running it yourself

1. Clone the repo, create a virtual environment, and install dependencies:
   ```
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run the cleaning script:
   ```
   python src/01_data_cleaning.py
   ```
3. Create a PostgreSQL database (for example `sales`) and add its connection string to a `.env` file in the project root:
   ```
   DB_URL=postgresql://USER:PASSWORD@localhost:5432/sales
   ```
4. Load the cleaned data into Postgres:
   ```
   python src/02_load_to_sql.py
   ```
5. Run any of the queries in `sql/analysis/`, no database connection needed.

## Data source

[Adidas US Sales Dataset](https://www.kaggle.com/) on Kaggle.

## About me

Built by Salahddine Dkaki as part of a data analytics portfolio. Reach out on [LinkedIn](https://www.linkedin.com/in/salahddinedkaki/).