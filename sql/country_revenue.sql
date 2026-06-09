SELECT
    dc.country,
    SUM(fs.revenue) AS revenue
FROM fact_sales fs
JOIN dim_customer dc
ON fs.customer_id = dc.customer_id
GROUP BY dc.country
ORDER BY revenue DESC;