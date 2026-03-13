-- Customer Analysis
-- Answers: Who are our best customers? Who is at risk of churning?

-- 1. Customer value segmentation (RFM-style)
WITH customer_stats AS (
    SELECT
        customer_id,
        COUNT(*)                                          AS order_count,
        SUM(revenue)                                      AS total_revenue,
        SUM(profit)                                       AS total_profit,
        ROUND(AVG(revenue), 0)                            AS avg_order_value,
        MAX(order_date)                                   AS last_order_date,
        MIN(order_date)                                   AS first_order_date,
        DATEDIFF('day', MIN(order_date), MAX(order_date)) AS customer_lifespan_days
    FROM sales
    GROUP BY customer_id
)
SELECT
    customer_id,
    order_count,
    total_revenue,
    total_profit,
    avg_order_value,
    last_order_date,
    customer_lifespan_days,
    CASE
        WHEN total_revenue >= 500000 AND order_count >= 10 THEN 'Champion'
        WHEN total_revenue >= 200000 AND order_count >= 5  THEN 'Loyal'
        WHEN order_count >= 3                              THEN 'Regular'
        WHEN order_count = 1                               THEN 'One-time'
        ELSE 'At risk'
    END AS segment
FROM customer_stats
ORDER BY total_revenue DESC;


-- 2. Customer acquisition by month
SELECT
    strftime(first_order_date, '%Y-%m') AS acquisition_month,
    COUNT(*)                             AS new_customers
FROM (
    SELECT customer_id, MIN(order_date) AS first_order_date
    FROM sales
    GROUP BY customer_id
) t
GROUP BY acquisition_month
ORDER BY acquisition_month;


-- 3. Repeat purchase rate
WITH order_counts AS (
    SELECT customer_id, COUNT(*) AS orders
    FROM sales
    GROUP BY customer_id
)
SELECT
    COUNT(*)                                                   AS total_customers,
    SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END)               AS repeat_customers,
    ROUND(SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS repeat_rate_pct
FROM order_counts;


-- 4. Average order value by segment and channel
SELECT
    channel,
    ROUND(AVG(revenue), 0)   AS avg_order_value,
    ROUND(AVG(quantity), 2)  AS avg_units_per_order,
    COUNT(*)                  AS order_count
FROM sales
GROUP BY channel
ORDER BY avg_order_value DESC;
