from google.cloud import bigquery


PROJECT_ID = "marketstream-517021"

TABLE_ID = (
    "marketstream-517021.marketstream.raw_stock_prices"
)


def get_connection():

    return bigquery.Client(project=PROJECT_ID)


def load_stock_data(df):

    if df.empty:
        raise ValueError("No stock data to load")

    client = get_connection()

    job_config = bigquery.LoadJobConfig(
        write_disposition=bigquery.WriteDisposition.WRITE_APPEND
    )

    job = client.load_table_from_dataframe(
        df,
        TABLE_ID,
        job_config=job_config
    )

    job.result()

    print(
        df["symbol"].iloc[0],
        "- Loaded",
        job.output_rows,
        "records into BigQuery"
    )