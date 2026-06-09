SELECT
    customer_id,
    SUM(revenue) AS total_revenue
FROM fact_sales
GROUP BY customer_id
ORDER BY total_revenue DESC
LIMIT 10;