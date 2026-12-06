-- Gold dimensional model for the RevOps / Innovatech case.
-- Sources: Bronze and validated Silver views registered by notebooks/02_duckdb_modeling.ipynb.
-- Rebuild is deterministic. This script does not modify Bronze or Silver.

BEGIN TRANSACTION;

-- Drop dependent facts before their dimensions so the script can be rerun safely.
DROP TABLE IF EXISTS gold.fact_targets;
DROP TABLE IF EXISTS gold.fact_pipeline_snapshot;
DROP TABLE IF EXISTS gold.fact_deals;
DROP TABLE IF EXISTS gold.dim_quarter;
DROP TABLE IF EXISTS gold.dim_deal;
DROP TABLE IF EXISTS gold.dim_owner;
DROP TABLE IF EXISTS gold.dim_date;

-- One row per calendar date. Date roles are reused by facts:
-- created date, reported close date, snapshot date and snapshot close-date observations.
CREATE TABLE gold.dim_date (
    date_key DATE PRIMARY KEY,
    calendar_year INTEGER NOT NULL,
    quarter_number INTEGER NOT NULL,
    quarter_label VARCHAR NOT NULL,
    month_number INTEGER NOT NULL,
    day_of_month INTEGER NOT NULL,
    day_of_week INTEGER NOT NULL,
    week_start_date DATE NOT NULL,
    is_weekend BOOLEAN NOT NULL
);

INSERT INTO gold.dim_date
WITH source_dates AS (
    SELECT TRY_CAST(created_date AS DATE) AS source_date FROM bronze.deals_meta
    UNION ALL
    SELECT TRY_CAST(close_date AS DATE) FROM bronze.deals_meta
    UNION ALL
    SELECT snapshot_date FROM silver.deals_snapshot_temporal
    UNION ALL
    SELECT close_date FROM silver.deals_snapshot_temporal
    UNION ALL
    SELECT close_date_raw FROM silver.deals_snapshot_temporal
    UNION ALL
    SELECT TRY_CAST(role_start_date AS DATE) FROM bronze.owners
    UNION ALL
    SELECT TRY_CAST(role_end_date AS DATE) FROM bronze.owners
),
date_bounds AS (
    SELECT MIN(source_date) AS min_date, MAX(source_date) AS max_date
    FROM source_dates
    WHERE source_date IS NOT NULL
)
SELECT
    CAST(calendar_date AS DATE) AS date_key,
    YEAR(calendar_date) AS calendar_year,
    QUARTER(calendar_date) AS quarter_number,
    STRFTIME(calendar_date, '%Y') || ' Q' || CAST(QUARTER(calendar_date) AS VARCHAR) AS quarter_label,
    MONTH(calendar_date) AS month_number,
    DAY(calendar_date) AS day_of_month,
    DAYOFWEEK(calendar_date) AS day_of_week,
    CAST(DATE_TRUNC('week', calendar_date) AS DATE) AS week_start_date,
    DAYOFWEEK(calendar_date) IN (0, 6) AS is_weekend
FROM date_bounds,
     GENERATE_SERIES(min_date, max_date, INTERVAL 1 DAY) AS generated(calendar_date);

-- One row per quarter represented in the target source.
-- Targets use a quarter grain, so they link to dim_quarter rather than an arbitrary day.
CREATE TABLE gold.dim_quarter (
    quarter_key VARCHAR PRIMARY KEY,
    calendar_year INTEGER NOT NULL,
    quarter_number INTEGER NOT NULL,
    quarter_start_date DATE NOT NULL,
    quarter_end_date DATE NOT NULL
);

INSERT INTO gold.dim_quarter
WITH parsed_quarters AS (
    SELECT DISTINCT
        quarter AS quarter_key,
        CAST(SUBSTR(quarter, 1, 4) AS INTEGER) AS calendar_year,
        CAST(REGEXP_EXTRACT(quarter, 'Q([1-4])', 1) AS INTEGER) AS quarter_number
    FROM bronze.targets
)
SELECT
    quarter_key,
    calendar_year,
    quarter_number,
    MAKE_DATE(calendar_year, ((quarter_number - 1) * 3) + 1, 1) AS quarter_start_date,
    CAST(
        MAKE_DATE(calendar_year, ((quarter_number - 1) * 3) + 1, 1)
        + INTERVAL 3 MONTH - INTERVAL 1 DAY
        AS DATE
    ) AS quarter_end_date
FROM parsed_quarters;

-- One row per owner. No SCD2 versions are fabricated because no reliable owner-change history exists.
-- Email is intentionally excluded because it is not required for the analytical questions.
CREATE TABLE gold.dim_owner (
    owner_id VARCHAR PRIMARY KEY,
    owner_name VARCHAR NOT NULL,
    role VARCHAR,
    manager_name VARCHAR,
    segment VARCHAR,
    role_start_date DATE,
    role_end_date DATE
);

INSERT INTO gold.dim_owner
SELECT
    owner_id,
    name AS owner_name,
    role,
    manager AS manager_name,
    segment,
    TRY_CAST(role_start_date AS DATE) AS role_start_date,
    TRY_CAST(role_end_date AS DATE) AS role_end_date
FROM bronze.owners;

-- One row per opportunity. Only descriptive attributes live here.
-- Stage, forecast category, dates and amount remain in the corresponding facts.
CREATE TABLE gold.dim_deal (
    deal_id VARCHAR PRIMARY KEY,
    record_type VARCHAR,
    deal_type VARCHAR,
    deal_order_type VARCHAR,
    account_industry VARCHAR,
    account_region VARCHAR,
    account_size VARCHAR,
    deal_source VARCHAR
);

INSERT INTO gold.dim_deal
SELECT
    deal_id,
    record_type,
    deal_type,
    deal_order_type,
    account_industry,
    account_region,
    account_size,
    deal_source
FROM bronze.deals_meta;

-- One row per opportunity in the metadata extract.
-- deal_amount_reported is not assumed to be realized bookings.
-- reported_close_date_key is not assumed to be an actual close date.
CREATE TABLE gold.fact_deals (
    deal_id VARCHAR PRIMARY KEY REFERENCES gold.dim_deal(deal_id),
    owner_id VARCHAR NOT NULL REFERENCES gold.dim_owner(owner_id),
    created_date_key DATE REFERENCES gold.dim_date(date_key),
    reported_close_date_key DATE REFERENCES gold.dim_date(date_key),
    stage_as_recorded VARCHAR,
    forecast_category_as_recorded VARCHAR,
    deal_amount_reported DECIMAL(18, 2),
    snapshot_count BIGINT NOT NULL,
    first_snapshot_date_key DATE REFERENCES gold.dim_date(date_key),
    last_snapshot_date_key DATE REFERENCES gold.dim_date(date_key),
    has_snapshot BOOLEAN NOT NULL,
    created_after_snapshot_cutoff BOOLEAN,
    dq_stage_differs_from_meta BOOLEAN,
    dq_forecast_differs_from_meta BOOLEAN,
    dq_open_history_ends_before_cutoff BOOLEAN
);

INSERT INTO gold.fact_deals
SELECT
    d.deal_id,
    d.owner_id,
    TRY_CAST(d.created_date AS DATE) AS created_date_key,
    TRY_CAST(d.close_date AS DATE) AS reported_close_date_key,
    d.deal_stage AS stage_as_recorded,
    d.forecast_category AS forecast_category_as_recorded,
    TRY_CAST(d.deal_amount AS DECIMAL(18, 2)) AS deal_amount_reported,
    COALESCE(f.snapshot_count, 0) AS snapshot_count,
    f.first_snapshot_date AS first_snapshot_date_key,
    f.last_snapshot_date AS last_snapshot_date_key,
    CAST(COALESCE(f.has_snapshot, 0) AS BOOLEAN) AS has_snapshot,
    CAST(f.created_after_snapshot_cutoff AS BOOLEAN) AS created_after_snapshot_cutoff,
    CAST(f.dq_stage_differs_from_meta AS BOOLEAN) AS dq_stage_differs_from_meta,
    CAST(f.dq_forecast_differs_from_meta AS BOOLEAN) AS dq_forecast_differs_from_meta,
    CAST(f.dq_open_history_ends_before_cutoff AS BOOLEAN) AS dq_open_history_ends_before_cutoff
FROM bronze.deals_meta d
LEFT JOIN silver.deals_meta_quality_flags f USING (deal_id);

-- One row per opportunity per observed snapshot date.
-- Snapshots are periodic observations, not exact stage-change events.
-- Amount is semi-additive: aggregate across opportunities for one snapshot date,
-- but do not sum the same opportunity across multiple snapshot dates.
CREATE TABLE gold.fact_pipeline_snapshot (
    deal_id VARCHAR NOT NULL REFERENCES gold.dim_deal(deal_id),
    snapshot_date_key DATE NOT NULL REFERENCES gold.dim_date(date_key),
    owner_id VARCHAR NOT NULL REFERENCES gold.dim_owner(owner_id),
    stage_as_observed VARCHAR,
    forecast_category_as_observed VARCHAR,
    deal_amount_observed DECIMAL(18, 2),
    normalized_close_date_key DATE REFERENCES gold.dim_date(date_key),
    source_close_date_key DATE REFERENCES gold.dim_date(date_key),
    dq_close_before_creation BOOLEAN,
    dq_before_role_start BOOLEAN,
    dq_after_role_end BOOLEAN,
    dq_outside_role_period BOOLEAN,
    dq_amount_change_after_closed BOOLEAN,
    dq_open_overdue_raw BOOLEAN,
    dq_closed_future_close_raw BOOLEAN,
    eligible_slippage_dates BOOLEAN,
    eligible_slippage BOOLEAN,
    PRIMARY KEY (deal_id, snapshot_date_key)
);

INSERT INTO gold.fact_pipeline_snapshot
SELECT
    s.deal_id,
    s.snapshot_date AS snapshot_date_key,
    s.owner_id,
    s.stage AS stage_as_observed,
    s.forecast_category AS forecast_category_as_observed,
    TRY_CAST(s.amount AS DECIMAL(18, 2)) AS deal_amount_observed,
    s.close_date AS normalized_close_date_key,
    s.close_date_raw AS source_close_date_key,
    s.dq_close_before_creation,
    CAST(q.dq_before_role_start AS BOOLEAN),
    CAST(q.dq_after_role_end AS BOOLEAN),
    CAST(q.dq_outside_role_period AS BOOLEAN),
    CAST(q.dq_amount_change_after_closed AS BOOLEAN),
    CAST(q.dq_open_overdue_raw AS BOOLEAN),
    CAST(q.dq_closed_future_close_raw AS BOOLEAN),
    CAST(q.eligible_slippage_dates AS BOOLEAN),
    CAST(q.eligible_slippage AS BOOLEAN)
FROM silver.deals_snapshot_temporal s
LEFT JOIN silver.deals_snapshot_quality_flags q
    USING (deal_id, snapshot_date);

-- One row per owner per quarter. Segment is retained from the target source
-- as a period-specific fact attribute; it is not part of the natural key.
-- The official eligibility flag is preserved and must gate target-attainment KPIs.
CREATE TABLE gold.fact_targets (
    quarter_key VARCHAR NOT NULL REFERENCES gold.dim_quarter(quarter_key),
    owner_id VARCHAR NOT NULL REFERENCES gold.dim_owner(owner_id),
    segment VARCHAR,
    target_amount DECIMAL(18, 2),
    role_coverage VARCHAR,
    dq_target_outside_role BOOLEAN,
    dq_target_partial_role BOOLEAN,
    eligible_official_target BOOLEAN NOT NULL,
    PRIMARY KEY (quarter_key, owner_id)
);

INSERT INTO gold.fact_targets
SELECT
    t.quarter AS quarter_key,
    t.owner_id,
    t.segment,
    TRY_CAST(t.target_amount AS DECIMAL(18, 2)) AS target_amount,
    q.role_coverage,
    CAST(q.dq_target_outside_role AS BOOLEAN),
    CAST(q.dq_target_partial_role AS BOOLEAN),
    CAST(q.eligible_official_target AS BOOLEAN)
FROM bronze.targets t
LEFT JOIN silver.targets_quality_flags q
    USING (quarter, owner_id);

COMMIT;
