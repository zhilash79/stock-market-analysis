# StockMarketProject — Selected Tickers (Week 1, Day 5)

## Purpose
Define five publicly traded U.S. companies for retrieving daily historical market data via Yahoo Finance (`yfinance`), saving one CSV dataset per ticker, and inspecting data completeness and consistency using `pandas`.

## Selected Tickers
| Ticker | Company Name | Stock Exchange |
| :--- | :--- | :--- |
| AAPL | Apple Inc. | NASDAQ |
| MSFT | Microsoft Corporation | NASDAQ |
| NVDA | NVIDIA Corporation | NASDAQ |
| AMZN | Amazon.com, Inc. | NASDAQ |
| GOOGL | Alphabet Inc. | NASDAQ |

## Selection Rationale
- **Public Listing & Active Trading:** All five companies are established, publicly listed U.S. equities with high daily trading liquidity.
- **Historical Data Availability & Programmatic Access:** Daily historical market series are accessible via Python using `yfinance`.
- **Quality & Consistency Comparison:** Comparing five liquid large-cap stocks across a shared period enables consistent schema, missing-value, date-gap, and OHLCV sanity checks.

## Collection Scope, Schema & Output Files
- **Period & Frequency:** Approximately one year of daily (`1d`) historical data (`period="1y"`, `auto_adjust=False`).
- **Required Columns:** `Date`, `Open`, `High`, `Low`, `Close`, `Volume` (`Date` formatted as `YYYY-MM-DD`, saved without an extra row-index column).
- **Output Paths:** Individual CSV files saved in `data/raw/` named `<TICKER>.csv` (`AAPL.csv`, `MSFT.csv`, `NVDA.csv`, `AMZN.csv`, `GOOGL.csv`), while retaining `data/raw/aapl_sample.csv`.