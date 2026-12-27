USE supply_chain_db;

-- 1. Overall KPIs
SELECT COUNT(*) AS total_orders, SUM(sales_amount) AS revenue,
       SUM(profit) AS estimated_profit, AVG(shipping_cost) AS avg_shipping_cost
FROM supply_chain_orders;

-- 2. Monthly revenue and profit
SELECT DATE_FORMAT(order_date, '%Y-%m') AS month,
       ROUND(SUM(sales_amount),2) AS revenue,
       ROUND(SUM(profit),2) AS profit
FROM supply_chain_orders
GROUP BY month ORDER BY month;

-- 3. Delivery performance
SELECT delivery_status, COUNT(*) AS orders,
       ROUND(100 * COUNT(*) / (SELECT COUNT(*) FROM supply_chain_orders),2) AS pct
FROM supply_chain_orders GROUP BY delivery_status;

-- 4. Supplier scorecard
SELECT supplier, COUNT(*) AS orders,
       ROUND(AVG(actual_delivery_days),1) AS avg_delivery_days,
       ROUND(SUM(shipping_cost),2) AS shipping_spend
FROM supply_chain_orders GROUP BY supplier ORDER BY orders DESC;

-- 5. Best products by revenue
SELECT product, SUM(quantity) AS units_sold,
       ROUND(SUM(sales_amount),2) AS revenue,
       ROUND(SUM(profit),2) AS profit
FROM supply_chain_orders GROUP BY product ORDER BY revenue DESC;

-- 6. City-wise revenue
SELECT customer_city, region, ROUND(SUM(sales_amount),2) AS revenue
FROM supply_chain_orders GROUP BY customer_city, region ORDER BY revenue DESC;

-- 7. Delayed shipments
SELECT order_id, customer_city, supplier, promised_days, actual_delivery_days
FROM supply_chain_orders
WHERE delivery_status = 'Delayed'
ORDER BY actual_delivery_days - promised_days DESC;
