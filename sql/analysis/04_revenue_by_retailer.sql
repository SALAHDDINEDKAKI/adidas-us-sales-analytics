SELECT retailer,
       SUM(total_sales) AS revenue,
       ROUND(AVG(operating_margin)::numeric, 2) AS avg_margin
FROM sales
GROUP BY retailer
ORDER BY revenue DESC;