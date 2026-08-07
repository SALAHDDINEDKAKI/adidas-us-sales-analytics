-- sql/schema/create_sales_table.sql
CREATE TABLE sales (
    retailer TEXT,
    retailer_id INTEGER,
    invoice_date DATE,
    region TEXT,
    state TEXT,
    city TEXT,
    product TEXT,
    price_per_unit NUMERIC,
    units_sold INTEGER,
    total_sales NUMERIC,
    operating_profit NUMERIC,
    operating_margin NUMERIC,
    sales_method TEXT
);