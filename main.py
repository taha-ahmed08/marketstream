import time
from ingestion.extract import get_stock_data
from processing.transform import transform_stock_data
from database.load import load_stock_data


def main():

    stocks = {
        "AAPL": "Apple",
        "AMZN": "Amazon",
        "MSFT": "Microsoft",
        "NVDA": "Nvidia",
        "GOOGL": "Alphabet",
        "TSLA": "Tesla"
    }

    for symbol, company_name in stocks.items():

        try:
            print("\nExtracting data for", symbol)
            data = get_stock_data(symbol)

            print("Transforming data...")
            df = transform_stock_data(data)

            print("Loading data into MySQL...")
            load_stock_data(df, company_name)

        except Exception as error:
            print("Failed to process", symbol, "-", error)

    print("\nETL pipeline finished!")


if __name__ == "__main__":

    try:
        while True:
            main()

            print("\nWaiting 5 minutes before next update...")
            time.sleep(300)

    except KeyboardInterrupt:
        print("\nETL pipeline stopped.")