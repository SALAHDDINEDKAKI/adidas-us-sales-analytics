-- ==========================================================
-- Dimension: retailers
-- ==========================================================
SET search_path TO retail;

CREATE TABLE dim_retailer (
    retailer_id    VARCHAR(20) PRIMARY KEY,
    retailer_name  VARCHAR(100)
);