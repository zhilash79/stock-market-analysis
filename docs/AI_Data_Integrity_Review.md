# AI Data Integrity Review — StockMarketProject (Step 5.5)

## Context & Completed Baseline Checks
This review covers approximately one year of daily (`1d`) OHLCV data retrieved via `yfinance` for five U.S. tickers (`AAPL`, `MSFT`, `NVDA`, `AMZN`, `GOOGL`) stored as individual CSV files under `data/raw/` (`Date`, `Open`, `High`, `Low`, `Close`, `Volume`).
- **Already Performed in `check_data_quality.py`:** Schema and file presence checks, `Date` and OHLCV numeric coercion, per-column and total missing values, invalid dates, duplicate dates, calendar-day gaps (`> 3` days) flagged for review, OHLC price bound checks (`Low > High`, `Open`/`Close` outside `[Low, High]`, non-positive prices), and negative volume checks, summarized in `outputs/data_quality_summary.csv`.
- **Proposed Only (Not Yet Executed):** All sanity checks in the table below are **proposed follow-up checks**, not completed validations.

## Proposed Additional Sanity Checks
| Sanity Check | Purpose | Implementation Suggestion | Priority |
| :--- | :--- | :--- | :--- |
| Trading-Calendar vs. Holiday Gap Audit | Distinguish normal weekends (2 days) and scheduled U.S. market holidays (3–4 days) from genuinely missing trading sessions on open market days. | Compare sorted `Date` values against a trading-day calendar (e.g., `pandas.bdate_range` or an exchange holiday calendar) to flag missing business days outside holidays. | High |
| Extreme Return & Overnight Gap Screening | Detect large single-day percentage moves or `Open` vs. prior `Close` jumps that may indicate split/dividend events, outliers, or data anomalies. | Compute `df["Close"].pct_change()` and `(df["Open"] - df["Close"].shift(1)) / df["Close"].shift(1)` in `pandas` and list dates exceeding a review threshold. | High |
| Volume Zero & Spike Anomaly Check | Identify zero-volume sessions or unusual volume surges that could signal illiquidity, data glitches, or major catalysts. | Flag `Volume == 0` and compare daily `Volume` against a rolling window (e.g., 20-day rolling mean/median) using `pandas`. | Medium |
| Cross-Ticker Date Alignment | Verify that all five ticker CSVs share the exact same trading dates over the collected window. | Load all five `Date` series in `pandas` and check symmetric differences (`set` comparison) across tickers. | Medium |
| Secondary Source Spot Comparison | Cross-check a small sample of dates/values against an independent source (such as Alpha Vantage) to assess provider consistency. | Compare `Open`, `High`, `Low`, `Close`, and `Volume` for selected dates in `pandas` within API rate limits. | Low |

## Evaluation & Limitations
- **Priority Reasoning:** Distinguishing market holidays from genuinely missing trading sessions and screening extreme returns/gaps are highest priority because calendar gaps alone do not prove missing trading days, and large price jumps need context before downstream analysis.
- **Limitations of AI Suggestions:** Proposed thresholds and calendar/source methods are conceptual recommendations that require local execution and verification against actual data; suggesting a check does not mean the dataset has passed it.