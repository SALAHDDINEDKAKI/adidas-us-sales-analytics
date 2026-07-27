# Data Dictionary - Adidas US Sales Analytics

Star schema: 1 fact table (`fact_sales`) + 4 dimension tables. Grain of
`fact_sales` is **one row per sales transaction line** from the source
Adidas US Sales Datasets file.

## dim_date
| Column | Type | Description |
|---|---|---|
| date_key | INTEGER (PK) | Surrogate key, `YYYYMMDD` |
| full_date | DATE | Calendar date |
| day / month / year | SMALLINT | Date parts |
| month_name | VARCHAR | "January", "February"... |
| quarter | SMALLINT | 1-4 |
| day_of_week | VARCHAR | "Monday", "Tuesday"... |
| is_weekend | BOOLEAN | TRUE if Sat/Sun |
| year_month | VARCHAR | "2021-07", used for monthly grouping/trend charts |

Full calendar (every day, not just days with a transaction), so
time-intelligence in Power BI (MTD/YTD/etc.) always has a complete date
range to work against.

## dim_retailer
| Column | Type | Description |
|---|---|---|
| retailer_name | VARCHAR (PK) | e.g. "Foot Locker", "West Gear" |

**Note**: the source file's `Retailer ID` column is *not* used as the
key. It looked like a natural per-retailer identifier, but the real
data shows the same `Retailer ID` value attached to multiple different
retailer names - it isn't reliably unique. `retailer_name` is used
instead, since there are only 6 distinct retailers and the name is what
actually stays consistent. `Retailer ID` is dropped entirely during
cleaning rather than kept as a misleading column. See
`docs/methodology.md`, Step 2.

## dim_product
| Column | Type | Description |
|---|---|---|
| product_key | VARCHAR (PK) | Surrogate, e.g. `P-001` |
| product_name | VARCHAR | e.g. "Men's Street Footwear" |

Surrogate key generated during cleaning - the source file has no
product ID, only a product name.

## dim_location
| Column | Type | Description |
|---|---|---|
| location_key | VARCHAR (PK) | Surrogate, e.g. `L-001` |
| region | VARCHAR | e.g. "West", "Northeast" |
| state | VARCHAR | e.g. "California" |
| city | VARCHAR | e.g. "Los Angeles" |

Surrogate key generated during cleaning - one row per distinct
region/state/city combination referenced by a transaction.

## fact_sales
| Column | Type | Description |
|---|---|---|
| sale_id | VARCHAR (PK) | Surrogate, e.g. `S-000001` |
| date_key | INTEGER (FK -> dim_date) | Invoice date |
| retailer_name | VARCHAR (FK -> dim_retailer) | Who sold it |
| product_key | VARCHAR (FK -> dim_product) | What was sold |
| location_key | VARCHAR (FK -> dim_location) | Where it was sold |
| sales_method | VARCHAR | In-store / Online / Outlet |
| price_per_unit | NUMERIC(10,2) | Price at time of sale |
| units_sold | INTEGER | Units on this transaction line |
| total_sales | NUMERIC(12,2) | **Recalculated**: `price_per_unit x units_sold`, not the raw source value (see quirks below) |
| operating_profit | NUMERIC(12,2) | As reported, **corrected** in rows flagged by `total_sales_mismatch` (see below) |
| operating_margin | NUMERIC(6,4) | **Recalculated**: `operating_profit / total_sales`, for internal consistency |
| total_sales_mismatch | BOOLEAN | TRUE where the source `Total Sales` value disagreed with `price_per_unit x units_sold` |

## Known, real data-quality issues (see `src/data_cleaning.py` and `docs/methodology.md`)
These were found in the actual downloaded dataset, not synthetically
introduced, and are handled explicitly during cleaning rather than
silently:

- **`Total Sales` "extra zero" bug**: in ~40% of rows (3,886 of 9,648),
  the source `Total Sales` value is exactly 10x too high relative to
  `price_per_unit x units_sold`. Recalculated from the two source
  columns; the disagreement is preserved in `total_sales_mismatch`
  rather than silently discarded.
- **`Operating Profit` inflated by the same bug, in the same rows**:
  not just `Total Sales` - `Operating Profit` in those same rows is
  also inflated by the same ~10x ratio (it was evidently calculated
  from the same bad figure). Corrected proportionally using each row's
  own overstatement ratio, not a hardcoded "divide by 10." Missing this
  turns a normal ~35-45% margin into an impossible >250% margin - this
  was caught by sanity-checking the headline KPIs, not by inspecting
  individual rows.
- **`Retailer ID` not reliably unique per retailer** - see `dim_retailer`
  above.
- **~4 rows with non-positive price or units** - dropped as data-entry
  errors, not legitimate transactions.