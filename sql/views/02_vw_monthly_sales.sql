-- ==========================================================
-- View: monthly revenue, profit, and margin
-- ==========================================================
SET search_path TO retail;

CREATE OR REPLACE VIEW vw_monthly_sales AS
SELECT
    d.year,
    d.month,
    d.year_month,
    SUM(f.units_sold)                AS units_sold,
    ROUND(SUM(f.total_sales), 2)     AS revenue,
    ROUND(SUM(f.operating_profit), 2) AS profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct
FROM fact_sales f
JOIN dim_date d ON f.date_key = d.date_key
GROUP BY d.year, d.month, d.year_month
ORDER BY d.year, d.month;