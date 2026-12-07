WITH staging AS (

    SELECT COUNT(*) AS total_records
    FROM {{ ref('stg_stock_prices') }}

),

analytics AS (

    SELECT COUNT(*) AS total_records
    FROM {{ ref('stock_analytics') }}

)

SELECT
    staging.total_records AS staging_count,
    analytics.total_records AS analytics_count
FROM staging
CROSS JOIN analytics
WHERE staging.total_records != analytics.total_records
