-- Answers business questions 4-6: product performance
-- Flags products with high revenue but comparatively low profit
SET search_path TO retail;

SELECT
    p.product_name,
    SUM(f.units_sold)  AS units_sold,
    SUM(f.total_sales) AS revenue,
    SUM(f.operating_profit) AS profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct
FROM fact_sales f
JOIN dim_product p ON f.product_key = p.product_key
GROUP BY p.product_name
ORDER BY revenue DESC;