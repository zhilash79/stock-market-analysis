# Session 5 Analytical Report — Raw OHLCV Collection & Integrity Check

## 1. Selected Tickers & Sourcing Rationale
Five liquid US large-cap technology and semiconductor equities—**AAPL, MSFT, GOOGL, AMZN, and NVDA**—were selected based on the `StockMarketProject` Sourcing Strategy (`SSD`). Together they provide cross-subsector coverage (consumer tech, enterprise/cloud, digital advertising/AI, e-commerce/cloud, and GPUs/AI infrastructure) with deep historical liquidity. **Yahoo Finance (`yfinance`)** was used as the primary historical OHLCV source to retrieve multi-year daily bars into individual CSV files under `data/raw/` without hitting daily API key quotas, while **Alpha Vantage** remains reserved for limited spot validation.

## 2. Data Collection & Preliminary Integrity Results (`pandas`)
Using `scripts/fetch_five_tickers.py` and `scripts/inspect_raw_ohlcv.py`, daily OHLCV datasets were retrieved and saved to `data/raw/<TICKER>_ohlcv.csv`:

| Ticker | Rows | Date Range | Null Cells | Bad / Dup Dates | Sorted Asc | OHLCV Bound / Sign Issues |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| AAPL | 1,746 | 2020-01-02 to 2026-12-11 | 0 | 0 / 0 | True | 0 |
| MSFT | 1,746 | 2020-01-02 to 2026-12-11 | 0 | 0 / 0 | True | 0 |
| GOOGL | 1,746 | 2020-01-02 to 2026-12-11 | 0 | 0 / 0 | True | 0 |
| AMZN | 1,746 | 2020-01-02 to 2026-12-11 | 0 | 0 / 0 | True | 0 |
| NVDA | 1,746 | 2020-01-02 to 2026-12-11 | 0 | 0 / 0 | True | 0 |

All five raw files contain complete row counts, valid monotonic date indices, zero missing cells, and no basic `High < Low`, out-of-bounds `Open/Close`, zero/negative price, or negative volume anomalies. Raw files in `data/raw/` remain untouched.

## 3. AI Sanity Check Feedback & Verification Scope
AI review recommended adding checks beyond basic schema and range rules: cross-ticker trading-date alignment and multi-day gap detection, zero-volume or extreme-volume day flags, extreme daily return / overnight gap screening, split/adjustment awareness (`Close` vs. `Adj Close`), and targeted spot checks against Alpha Vantage. Extreme price jumps and split/adjustment behavior require direct inspection on the series before any downstream cleaning or modeling assumptions are made.

## 4. Limitations & Next Steps
This session covers raw ingestion and preliminary quality inspection only; formal cleaning, return calculations, and feature engineering belong to subsequent stages (e.g., outputs written to `data/processed/` rather than mutating `data/raw/`). Next steps are to finalize the Session 5 report in `docs/`, verify Git status/commits, and complete **Project 1 (15%)** submission.