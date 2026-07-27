-- ==========================================================
-- Dimension: locations
-- ==========================================================
SET search_path TO retail;

CREATE TABLE dim_location (
    location_key   VARCHAR(10) PRIMARY KEY,
    region         VARCHAR(50),
    state          VARCHAR(50),
    city           VARCHAR(50)
);