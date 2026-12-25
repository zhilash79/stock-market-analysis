# Stock Market Project

A Python 3.13.7 data acquisition and analysis project retrieving daily market data for `AAPL` from Alpha Vantage and `yfinance`, with structured folders, documentation, and version control.

## Project Structure

- `scripts/` — Data retrieval and processing scripts (`fetch_aapl_alpha.py`, `fetch_aapl_yfinance.py`).
- `data/raw/` — Raw downloaded datasets (such as `aapl_sample.csv`).
- `data/processed/` — Cleaned or derived datasets created in later stages.
- `docs/` — Supporting project documentation and verification evidence.
- `outputs/` — Generated charts, tables, and analysis artifacts.
- `AI_Log.txt` — Record of AI assistance and step verification notes.

## Setup & Execution

Run commands from the project root using Python 3.13:

```powershell
py -3.13 scripts/fetch_aapl_alpha.py
py -3.13 scripts/fetch_aapl_yfinance.py
```
Provide the Alpha Vantage API key via the `ALPHA_VANTAGE_API_KEY` environment variable or the hidden terminal prompt (`getpass`) without storing credentials in source code.
## Project 2: Stock Market Analytics (Data Cleaning to Correlation Mapping)

Analyzes five U.S. equities (**AAPL**, **MSFT**, **NVDA**, **AMZN**, **GOOGL**) across the full submission scope:
- **Data Cleaning & Metadata:** Aligned trading dates, missing-value handling, ticker/source metadata, and row-count checks.
- **EDA Planning:** Analytical questions, target metrics, and planned visual checks.
- **Statistical Analysis:** Descriptive return statistics and daily return histograms (`outputs/*_Return_Histogram.png`).
- **Correlation Mapping (Part 5):** Merged closing-price DataFrame, daily return series, Pearson/Spearman correlation matrices, heatmap, and pair plot.

### Key Artifacts
- `outputs/return_correlation_pearson.csv` & `outputs/return_correlation_spearman.csv`
- `outputs/Correlation_Heatmap_Returns.png`
- `outputs/Correlation_PairPlot_Returns.png`
- Mirrored notebook outputs under `notebooks/Assignment2/outputs/` (when present)

## AI-Assisted Code Review & Edge Cases (`src/etl_pipeline.py`)

- Replaced strict `dropna(thresh=10)` row pruning with required-key filtering (`Date`, `Ticker`, `Close`) while keeping `thresh` eligibility in logs, preserving all `1,255` rows (`251` per ticker) in `data/final/etl_output.csv`.
- Verified edge cases for missing input files, malformed dates (`errors="coerce"`), empty `Close` values, and duplicate `(Ticker, Date)` keys.
- Full review notes are documented in the Assignment 3 appendix.