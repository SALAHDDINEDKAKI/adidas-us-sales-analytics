# Methodology

How this analysis was actually put together, step by step.

## 1. Source data

The raw file is `data/raw/adidas_us_sales.xlsx`, a Kaggle export of Adidas US retail transactions. It doesn't come in ready to use — the real table starts a few rows down, after a title row and some blank rows, and there's a stray blank column running through the whole sheet.

## 2. Cleaning (`src/01_data_cleaning.py`)

- Skipped the first 4 rows on load so pandas picks up the real header row instead of the blank rows above it, and dropped the blank column by only reading columns B through N.
- Renamed columns to lowercase with underscores (`Price per Unit` → `price_per_unit`), since that's what gets typed constantly in every script afterward.
- Checked for duplicate rows — none found.
- Checked for rows with a zero or negative price or unit count, since those aren't real transactions. Found and dropped 4 rows out of 9,648.
- **Found a bigger issue while checking totals**: summing the raw `Total Sales` column gave a number far outside a realistic range. Comparing it against `price_per_unit × units_sold` showed the two didn't match for a large share of rows. Rather than patch individual rows, I recalculated `total_sales` from price × units directly, and recalculated `operating_profit` from the corrected `total_sales × operating_margin`. Both were re-verified against known reference totals afterward.
- Exported the result to `data/cleaned/adidas_us_sales.csv`.

## 3. Exploration (`src/03_eda.py`, `src/04_visualize.py`)

Before building anything visual, I ran the numbers straight in pandas — total revenue and profit, revenue grouped by product/region/retailer/sales method, and the monthly trend — to know what the answers *should* look like before seeing them in a chart or a dashboard. Charts came after, once the underlying numbers were already confirmed.

## 4. Loading into PostgreSQL (`src/02_load_to_sql.py`)

The cleaned CSV gets loaded into a `sales` table in a local Postgres database using SQLAlchemy. The loader recalculates `total_sales` and `operating_profit` once more before writing, so the database always holds the corrected figures. The table structure is documented in `sql/schema/create_sales_table.sql`.

Connection details are read from a `.env` file (`DB_URL`) rather than hardcoded, so credentials never end up in the code itself. The `.env` file is excluded from git.

One thing to know: pandas writes decimal columns as `double precision`, and PostgreSQL's two-argument `ROUND()` only accepts `numeric`. The analysis queries therefore cast values with `::numeric` before rounding.

## 5. SQL analysis (`sql/analysis/`)

Each business question from `docs/business_questions.md` has its own `.sql` file. Every query result was checked against the equivalent pandas output before being treated as correct — total revenue and profit, top products, region and retailer breakdowns, monthly trend, and sales-method comparison all matched exactly between the two.

## 6. Dashboards

Two versions, built from the same verified numbers:
- **Power BI** (`dashboard/adidas-us-sales-dashboard.pbix`), connected directly to the Postgres `sales` table.
- **HTML/CSS/JS** (`dashboard/adidas-sales-dashboard.html`), built as a standalone version that doesn't need Power BI installed to view. The dynamic region-filtering version pulls its numbers from the same cleaned dataset, recomputed per region using the same cleaning logic as step 2 — not hand-typed from the dashboard.

## Why cross-checking mattered here

The single biggest issue in this whole project wasn't a coding problem, it was a data trust problem — the raw revenue and profit figures were wrong, and every downstream number would have been wrong too if I'd built on top of them without checking. Running the same totals in three different tools (pandas, SQL, Power BI) and confirming they agreed was the way I made sure that didn't happen quietly.