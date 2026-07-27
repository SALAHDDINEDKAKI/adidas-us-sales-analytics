-- Answers business question 9: retailer performance
-- Which retailers generate the most revenue, and does that match profit?
SET search_path TO retail;

SELECT
    r.retailer_name,
    SUM(f.total_sales)      AS revenue,
    SUM(f.operating_profit) AS profit,
    ROUND(SUM(f.operating_profit) / NULLIF(SUM(f.total_sales), 0) * 100, 2)
        AS margin_pct
FROM fact_sales f
JOIN dim_retailer r ON f.retailer_id = r.retailer_id
GROUP BY r.retailer_name
ORDER BY revenue DESC;
EOF