-- ==========================================================
-- View: fully denormalized sales detail (one row per transaction)
-- ==========================================================
SET search_path TO retail;

CREATE OR REPLACE VIEW vw_sales_detail AS
SELECT
    f.sale_id,
    d.full_date,
    d.year,
    d.quarter,
    d.month_name,
    d.year_month,
    f.retailer_name,
    p.product_name,
    l.region,
    l.state,
    l.city,
    f.sales_method,
    f.price_per_unit,
    f.units_sold,
    f.total_sales,
    f.operating_profit,
    f.operating_margin
FROM fact_sales f
JOIN dim_date d     ON f.date_key = d.date_key
JOIN dim_product p  ON f.product_key = p.product_key
JOIN dim_location l ON f.location_key = l.location_key;