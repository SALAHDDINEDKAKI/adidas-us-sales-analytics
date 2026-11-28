# Business Questions

The questions this analysis was built to answer, and where each one gets answered in the project.

1. **What's our total revenue, profit, and overall margin?**
   `sql/analysis/01_total_revenue_profit.sql` · Power BI KPI cards

2. **Which products are driving revenue, and are they the ones driving profit too?**
   `sql/analysis/02_top_products.sql` · `src/03_eda.py`

3. **Which regions perform best, and does "best revenue" also mean "best margin"?**
   `sql/analysis/03_revenue_by_region.sql`

4. **Which retailer partners are we most reliant on, and which convert most efficiently?**
   `sql/analysis/04_revenue_by_retailer.sql`

5. **How has revenue trended month over month across the two years in the dataset?**
   `sql/analysis/05_monthly_revenue_trend.sql` · dashboard line chart

6. **Which sales channel — online, outlet, or in-store — performs best, on both revenue and margin?**
   `sql/analysis/06_revenue_by_sales_method.sql`

7. **Can we trust the numbers as given, or does the raw data need to be checked first?**
   Covered in `src/01_data_cleaning.py` — see `docs/findings.md` for what turned up.

8. **Is the cleaned data stored in a form we can query reliably?**
   Table defined in `sql/schema/create_sales_table.sql` · loaded into PostgreSQL with `src/02_load_to_sql.py`