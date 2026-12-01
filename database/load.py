import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def get_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


def load_stock_data(df, company_name):

    if df.empty:
        raise ValueError("No stock data to load")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        symbol = df["symbol"].iloc[0]
        currency = df["currency"].iloc[0]
        exchange = df["exchange"].iloc[0]

        stock_query = """
            INSERT INTO stocks
                (symbol, company_name, currency, exchange)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                company_name = VALUES(company_name),
                currency = VALUES(currency),
                exchange = VALUES(exchange)
        """

        cursor.execute(
            stock_query,
            (symbol, company_name, currency, exchange)
        )

        cursor.execute(
            "SELECT stock_id FROM stocks WHERE symbol = %s",
            (symbol,)
        )

        stock_id = cursor.fetchone()[0]

        price_query = """
            INSERT INTO stock_prices
                (stock_id, trade_date, open_price, high_price,
                 low_price, close_price, volume)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                open_price = VALUES(open_price),
                high_price = VALUES(high_price),
                low_price = VALUES(low_price),
                close_price = VALUES(close_price),
                volume = VALUES(volume)
        """

        records = []

        for index, row in df.iterrows():
            records.append((
                stock_id,
                row["date"].date(),
                float(row["open"]),
                float(row["high"]),
                float(row["low"]),
                float(row["close"]),
                int(row["volume"])
            ))

        cursor.executemany(price_query, records)

        connection.commit()

        print(symbol, "- Processed", len(records), "records")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def load_intraday_data(df):

    if df.empty:
        raise ValueError("No intraday data to load")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        symbol = df["symbol"].iloc[0]

        cursor.execute(
            "SELECT stock_id FROM stocks WHERE symbol = %s",
            (symbol,)
        )

        result = cursor.fetchone()

        if result is None:
            raise ValueError("Stock does not exist: " + symbol)

        stock_id = result[0]

        query = """
            INSERT INTO stock_intraday
                (stock_id, trade_time, open_price,
                 high_price, low_price, close_price, volume)

            VALUES (%s, %s, %s, %s, %s, %s, %s)

            ON DUPLICATE KEY UPDATE
                open_price = VALUES(open_price),
                high_price = VALUES(high_price),
                low_price = VALUES(low_price),
                close_price = VALUES(close_price),
                volume = VALUES(volume)
        """

        records = []

        for index, row in df.iterrows():

            records.append((
                stock_id,
                row["trade_time"].to_pydatetime(),
                float(row["open"]),
                float(row["high"]),
                float(row["low"]),
                float(row["close"]),
                int(row["volume"])
            ))

        cursor.executemany(query, records)

        connection.commit()

        print(symbol, "- Processed", len(records), "intraday records")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()