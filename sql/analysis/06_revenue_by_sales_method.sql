SELECT sales_method,
       SUM(total_sales) AS revenue,
       AVG(operating_margin) AS avg_margin
FROM sales
GROUP BY sales_method
ORDER BY revenue DESC;