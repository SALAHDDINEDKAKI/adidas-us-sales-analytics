SELECT sales_method,
       SUM(total_sales) AS revenue,
       ROUND(AVG(operating_margin)::numeric, 2) AS avg_margin
FROM sales
GROUP BY sales_method
ORDER BY revenue DESC;