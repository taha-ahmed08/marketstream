SELECT *
FROM {{ ref('stg_stock_prices') }}
WHERE trade_date > CURRENT_DATE('UTC')
