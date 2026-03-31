-- KPI Queries for Power BI / Reporting
-- Author: Praveena Ayyappan

-- 1. Total Revenue & Profit by Month
SELECT
    d.year,
    d.month_name,
    ROUND(SUM(fs.revenue), 2)       AS total_revenue,
    ROUND(SUM(fs.profit),  2)       AS total_profit,
    ROUND(AVG(fs.profit / NULLIF(fs.revenue, 0)) * 100, 2) AS avg_margin_pct
FROM fact_sales fs
JOIN dim_date d ON fs.date_id = d.date_id
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;

-- 2. Top 10 Products by Revenue
SELECT
    p.product_name,
    p.category,
    ROUND(SUM(fs.revenue), 2)  AS total_revenue,
    ROUND(SUM(fs.profit),  2)  AS total_profit,
    SUM(fs.quantity)           AS units_sold
FROM fact_sales fs
JOIN dim_product p ON fs.product_id = p.product_id
GROUP BY p.product_id, p.product_name, p.category
ORDER BY total_revenue DESC
LIMIT 10;

-- 3. Revenue by Region and Segment
SELECT
    c.region,
    c.segment,
    ROUND(SUM(fs.revenue), 2)  AS total_revenue,
    COUNT(DISTINCT fs.order_id) AS total_orders,
    ROUND(AVG(fs.revenue), 2)  AS avg_order_value
FROM fact_sales fs
JOIN dim_customer c ON fs.customer_id = c.customer_id
GROUP BY c.region, c.segment
ORDER BY total_revenue DESC;

-- 4. Month-over-Month Growth (CTE approach)
WITH monthly_revenue AS (
    SELECT
        d.year,
        d.month,
        SUM(fs.revenue) AS revenue
    FROM fact_sales fs
    JOIN dim_date d ON fs.date_id = d.date_id
    GROUP BY d.year, d.month
)
SELECT
    year, month, revenue,
    LAG(revenue) OVER (ORDER BY year, month)                             AS prev_revenue,
    ROUND(
        (revenue - LAG(revenue) OVER (ORDER BY year, month))
        / NULLIF(LAG(revenue) OVER (ORDER BY year, month), 0) * 100, 2
    )                                                                    AS mom_growth_pct
FROM monthly_revenue;

-- 5. Customer Segment Breakdown
SELECT
    c.segment,
    COUNT(DISTINCT fs.customer_id)  AS unique_customers,
    ROUND(SUM(fs.revenue), 2)       AS total_revenue,
    ROUND(AVG(fs.revenue), 2)       AS avg_spend
FROM fact_sales fs
JOIN dim_customer c ON fs.customer_id = c.customer_id
GROUP BY c.segment
ORDER BY total_revenue DESC;
