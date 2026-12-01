from ingestion.extract import get_stock_data
from processing.transform import transform_stock_data
from database.load import load_intraday_data


def main():

    stocks = [
        "AAPL",
        "AMZN",
        "MSFT",
        "NVDA",
        "GOOGL",
        "TSLA"
    ]

    for symbol in stocks:

        try:
            print("\nExtracting intraday data for", symbol)

            data = get_stock_data(symbol, "5min", 30)

            print("Transforming intraday data...")

            df = transform_stock_data(data)

            print("Loading intraday data...")

            load_intraday_data(df)

        except Exception as error:
            print("Failed to process", symbol, "-", error)

    print("\nIntraday pipeline finished!")


if __name__ == "__main__":
    main()