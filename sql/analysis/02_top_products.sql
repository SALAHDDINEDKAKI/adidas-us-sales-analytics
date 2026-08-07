SELECT product,
       SUM(total_sales) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
LIMIT 5;