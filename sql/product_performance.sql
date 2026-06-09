SELECT
    dp.description,
    SUM(fs.revenue) AS revenue
FROM fact_sales fs
JOIN dim_product dp
ON fs.stockcode = dp.stockcode
GROUP BY dp.description
ORDER BY revenue DESC
LIMIT 20;