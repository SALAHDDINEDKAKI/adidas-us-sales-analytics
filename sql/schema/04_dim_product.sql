-- ==========================================================
-- Dimension: products
-- ==========================================================
SET search_path TO retail;

CREATE TABLE dim_product (
    product_key    VARCHAR(10) PRIMARY KEY,
    product_name   VARCHAR(150)
);