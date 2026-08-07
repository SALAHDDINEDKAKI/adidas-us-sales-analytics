SELECT DATE_TRUNC('month', invoice_date) AS month,
       SUM(total_sales) AS revenue
FROM sales
GROUP BY month
ORDER BY month;