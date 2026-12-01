CREATE DATABASE IF NOT EXISTS marketstream;

USE marketstream;

CREATE TABLE IF NOT EXISTS stocks (
    stock_id INT AUTO_INCREMENT PRIMARY KEY,
    symbol VARCHAR(10) NOT NULL UNIQUE,
    company_name VARCHAR(100),
    currency VARCHAR(10),
    exchange VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS stock_prices (
    price_id INT AUTO_INCREMENT PRIMARY KEY,
    stock_id INT NOT NULL,
    trade_date DATE NOT NULL,
    open_price DECIMAL(15, 6) NOT NULL,
    high_price DECIMAL(15, 6) NOT NULL,
    low_price DECIMAL(15, 6) NOT NULL,
    close_price DECIMAL(15, 6) NOT NULL,
    volume BIGINT NOT NULL,

    FOREIGN KEY (stock_id) REFERENCES stocks(stock_id),

    UNIQUE (stock_id, trade_date)
);

CREATE TABLE IF NOT EXISTS stock_intraday (
    intraday_id INT AUTO_INCREMENT PRIMARY KEY,
    stock_id INT NOT NULL,
    trade_time DATETIME NOT NULL,
    open_price DECIMAL(15, 6) NOT NULL,
    high_price DECIMAL(15, 6) NOT NULL,
    low_price DECIMAL(15, 6) NOT NULL,
    close_price DECIMAL(15, 6) NOT NULL,
    volume BIGINT NOT NULL,

    FOREIGN KEY (stock_id) REFERENCES stocks(stock_id),

    UNIQUE (stock_id, trade_time)
);