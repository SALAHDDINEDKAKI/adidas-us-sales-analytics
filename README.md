# Adidas US Sales Analytics

End-to-end analysis of Adidas' US retail sales data — from raw Excel export to a cleaned Postgres database, SQL business queries, and two dashboards (Power BI + a standalone HTML version).

## What this is

I wanted a project that covered the full pipeline a data analyst actually works in, not just one tool in isolation. So this one goes: messy Excel file → Python cleaning → PostgreSQL → SQL analysis → Power BI dashboard → a web version of the same dashboard built from scratch with HTML/CSS/JS.

The dataset covers 9,644 transactions across 6 retailers, 5 US regions, and 6 product categories, from January 2020 to December 2021.

## Key findings

- **West brings in the most revenue ($36.4M) but has the weakest margin (35.7%)** — South does less than half the revenue but converts at 44.8%, the best of any region.
- **Online is the strongest sales channel on every metric** — highest revenue and highest margin, ahead of both Outlet and In-store.
- **Revenue roughly tripled from 2020 to 2021.** Every single month of 2021 outsold its 2020 counterpart.
- **Found and fixed a data quality issue**: the raw `Total Sales` and `Operating Profit` columns were inflated in a large share of rows. Rather than trust the source values, I recalculated both from `price_per_unit × units_sold` and cross-checked against `operating_margin` before building any of the analysis on top of it.

## Tools used

- **Python** (pandas) — cleaning, validation, exploratory analysis
- **PostgreSQL** — storing the cleaned data, running business-question queries
- **Power BI** — interactive dashboard
- **HTML/CSS/JS + Chart.js** — a lightweight web version of the same dashboard, no Power BI license needed to view it

## Project structure

```
adidas-us-sales-analytics/
├── data/
│   ├── raw/              # original Excel export
│   └── cleaned/           # cleaned CSV, output of src/data_cleaning.py
├── src/
│   ├── data_cleaning.py   # load, clean, validate, export
│   ├── eda.py              # exploratory analysis in pandas
│   ├── visualize.py        # matplotlib charts
│   └── load_to_sql.py      # loads cleaned data into Postgres
├── sql/
│   ├── schema/             # table definition
│   └── analysis/           # one .sql file per business question
├── dashboard/
│   ├── adidas-us-sales-dashboard.pbix
│   └── adidas-sales-dashboard.html
├── outputs/
│   └── charts/              # exported PNGs from visualize.py
└── requirements.txt
```

## Running it yourself

1. Clone the repo and install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the cleaning script:
   ```
   python src/data_cleaning.py
   ```
3. Load the cleaned data into your own Postgres database (update the connection details in `.env` first):
   ```
   python src/load_to_sql.py
   ```
4. Run any of the queries in `sql/analysis/`, or open `dashboard/adidas-sales-dashboard.html` directly in a browser — it works standalone, no database connection needed.

## Data source

[Adidas US Sales Dataset](https://www.kaggle.com/) on Kaggle.

## About me

Built by Salahddine Dkaki as part of a data analytics portfolio. Reach out on [LinkedIn](https://www.linkedin.com/in/salahddinedkaki/).
