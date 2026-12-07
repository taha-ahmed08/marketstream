{{ config(materialized='table') }}

WITH stock_prices AS (

    SELECT *
    FROM {{ ref('stg_stock_prices') }}

),

financial_metrics AS (

    SELECT
        *,

        LAG(close_price) OVER (
            PARTITION BY symbol
            ORDER BY trade_date
        ) AS previous_close,

        AVG(close_price) OVER (
            PARTITION BY symbol
            ORDER BY trade_date
            ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
        ) AS moving_avg_5d,

        AVG(close_price) OVER (
            PARTITION BY symbol
            ORDER BY trade_date
            ROWS BETWEEN 19 PRECEDING AND CURRENT ROW
        ) AS moving_avg_20d

    FROM stock_prices

)

SELECT
    *,

    close_price - previous_close AS price_change,

    SAFE_DIVIDE(
        close_price - previous_close,
        previous_close
    ) * 100 AS daily_return,

    high_price - low_price AS daily_price_range

FROM financial_metrics
