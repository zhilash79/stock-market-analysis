# AI Data Source Evaluation — StockMarketProject

- **Project Name:** StockMarketProject
- **AI Tool Used:** Gemini
- **Evaluation Date:** 2026-12-12
- **Purpose:** Critically evaluate candidate financial data providers against project requirements for historical stock OHLCV collection in Python and establish a justified source selection.

## Actual Prompt Used
> Evaluate four candidate financial data providers—Yahoo Finance (`yfinance`), Alpha Vantage, Finnhub, and FRED—for `StockMarketProject`, a Python-based project collecting historical daily equity OHLCV data (with existing AAPL scripts using `yfinance` and Alpha Vantage). Assess them across seven criteria: data types, market coverage, update frequency, licensing, reliability, accessibility, and project suitability. Identify each provider's strengths, limitations, and recommended role, and clearly separate documented capabilities and observed API behavior from claims that require empirical testing.

## Summary of AI Interaction & Response
- **Assessment Structure:** The AI assistant evaluated all four providers across the seven requested criteria in a structured matrix and mapped each provider to a specific project role.
- **Key Recommendations:** It recommended **Yahoo Finance (`yfinance`)** as the primary historical OHLCV data source due to frictionless Python DataFrame integration without daily API key limits, and **Alpha Vantage** as a secondary validation benchmark within its 25-requests/day free quota. **Finnhub** and **FRED** were categorized as optional future additions for near-real-time/news feeds and macroeconomic context, respectively.
- **Evidence Boundaries:** The response explicitly distinguished documented provider features (such as rate limits, Apache-2.0 wrapper licensing, and existing `AAPL` scripts) from unverified assumptions (such as long-term uptime and exact cross-source price parity), noting that those require empirical testing.

## Evaluation Summary Across Seven Criteria

| Provider | Data Types | Market Coverage | Update Frequency | Licensing | Reliability | Accessibility | Project Suitability |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Yahoo Finance (`yfinance`)** | OHLCV, corporate actions, market data | Broad multi-year equity history (endpoint-dependent) | End-of-day & supported intervals | Apache-2.0 wrapper; unofficial Yahoo access for personal/research use | Good for prototyping; subject to upstream changes/throttling (needs empirical testing) | High; Python package, no API key required | **Primary** for historical OHLCV collection |
| **Alpha Vantage** | Time series, indicators, financial endpoints | Symbol/endpoint/plan dependent | Daily/intraday; 25 req/day on free tier | Free tier for learning/non-commercial; paid for higher/commercial use | Structured API, but strict daily quota limits batch runs (needs testing per endpoint) | Easy REST access with free API key | **Secondary / Validation** for spot checks |
| **Finnhub** | Quotes, news, financial endpoints | Plan/endpoint dependent | Near-real-time / streaming; 30 calls/sec cap | Subject to Finnhub terms and plan restrictions | Rate-limited (`429` on excess); needs endpoint-specific verification | API key required | **Deferred / Supplementary** (quotes/news) |
| **FRED** | Economic & financial series | Macro/economic series & releases | Series/release dependent | FRED/ALFRED terms; verify redistribution rules | High institutional source for macro data, not stock OHLCV | API key / web / CSV | **Future Macro Context** only |

## Strengths, Limitations, and Suggested Roles
- **Yahoo Finance (`yfinance`):** Fast Python integration and rich historical OHLCV output without API key friction, balanced against reliance on an unofficial wrapper over public Yahoo endpoints and potential upstream throttling. **Suggested Role:** Primary historical OHLCV ingestion.
- **Alpha Vantage:** Official REST interface already used in `scripts/fetch_aapl_alpha.py`, constrained on the free tier by a 25-requests/day cap and plan-gated endpoints. **Suggested Role:** Secondary benchmark / cross-validation on limited tickers.
- **Finnhub & FRED:** Useful for alternative market/news feeds (`Finnhub`) or macroeconomic context (`FRED`), but outside the core historical equity OHLCV requirement.

## Documented Capabilities vs. Unverified Claims
- **Documented / Observed in Project:** Package purpose, licensing notes, rate-limit rules, and existing scripts (`scripts/fetch_aapl_yfinance.py` and `scripts/fetch_aapl_alpha.py`).
- **Requires Testing / Not Guaranteed:** Long-term uptime, exact numerical agreement between `yfinance` and Alpha Vantage across date ranges, and absence of missing bars require actual execution and data validation tests.

## Final Decision & Rationale
I accept the recommendation to use **`yfinance` as the primary historical OHLCV source** and **Alpha Vantage as a secondary validation source**, keeping **Finnhub** and **FRED** as optional future supplementary sources. This aligns directly with the existing `AAPL` scripts in the repository while respecting free-tier rate limits.

## Conclusion
Evaluating the providers against project requirements and API constraints supports a focused, low-friction sourcing plan built around `yfinance` and Alpha Vantage, with clear boundaries between documented capabilities and empirical testing.

## References
- [yfinance on PyPI](https://pypi.org/project/yfinance/)
- [Alpha Vantage](https://www.alphavantage.co/)
- [Finnhub API Documentation](https://finnhub.io/docs/api)
- [FRED API Documentation](https://fred.stlouisfed.org/docs/api/fred/)