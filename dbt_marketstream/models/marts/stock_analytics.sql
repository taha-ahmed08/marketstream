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

        FIRST_VALUE(close_price) OVER (
            PARTITION BY symbol
            ORDER BY trade_date
        ) AS first_close,

        AVG(close_price) OVER (
            PARTITION BY symbol
            ORDER BY trade_date
            ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
        ) AS moving_avg_5d,

        AVG(close_price) OVER (
            PARTITION BY symbol
            ORDER BY trade_date
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ) AS moving_avg_7,

        AVG(close_price) OVER (
            PARTITION BY symbol
            ORDER BY trade_date
            ROWS BETWEEN 19 PRECEDING AND CURRENT ROW
        ) AS moving_avg_20,

        AVG(volume) OVER (
            PARTITION BY symbol
            ORDER BY trade_date
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ) AS average_volume_7

    FROM stock_prices

)

SELECT
    *,

    moving_avg_20 AS moving_avg_20d,

    close_price - previous_close AS price_change,

    SAFE_DIVIDE(
        close_price - previous_close,
        previous_close
    ) * 100 AS daily_return,

    SAFE_DIVIDE(
        close_price - previous_close,
        previous_close
    ) AS daily_return_pct,

    SAFE_DIVIDE(
        close_price - first_close,
        first_close
    ) AS cumulative_return_pct,

    SAFE_DIVIDE(
        volume,
        average_volume_7
    ) AS volume_spike,

    high_price - low_price AS daily_price_range

FROM financial_metrics
