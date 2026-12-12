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