-- ==========================================================
-- Indexes
-- ==========================================================
SET search_path TO retail;

CREATE INDEX idx_fact_sales_date     ON fact_sales(date_key);
CREATE INDEX idx_fact_sales_retailer ON fact_sales(retailer_id);
CREATE INDEX idx_fact_sales_product  ON fact_sales(product_key);
CREATE INDEX idx_fact_sales_location ON fact_sales(location_key);