SELECT retailer,
       SUM(total_sales) AS revenue,
       AVG(operating_margin) AS avg_margin
FROM sales
GROUP BY retailer
ORDER BY revenue DESC;