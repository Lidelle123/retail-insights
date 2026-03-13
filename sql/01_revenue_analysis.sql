-- Revenue Analysis
-- Answers: Where does revenue come from? What grows? What shrinks?

-- 1. Monthly revenue and profit trend
SELECT
    strftime(order_date, '%Y-%m')        AS month,
    COUNT(*)                              AS orders,
    SUM(quantity)                         AS units_sold,
    SUM(revenue)                          AS total_revenue,
    SUM(profit)                           AS total_profit,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct
FROM sales
GROUP BY month
ORDER BY month;


-- 2. Revenue by category
SELECT
    category,
    COUNT(*)                              AS orders,
    SUM(revenue)                          AS total_revenue,
    SUM(profit)                           AS total_profit,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
    ROUND(SUM(revenue) * 100.0 / SUM(SUM(revenue)) OVER (), 2) AS revenue_share_pct
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;


-- 3. Revenue by region
SELECT
    region,
    COUNT(*)                              AS orders,
    SUM(revenue)                          AS total_revenue,
    SUM(profit)                           AS total_profit,
    ROUND(AVG(revenue), 0)                AS avg_order_value
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;


-- 4. Revenue by channel
SELECT
    channel,
    COUNT(*)                              AS orders,
    SUM(revenue)                          AS total_revenue,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
    ROUND(SUM(revenue) * 100.0 / SUM(SUM(revenue)) OVER (), 2) AS revenue_share_pct
FROM sales
GROUP BY channel
ORDER BY total_revenue DESC;


-- 5. Top 10 products by revenue
SELECT
    product,
    category,
    SUM(quantity)                         AS units_sold,
    SUM(revenue)                          AS total_revenue,
    SUM(profit)                           AS total_profit,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct
FROM sales
GROUP BY product, category
ORDER BY total_revenue DESC
LIMIT 10;
