-- Answers business question 10: sales method performance
-- How does operating margin differ across sales methods?
SET search_path TO retail;

SELECT
    f.sales_method,
    SUM(f.units_sold)       AS units_sold,
    SUM(f.total_sales)      AS revenue,
    SUM(f.operating_profit) AS profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct
FROM fact_sales f
GROUP BY f.sales_method
ORDER BY revenue DESC;