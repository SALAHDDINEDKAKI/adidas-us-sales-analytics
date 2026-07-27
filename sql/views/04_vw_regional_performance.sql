-- ==========================================================
-- View: regional performance
-- ==========================================================
SET search_path TO retail;

CREATE OR REPLACE VIEW vw_regional_performance AS
SELECT
    l.region,
    ROUND(SUM(f.total_sales), 2)     AS revenue,
    ROUND(SUM(f.operating_profit), 2) AS profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct
FROM fact_sales f
JOIN dim_location l ON f.location_key = l.location_key
GROUP BY l.region;