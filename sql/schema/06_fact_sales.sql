-- ==========================================================
-- Fact: sales
-- ==========================================================
SET search_path TO retail;

CREATE TABLE fact_sales (
    sale_id               VARCHAR(10) PRIMARY KEY,
    date_key              INTEGER REFERENCES dim_date(date_key),
    retailer_name         VARCHAR(100) REFERENCES dim_retailer(retailer_name),
    product_key           VARCHAR(10) REFERENCES dim_product(product_key),
    location_key          VARCHAR(10) REFERENCES dim_location(location_key),
    sales_method          VARCHAR(20),
    price_per_unit        NUMERIC(10,2),
    units_sold            INTEGER,
    total_sales            NUMERIC(12,2),
    operating_profit       NUMERIC(12,2),
    operating_margin       NUMERIC(6,4),
    total_sales_mismatch   BOOLEAN
);