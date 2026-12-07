SELECT
    product,
    SUM(quantity * unit_price) AS total_revenue
FROM orders
GROUP BY product
ORDER BY total_revenue DESC;