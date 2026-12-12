# Financial Data Providers — StockMarketProject

## Purpose
Identify and document candidate financial data providers to support historical equity OHLCV data collection, validation, and downstream analysis in Python for **StockMarketProject**.

## Candidate Providers

### 1. Yahoo Finance (`yfinance` Python Library)
- **Website & Documentation:** [yfinance on PyPI](https://pypi.org/project/yfinance/)
- **Information Offered:** Historical daily, weekly, and monthly equity OHLCV series, corporate actions (dividends and splits), and ticker/market data returned directly as `pandas` DataFrames without requiring an API key.
- **Role Category:** Primary historical OHLCV stock data source.
- **Reason & Specific Purpose:** Selected for fast multi-year historical equity retrieval in Python (`scripts/fetch_aapl_yfinance.py`) to build raw local datasets such as `data/raw/aapl_sample.csv` for exploratory analysis and modeling.

### 2. Alpha Vantage
- **Website & Documentation:** [Alpha Vantage](https://www.alphavantage.co/)
- **Information Offered:** REST API endpoints for equity time series (such as daily series), technical indicators, and fundamental/reference datasets authenticated with a free or paid API key.
- **Role Category:** Secondary / cross-validation OHLCV stock data source.
- **Reason & Specific Purpose:** Already tested in `scripts/fetch_aapl_alpha.py`; useful for spot-checking price series and schema consistency against `yfinance` within the free tier's strict daily request quota.

### 3. Finnhub
- **Website & Documentation:** [Finnhub API Documentation](https://finnhub.io/docs/api)
- **Information Offered:** REST and WebSocket endpoints covering market quotes, company news, and financial data, with documented rate limits and HTTP `429` throttling responses.
- **Role Category:** Supplementary market/news data source (deferred for historical batch OHLCV).
- **Reason & Specific Purpose:** Considered as a supplementary source for near-real-time quotes or company news if future project phases expand beyond end-of-day historical OHLCV analysis.

### 4. FRED (Federal Reserve Economic Data)
- **Website & Documentation:** [FRED API Documentation](https://fred.stlouisfed.org/docs/api/fred/)
- **Information Offered:** Macroeconomic and financial time-series observations, releases, and vintage data via REST API and web tools.
- **Role Category:** Complementary macroeconomic context source (not a direct equity OHLCV provider).
- **Reason & Specific Purpose:** Potential future complement (e.g., interest rates or macro indicators) to contextualize equity performance rather than supply stock OHLCV bars.

## Conclusion
For historical stock OHLCV collection in **StockMarketProject**, **Yahoo Finance (`yfinance`)** and **Alpha Vantage** directly fit the equity workflow, while **Finnhub** and **FRED** represent potential supplementary or macroeconomic context sources rather than primary historical OHLCV engines.