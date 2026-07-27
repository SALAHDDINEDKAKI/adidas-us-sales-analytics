-- ==========================================================
-- Dimension: date
-- ==========================================================
SET search_path TO retail;

CREATE TABLE dim_date (
    date_key      INTEGER PRIMARY KEY,
    full_date     DATE,
    day           SMALLINT,
    month         SMALLINT,
    month_name    VARCHAR(10),
    quarter       SMALLINT,
    year          SMALLINT,
    day_of_week   VARCHAR(10),
    is_weekend    BOOLEAN,
    year_month    VARCHAR(7)
);