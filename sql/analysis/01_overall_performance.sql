-- Answers business questions 1-3: overall performance
-- Headline KPIs: total revenue, profit, margin, and entity counts
SET search_path TO retail;

SELECT
    ROUND(SUM(f.total_sales), 2)      AS total_revenue,
    ROUND(SUM(f.operating_profit), 2) AS total_profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct,
    COUNT(DISTINCT f.retailer_name) AS distinct_retailers,
    COUNT(DISTINCT l.region)        AS distinct_regions,
    COUNT(DISTINCT f.product_key)   AS distinct_products
FROM fact_sales f
JOIN dim_location l ON f.location_key = l.location_key;