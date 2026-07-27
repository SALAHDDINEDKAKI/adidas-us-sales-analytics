-- Answers business questions 7-8: regional performance
-- Highest-performing region.
SET search_path TO retail;

-- Revenue and profit by region
SELECT
    l.region,
    SUM(f.total_sales)      AS revenue,
    SUM(f.operating_profit) AS profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct
FROM fact_sales f
JOIN dim_location l ON f.location_key = l.location_key
GROUP BY l.region
ORDER BY revenue DESC;

