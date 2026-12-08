-- name: monthly_revenue
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(sales), 2)  AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       COUNT(DISTINCT order_id) AS orders
FROM orders
GROUP BY month
ORDER BY month;

-- name: yearly_summary
SELECT strftime('%Y', order_date) AS year,
       ROUND(SUM(sales), 2)  AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct
FROM orders
GROUP BY year
ORDER BY year;

-- name: category_performance
SELECT category,
       ROUND(SUM(sales), 2)  AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct
FROM orders
GROUP BY category
ORDER BY revenue DESC;

-- name: subcategory_profit
SELECT category, sub_category,
       ROUND(SUM(sales), 2)  AS revenue,
       ROUND(SUM(profit), 2) AS profit
FROM orders
GROUP BY category, sub_category
ORDER BY profit;

-- name: region_performance
SELECT region,
       ROUND(SUM(sales), 2)  AS revenue,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct,
       COUNT(DISTINCT customer_id) AS customers
FROM orders
GROUP BY region
ORDER BY revenue DESC;

-- name: discount_impact
SELECT discount,
       COUNT(*) AS order_lines,
       ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct
FROM orders
GROUP BY discount
ORDER BY discount;

-- name: top_customers
SELECT customer_id, customer_name,
       ROUND(SUM(sales), 2) AS revenue,
       COUNT(DISTINCT order_id) AS orders
FROM orders
GROUP BY customer_id, customer_name
ORDER BY revenue DESC
LIMIT 10;
