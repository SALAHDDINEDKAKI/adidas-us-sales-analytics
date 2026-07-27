-- ==========================================================
-- View: retailer-level performance
-- ==========================================================
SET search_path TO retail;

CREATE OR REPLACE VIEW vw_retailer_performance AS
SELECT
    f.retailer_name,
    ROUND(SUM(f.total_sales), 2)     AS revenue,
    ROUND(SUM(f.operating_profit), 2) AS profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct
FROM fact_sales f
GROUP BY f.retailer_name;