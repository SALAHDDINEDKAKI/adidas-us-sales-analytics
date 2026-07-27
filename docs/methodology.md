# Methodology - Adidas US Sales Analytics

## Project Overview
This document describes the step-by-step approach taken from raw data to
finished dashboard - what was done, in what order, and why. The business
questions this methodology answers are defined in
`docs/business_questions.md`.

---

## Step 1: Data source and acquisition
- **Source**: [Adidas US Sales Dataset](https://www.kaggle.com/datasets/heemalichaudhari/adidas-sales-dataset)
  on Kaggle (free account required, no payment).
- **File**: saved as `data/raw/adidas_us_sales.xlsx` - ~9,600 rows,
  covering January 2020 - December 2021.
- **Grain**: one row per sales transaction line.
- **Columns**: Retailer, Retailer ID, Invoice Date, Region, State, City,
  Product, Price per Unit, Units Sold, Total Sales, Operating Profit,
  Operating Margin, Sales Method.
- The raw file is kept untouched in `data/raw/` - all cleaning happens in
  a copy, never in place, so the original download is always available to
  re-run the pipeline from scratch.

---

## Step 2: Data cleaning (Python / pandas)
Performed in `src/data_cleaning.py`:
- Load the `.xlsx` file with `pandas.read_excel` (requires `openpyxl`).
- Standardize column names (lowercase, underscores).
- Check for and handle duplicate rows.
- Validate data types (dates parsed as datetime, monetary fields as
  numeric).
- Recalculate `Total Sales` (`Price per Unit x Units Sold`) and flag any
  rows where the source value disagrees with the recalculated one, rather
  than silently trusting either.
- Check for negative or zero values in price, units, or profit that would
  indicate a data entry error.
- **Retailer ID discarded as a key**: despite the dataset description
  calling it "a unique identifier assigned to each retailer," the real
  file shows the same `Retailer ID` value attached to multiple different
  retailer names. `retailer_name` is used as the key instead, since
  there are only 6 distinct retailers and the name is what's actually
  consistent - `Retailer ID` is dropped rather than kept as a misleading
  not-quite-key column.
- Export the cleaned, validated table to `data/cleaned/`.

---

## Step 3: Database design (star schema)
A single flat file is normalized into a star schema rather than queried
as-is, so the SQL layer mirrors how a real retail data warehouse is
structured:
- `dim_date` - calendar table (day, month, quarter, year) built
  independently of the fact table, for consistent time-intelligence.
- `dim_retailer` - one row per retailer, keyed on retailer name (see
  Step 2 for why `Retailer ID` isn't used).
- `dim_product` - one row per product line.
- `dim_location` - region, state, city.
- `fact_sales` - one row per transaction line, foreign keys to all four
  dimensions above, plus price, units sold, total sales, operating
  profit, operating margin, and sales method.

Schema DDL lives in `sql/schema/`, built and run in PostgreSQL.

---

## Step 4: Loading into PostgreSQL
- Database: `adidas_sales_db`, schema: `retail` (see `.env.example`).
- `src/db_connection.py` centralizes the connection logic so it's
  defined once and reused.
- `src/load_to_postgres.py` loads the cleaned tables into their
  respective star-schema tables, dimensions first, fact table last (to
  satisfy foreign key constraints).

---

## Step 5: SQL analysis
One query per business question, organized to match the categories in
`docs/business_questions.md`, saved individually in `sql/analysis/` so
each question maps directly to the query that answers it. Views used
across multiple queries (or by Power BI directly) are kept separately in
`sql/views/`.

---

## Step 6: Independent validation
Before trusting any number that ends up in the findings or the
dashboard, the key SQL results are cross-checked with an independent
pandas implementation in `src/eda_analysis.py`. If the two disagree, that
is treated as a bug to fix, not a rounding footnote.

---

## Step 7: Visualization (Power BI)
- Cleaned star-schema tables imported into Power BI, relationships built
  to mirror the schema (fact table in the center, dimensions around it).
- DAX measures (`dashboard/powerbi/dax_measures.txt`) built for every
  headline KPI and time-intelligence calculation needed by the business
  questions.
- Custom theme (`dashboard/powerbi/retail_theme.json`) applied for
  consistent, professional styling.
- Full build steps in `dashboard/powerbi/PowerBI_Build_Guide.md`.

---

## Step 8: Findings and recommendations
Results are written up in `docs/findings.md`, with concrete, prioritized
suggestions in `docs/recommendations.md` - both based only on what the
data actually shows, not on assumptions made before running the
analysis.