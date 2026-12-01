import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TWELVE_DATA_API_KEY")


def get_stock_data(symbol, interval="1day", outputsize=30):

    if not API_KEY:
        raise ValueError("API key is missing")

    url = "https://api.twelvedata.com/time_series"

    params = {
        "symbol": symbol,
        "interval": interval,
        "outputsize": outputsize,
        "timezone": "UTC",
        "apikey": API_KEY
    }

    response = requests.get(url, params=params, timeout=30)

    if not response.ok:
        raise RuntimeError(
            "API request failed with status "
            + str(response.status_code)
        )

    data = response.json()

    if "values" not in data:
        raise ValueError(data.get("message", "No stock data received"))

    return data