USE marketstream;

CREATE OR REPLACE VIEW stock_analytics AS

WITH price_history AS (
    SELECT
        s.symbol,
        s.company_name,
        s.currency,
        p.stock_id,
        p.trade_date,
        p.open_price,
        p.high_price,
        p.low_price,
        p.close_price,
        p.volume,

        LAG(p.close_price) OVER (
            PARTITION BY p.stock_id
            ORDER BY p.trade_date
        ) AS previous_close,

        FIRST_VALUE(p.close_price) OVER (
            PARTITION BY p.stock_id
            ORDER BY p.trade_date
        ) AS first_close

    FROM stocks s

    JOIN stock_prices p
        ON s.stock_id = p.stock_id
),

daily_metrics AS (
    SELECT
        *,

        (close_price - previous_close)
        / NULLIF(previous_close, 0) * 100
        AS daily_return

    FROM price_history
),

rolling_metrics AS (
    SELECT
        *,

        AVG(close_price) OVER (
            PARTITION BY stock_id
            ORDER BY trade_date
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ) AS avg_7,

        AVG(close_price) OVER (
            PARTITION BY stock_id
            ORDER BY trade_date
            ROWS BETWEEN 19 PRECEDING AND CURRENT ROW
        ) AS avg_20,

        AVG(volume) OVER (
            PARTITION BY stock_id
            ORDER BY trade_date
            ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING
        ) AS avg_volume_7,

        COUNT(*) OVER (
            PARTITION BY stock_id
            ORDER BY trade_date
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ) AS trading_days

    FROM daily_metrics
)

SELECT
    symbol,
    company_name,
    currency,
    trade_date,
    open_price,
    high_price,
    low_price,
    close_price,
    volume,
    previous_close,

    ROUND(daily_return, 4) AS daily_return_pct,

    CASE WHEN trading_days >= 7
        THEN ROUND(avg_7, 4)
    END AS moving_avg_7,

    CASE WHEN trading_days >= 20
        THEN ROUND(avg_20, 4)
    END AS moving_avg_20,

    ROUND(high_price - low_price, 4)
        AS daily_price_range,

    ROUND(
        (close_price - first_close)
        / NULLIF(first_close, 0) * 100,
        4
    ) AS cumulative_return_pct,

    CASE WHEN trading_days >= 8
        THEN ROUND(avg_volume_7, 0)
    END AS average_volume_7,

    CASE
        WHEN trading_days < 8 THEN NULL
        WHEN volume > avg_volume_7 * 1.5 THEN 1
        ELSE 0
    END AS volume_spike

FROM rolling_metrics;