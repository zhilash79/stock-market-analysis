# Financial Data Comparison — StockMarketProject

## Purpose
Compare candidate financial data providers across consistent categories—data types, coverage, update frequency, and licensing/usage terms—to evaluate their suitability for historical stock OHLCV analysis in **StockMarketProject**.

## Comparison Table

| Provider | Data Types | Coverage | Update Frequency | Licensing |
| :--- | :--- | :--- | :--- | :--- |
| **Yahoo Finance (`yfinance`)** | Historical OHLCV, dividends, splits, and market/ticker data via Python wrapper | Multi-year historical windows and symbols supported by Yahoo Finance endpoints (subject to upstream availability/windows) | End-of-day daily bars and supported intervals; depends on upstream Yahoo Finance responses | `yfinance` library is Apache-2.0 licensed; data access is unofficial and intended for personal research/educational use subject to Yahoo's terms |
| **Alpha Vantage** | Time-series data (such as daily series), technical indicators, and financial endpoints via REST API | Equities and tickers supported by the selected endpoint and subscription tier (some series/adjusted endpoints depend on plan tier) | Daily/intraday series depending on endpoint; free keys are limited to 25 requests/day | Free tier provides a personal API key for non-commercial/learning use with strict daily/per-minute quotas; commercial/expanded endpoints require paid plans |
| **Finnhub** | Market quotes, news, and financial endpoints via REST and WebSocket APIs | Covered markets, symbols, and endpoints depend on plan tier and subscription access | Near-real-time / streaming updates subject to plan limits (30 calls/sec cap and `429` on limit exceeded) | Governed by Finnhub API terms and tier-specific rate/endpoint allowances; verify commercial and redistribution terms on Finnhub's official site |
| **FRED** | Economic and financial time-series observations, releases, and metadata via REST API | Macroeconomic and financial series cataloged by FRED/ALFRED (series- and release-dependent) | Series- and release-dependent (daily, monthly, quarterly, or vintage updates) | Governed by St. Louis Fed / FRED terms of use and API key requirements; verify specific series terms before redistribution |

## Preliminary Findings
- **Direct OHLCV Fit:** `yfinance` and Alpha Vantage directly align with daily equity OHLCV workflows in Python, whereas FRED provides macroeconomic context rather than stock OHLCV series.
- **Quota & Stability Trade-Offs:** Alpha Vantage enforces a tight free daily quota (25 requests/day), making bulk multi-ticker downloads impractical on a free key, while `yfinance` avoids a fixed daily API key cap but relies on an unofficial wrapper over public Yahoo endpoints.
- **Unmeasured Claims Notice:** Live uptime, exact historical depth per ticker, and cross-source numerical agreement must be verified through controlled runs and data checks rather than assumed without testing.

## Conclusion
**Yahoo Finance (`yfinance`)** is well suited as the primary historical OHLCV retrieval path for **StockMarketProject**, paired with **Alpha Vantage** for targeted validation within daily quota limits, while **Finnhub** and **FRED** remain optional future additions.

## References
- [yfinance on PyPI](https://pypi.org/project/yfinance/)
- [Alpha Vantage](https://www.alphavantage.co/)
- [Finnhub API Documentation](https://finnhub.io/docs/api)
- [FRED API Documentation](https://fred.stlouisfed.org/docs/api/fred/)