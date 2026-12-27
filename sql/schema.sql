CREATE DATABASE IF NOT EXISTS supply_chain_db;
USE supply_chain_db;

CREATE TABLE supply_chain_orders (
  order_id VARCHAR(20) PRIMARY KEY,
  order_date DATE,
  ship_date DATE,
  delivery_date DATE,
  customer_city VARCHAR(60),
  region VARCHAR(30),
  product VARCHAR(80),
  category VARCHAR(50),
  quantity INT,
  unit_price DECIMAL(12,2),
  discount_pct DECIMAL(5,2),
  sales_amount DECIMAL(14,2),
  product_cost DECIMAL(14,2),
  shipping_cost DECIMAL(12,2),
  supplier VARCHAR(100),
  warehouse VARCHAR(100),
  promised_days INT,
  actual_delivery_days INT,
  delivery_status VARCHAR(30),
  profit DECIMAL(14,2)
);

-- Import data/supply_chain_orders.csv into this table using MySQL Workbench Table Data Import Wizard.
