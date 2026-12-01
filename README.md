# MarketStream

## Overview

MarketStream is an end-to-end stock market data engineering and financial analytics platform that extracts, transforms, stores and visualizes financial data from the Twelve Data API.

## Features

- Automated stock market data extraction
- Historical and five-minute intraday data ingestion
- Data cleaning and transformation using Pandas
- Relational database design
- Duplicate prevention using SQL upserts
- Batch insertion and database transactions
- Advanced SQL analytics using window functions and CTEs
- Interactive Tableau dashboard with a live database connection

## Technology Stack

- Python
- Pandas
- MySQL / MariaDB
- SQL
- Tableau
- Twelve Data API
- Git and GitHub

## Architecture

Twelve Data API → Python → Pandas → MySQL → Tableau

## Financial Analytics

The platform tracks six companies: AAPL, AMZN, MSFT, NVDA, GOOGL and TSLA.

The dashboard provides:

- Historical stock prices
- 7-day and 20-day moving averages
- Daily percentage returns
- Cumulative returns
- Trading volume and volume spike detection
- Company performance rankings
- Stock volatility comparison
- Interactive KPI cards and company filtering

## Dashboard

![MarketStream Dashboard](dashboards/MarketStream.png)

## Setup

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Configure environment variables using `.env.example`.
5. Execute `database/schema.sql` to create the database.
6. Execute `database/analytics.sql` to create the analytics view.
7. Run `python main.py` for historical stock data.
8. Run `python intraday.py` for intraday stock data.
9. Open the Tableau workbook and configure the database connection.

## Security

API keys and database credentials are stored in environment variables and excluded from version control.

## Future Improvements

- Apache Kafka event streaming
- Apache NiFi automated ingestion
- Apache Spark distributed processing
- Apache Airflow workflow orchestration