-- ==========================================================
-- View: product-level performance
-- ==========================================================
SET search_path TO retail;

CREATE OR REPLACE VIEW vw_product_performance AS
SELECT
    p.product_name,
    SUM(f.units_sold)                AS units_sold,
    ROUND(SUM(f.total_sales), 2)     AS revenue,
    ROUND(SUM(f.operating_profit), 2) AS profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct
FROM fact_sales f
JOIN dim_product p ON f.product_key = p.product_key
GROUP BY p.product_name;