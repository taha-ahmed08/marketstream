import pandas as pd


def transform_stock_data(data):

    df = pd.DataFrame(data["values"])

    df["symbol"] = data["meta"]["symbol"]
    df["currency"] = data["meta"]["currency"]
    df["exchange"] = data["meta"]["exchange"]

    interval = data["meta"]["interval"]

    if interval == "1day":
        date_column = "date"
    else:
        date_column = "trade_time"

    df = df.rename(columns={"datetime": date_column})

    df[date_column] = pd.to_datetime(
        df[date_column],
        errors="coerce"
    )

    price_columns = ["open", "high", "low", "close"]

    for column in price_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    df["volume"] = pd.to_numeric(
        df["volume"],
        errors="coerce"
    )

    df = df.dropna()

    df["volume"] = df["volume"].astype("int64")

    df = df.drop_duplicates(
        subset=["symbol", date_column]
    )

    df = df.sort_values(date_column)

    df = df.reset_index(drop=True)

    return df