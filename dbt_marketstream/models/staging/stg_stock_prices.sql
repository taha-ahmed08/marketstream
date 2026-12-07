{{ config(materialized='view') }}

WITH source_data AS (

    SELECT *
    FROM {{ source('marketstream', 'raw_stock_prices') }}

),

cleaned AS (

    SELECT
        UPPER(TRIM(symbol)) AS symbol,
        TRIM(company_name) AS company_name,
        currency,
        exchange,
        trade_date,
        open_price,
        high_price,
        low_price,
        close_price,
        volume,
        ingested_at

    FROM source_data

    WHERE symbol IS NOT NULL
        AND trade_date IS NOT NULL
        AND open_price IS NOT NULL
        AND high_price IS NOT NULL
        AND low_price IS NOT NULL
        AND close_price IS NOT NULL
        AND volume IS NOT NULL
        AND TRIM(symbol) != ''

),

deduplicated AS (

    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY symbol, trade_date
            ORDER BY ingested_at DESC
        ) AS row_num

    FROM cleaned

)

SELECT * EXCEPT(row_num)
FROM deduplicated
WHERE row_num = 1
