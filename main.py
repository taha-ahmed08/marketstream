from ingestion.extract import get_stock_data
from processing.transform import prepare_stock_data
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

    successful = 0
    failed = 0

    for symbol, company_name in stocks.items():

        try:

            print("\nExtracting data for", symbol)
            data = get_stock_data(symbol)

            print("Preparing data for ingestion...")
            df = prepare_stock_data(data, company_name)

            print("Loading data into BigQuery...")
            load_stock_data(df)

            successful += 1

        except Exception as error:

            print("Failed to process", symbol, "-", error)

            failed += 1

    print("\nIngestion pipeline finished!")
    print("Successful:", successful)
    print("Failed:", failed)


if __name__ == "__main__":

    main()