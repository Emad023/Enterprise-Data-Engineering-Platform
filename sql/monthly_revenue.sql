SELECT
    EXTRACT(YEAR FROM date_id) AS year,
    EXTRACT(MONTH FROM date_id) AS month,
    SUM(revenue) AS revenue
FROM fact_sales
GROUP BY year, month
ORDER BY year, month;