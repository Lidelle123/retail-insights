-- Profitability Analysis
-- Answers: What makes money? What looks busy but doesn't deliver?

-- 1. Margin ranking by category
SELECT
    category,
    SUM(revenue)                                         AS total_revenue,
    SUM(cost)                                            AS total_cost,
    SUM(profit)                                          AS total_profit,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2)        AS margin_pct,
    RANK() OVER (ORDER BY SUM(profit) * 1.0 / SUM(revenue) DESC) AS margin_rank
FROM sales
GROUP BY category
ORDER BY margin_pct DESC;


-- 2. Products with high volume but low margin (operational risk)
SELECT
    product,
    category,
    SUM(quantity)                                        AS units_sold,
    SUM(revenue)                                         AS total_revenue,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2)        AS margin_pct
FROM sales
GROUP BY product, category
HAVING SUM(quantity) > 50
   AND ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) < 25
ORDER BY units_sold DESC;


-- 3. Profitability by region and category (cross-tab view)
SELECT
    region,
    category,
    SUM(revenue)                                         AS revenue,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2)        AS margin_pct
FROM sales
GROUP BY region, category
ORDER BY region, margin_pct DESC;


-- 4. Monthly profit growth (month-over-month)
WITH monthly AS (
    SELECT
        strftime(order_date, '%Y-%m')   AS month,
        SUM(profit)                      AS total_profit
    FROM sales
    GROUP BY month
)
SELECT
    month,
    total_profit,
    LAG(total_profit) OVER (ORDER BY month)                     AS prev_month_profit,
    ROUND(
        (total_profit - LAG(total_profit) OVER (ORDER BY month))
        * 100.0 / NULLIF(LAG(total_profit) OVER (ORDER BY month), 0),
        2
    ) AS mom_growth_pct
FROM monthly
ORDER BY month;


-- 5. Channel profitability comparison
SELECT
    channel,
    COUNT(*)                                             AS orders,
    SUM(revenue)                                         AS revenue,
    SUM(profit)                                          AS profit,
    ROUND(SUM(profit) * 100.0 / SUM(revenue), 2)        AS margin_pct,
    ROUND(AVG(profit), 0)                                AS avg_profit_per_order
FROM sales
GROUP BY channel
ORDER BY margin_pct DESC;
