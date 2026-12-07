import pandas as pd


def prepare_stock_data(data, company_name):

    df = pd.DataFrame(data["values"])

    df["symbol"] = data["meta"]["symbol"]
    df["company_name"] = company_name
    df["currency"] = data["meta"]["currency"]
    df["exchange"] = data["meta"]["exchange"]

    df = df.rename(columns={
        "datetime": "trade_date",
        "open": "open_price",
        "high": "high_price",
        "low": "low_price",
        "close": "close_price"
    })

    df["trade_date"] = pd.to_datetime(
        df["trade_date"],
        errors="coerce"
    ).dt.date

    price_columns = [
        "open_price",
        "high_price",
        "low_price",
        "close_price"
    ]

    for column in price_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        ).astype("float64")

    df["volume"] = pd.to_numeric(
        df["volume"],
        errors="coerce"
    ).astype("Int64")

    df["ingested_at"] = pd.Timestamp.now(tz="UTC")

    return df