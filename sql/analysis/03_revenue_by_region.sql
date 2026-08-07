SELECT region,
       SUM(total_sales) AS revenue,
       AVG(operating_margin) AS avg_margin
FROM sales
GROUP BY region
ORDER BY revenue DESC;