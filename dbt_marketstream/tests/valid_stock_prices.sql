SELECT *
FROM {{ ref('stg_stock_prices') }}
WHERE open_price <= 0
    OR high_price <= 0
    OR low_price <= 0
    OR close_price <= 0
    OR high_price < low_price
    OR open_price > high_price
    OR open_price < low_price
    OR close_price > high_price
    OR close_price < low_price
