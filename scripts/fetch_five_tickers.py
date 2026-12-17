# AI Assistance Declaration: I used Gemini on December 12, 2026 to assist with structuring
# the multi-ticker yfinance retrieval and CSV export script according to Step 5.2 and Step 5.3.
# Prompts used: Request to align fetch_five_tickers.py with 1-year daily OHLCV requirements and script-relative pathlib paths.
# I manually verified all AI-generated outputs by running the script in Python 3.13 and inspecting the saved CSV headers and rows.
# All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

from pathlib import Path
import time
import pandas as pd
import yfinance as yf

TICKERS = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]
REQUIRED_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"


def fetch_and_save_ticker(ticker: str, output_dir: Path) -> None:
    """Retrieve ~1 year of daily OHLCV data for a ticker and save to data/raw/<TICKER>.csv."""
    print(f"\n--- Fetching {ticker} (period='1y', interval='1d', auto_adjust=False) ---")
    try:
        df = yf.download(
            ticker,
            period="1y",
            interval="1d",
            auto_adjust=False,
            progress=False,
            timeout=20,
        )
    except Exception as exc:
        print(f"[ERROR] Failed to retrieve {ticker}: {exc}")
        return

    if df is None or df.empty:
        print(f"[WARN] Empty dataset returned for {ticker}. Skipping.")
        return

    # Flatten MultiIndex columns if present
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.reset_index()

    # Ensure Date column exists and is formatted as YYYY-MM-DD
    date_col = "Date" if "Date" in df.columns else df.columns[0]
    df["Date"] = pd.to_datetime(df[date_col]).dt.strftime("%Y-%m-%d")

    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        print(f"[ERROR] Missing required columns for {ticker}: {missing_cols}")
        return

    prepared = df[REQUIRED_COLUMNS].copy()

    output_path = output_dir / f"{ticker}.csv"
    prepared.to_csv(output_path, index=False)

    print(f"[OK] Saved {len(prepared)} records for {ticker} -> {output_path}")
    print(prepared.head(5).to_string(index=False))


def main() -> None:
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    for ticker in TICKERS:
        fetch_and_save_ticker(ticker, RAW_DATA_DIR)
        time.sleep(1.0)


if __name__ == "__main__":
    main()