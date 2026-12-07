SELECT
    symbol,
    trade_date,
    COUNT(*) AS record_count
FROM {{ ref('stg_stock_prices') }}
GROUP BY symbol, trade_date
HAVING COUNT(*) > 1
