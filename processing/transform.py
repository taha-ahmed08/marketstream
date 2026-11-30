import pandas as pd


def transform_stock_data(data):

    df = pd.DataFrame(data["values"])

    df["symbol"] = data["meta"]["symbol"]
    df["currency"] = data["meta"]["currency"]
    df["exchange"] = data["meta"]["exchange"]

    df = df.rename(columns={"datetime": "date"})

    df["date"] = pd.to_datetime(df["date"])

    price_columns = ["open", "high", "low", "close"]

    for column in price_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df["volume"] = pd.to_numeric(df["volume"], errors="coerce")

    df = df.dropna()

    df["volume"] = df["volume"].astype("int64")

    df = df.drop_duplicates(subset=["symbol", "date"])

    df = df.sort_values("date")

    df = df.reset_index(drop=True)

    return df