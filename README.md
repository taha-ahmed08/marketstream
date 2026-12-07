# MarketStream — Stock Market Intelligence Platform

An end-to-end cloud-based ELT pipeline for collecting,
processing, validating, and visualizing historical
stock market data.

## Project Overview

MarketStream retrieves historical stock market data
from the Twelve Data API across six major technology
companies, loads the data into Google BigQuery,
performs SQL transformations using dbt, and presents
financial insights through an interactive Tableau dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data ingestion and pipeline orchestration |
| Pandas | Data preparation |
| Twelve Data API | Stock market data extraction |
| Google BigQuery | Cloud data warehousing |
| SQL | Data transformation and financial calculations |
| dbt | Data modelling, transformation and testing |
| Tableau | Financial analytics and visualization |
| Git & GitHub | Version control |

## Architecture

```mermaid
flowchart TD
    A[Twelve Data API] --> B[Python and Pandas]
    B --> C[BigQuery - Raw Stock Prices]
    C --> D[dbt - Staging Model]
    D --> E[Data Quality Tests]
    E --> F[dbt - Financial Analytics Model]
    F --> G[Analytics Validation]
    G --> H[Tableau Dashboard]
```

## Supported Stocks

- AAPL - Apple
- AMZN - Amazon
- MSFT - Microsoft
- NVDA - Nvidia
- GOOGL - Alphabet
- TSLA - Tesla

## ELT Pipeline

### 1. Extraction

Python retrieves daily historical stock prices from
the Twelve Data REST API.

### 2. Loading

Pandas prepares incoming records for batch ingestion
into Google BigQuery.

The raw table uses date partitioning and stock symbol
clustering to support efficient analytical queries.

### 3. Transformation

dbt manages SQL transformations through two models:

- stg_stock_prices: Data cleaning, standardization,
  missing value handling, and deduplication.
- stock_analytics: Financial calculations and
  reporting-ready data.

### 4. Data Quality Testing

Automated dbt tests validate:

- Missing values
- Accepted stock symbols
- Duplicate stock records
- Positive and consistent stock prices
- Nonnegative trading volume
- Valid trading dates
- Record count consistency between models

## Financial Metrics

- Daily closing price
- Daily price change
- Daily percentage return
- Cumulative return
- 5-day moving average
- 7-day moving average
- 20-day moving average
- Average trading volume
- Volume spikes
- Daily price range

## Tableau Dashboard

The Tableau dashboard provides:

- Interactive stock filtering
- Financial KPI tracking
- Historical stock price analysis
- Moving average comparisons
- Daily return analysis
- Trading volume analysis
- Company performance comparisons
- Volatility comparisons

## Project Structure

```text
marketstream/
├── main.py
├── pipeline.py
├── requirements.txt
├── ingestion/
│   └── extract.py
├── processing/
│   └── transform.py
├── database/
│   └── load.py
├── dbt_marketstream/
│   ├── dbt_project.yml
│   ├── models/
│   │   ├── staging/
│   │   └── marts/
│   └── tests/
└── README.md
```

## Installation

Create and activate a Python virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Configure a Twelve Data API key in a local .env file:

```text
TWELVE_DATA_API_KEY=your_api_key
```

Configure Google Cloud Application Default Credentials,
create a BigQuery dataset and raw table, and configure
the dbt BigQuery profile.

Update the project and dataset identifiers in the
Python and dbt configuration files as needed.

## Pipeline Execution

With an active and correctly configured BigQuery
environment, the pipeline can be launched using:

```bash
python pipeline.py
```

The orchestration script runs Python ingestion followed
by dbt transformations and automated data quality tests.

## Results

- Successfully ingested 180 initial stock market records.
- Processed historical data across six technology companies.
- Verified 13 passing automated data quality tests.
- Migrated from a local MySQL ETL architecture to a
  cloud-based BigQuery and dbt ELT architecture.
- Successfully connected Tableau to BigQuery.

## Project Status

The cloud pipeline and Tableau integration were
implemented and tested successfully.

Google Cloud billing was subsequently closed to avoid
ongoing cloud usage. Live execution requires an active
BigQuery environment.

The centralized orchestration script was added during
local finalization and requires end-to-end cloud
execution testing.

## Dashboard Preview

![MarketStream Dashboard](dashboards/MarketStream.png)
