-- E-COMMERCE SALES ANALYSIS
-- PostgreSQL-compatible SQL
-- Import ecommerce_transactions.csv into a table named
-- ecommerce_transactions before running these queries.

-- 1. Total revenue and profit
SELECT
    SUM(revenue) AS total_revenue,
    SUM(profit) AS total_profit
FROM ecommerce_transactions;

-- 2. Revenue and profit by category
SELECT
    category,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit,
    SUM(quantity) AS units_sold
FROM ecommerce_transactions
GROUP BY category
ORDER BY revenue DESC;

-- 3. Top 10 products by revenue
SELECT
    product,
    SUM(revenue) AS revenue,
    SUM(profit) AS profit,
    SUM(quantity) AS units_sold
FROM ecommerce_transactions
GROUP BY product
ORDER BY revenue DESC
LIMIT 10;

-- 4. Top 10 customers by revenue
SELECT
    customer_id,
    SUM(revenue) AS revenue,
    COUNT(DISTINCT order_id) AS orders
FROM ecommerce_transactions
GROUP BY customer_id
ORDER BY revenue DESC
LIMIT 10;

-- 5. Monthly revenue
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(revenue) AS revenue
FROM ecommerce_transactions
GROUP BY month
ORDER BY month;

-- 6. Average order value
SELECT
    AVG(revenue) AS average_order_value
FROM ecommerce_transactions;

-- 7. Products generating the top 20% revenue band
WITH product_revenue AS (
    SELECT
        product,
        SUM(revenue) AS revenue
    FROM ecommerce_transactions
    GROUP BY product
),
cutoff AS (
    SELECT
        PERCENTILE_CONT(0.80)
        WITHIN GROUP (ORDER BY revenue) AS revenue_cutoff
    FROM product_revenue
)
SELECT
    p.product,
    p.revenue
FROM product_revenue p
CROSS JOIN cutoff c
WHERE p.revenue >= c.revenue_cutoff
ORDER BY p.revenue DESC;
