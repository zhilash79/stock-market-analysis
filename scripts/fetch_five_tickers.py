from pathlib import Path
import pandas as pd
import yfinance as yf

# Define target tickers based on liquidity, sector diversity, and project sourcing strategy
TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]
START_DATE = "2020-01-01"
INTERVAL = "1d"

# Resolve project root and raw data output directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)


def normalize_ohlcv_columns(df: pd.DataFrame, ticker: str) -> pd.DataFrame:
    """Flatten MultiIndex columns if yfinance returns ticker/price tuples."""
    if isinstance(df.columns, pd.MultiIndex):
        # Extract the price field level when MultiIndex is returned
        if ticker in df.columns.get_level_values(-1):
            df = df.xs(ticker, axis=1, level=-1)
        elif ticker in df.columns.get_level_values(0):
            df = df.xs(ticker, axis=1, level=0)
        else:
            df.columns = [str(col[0]) for col in df.columns]
    df.columns = [str(col).strip() for col in df.columns]
    return df


def fetch_and_save_ticker(ticker: str, start: str, interval: str, out_dir: Path) -> bool:
    """Download historical OHLCV data for one ticker and save raw CSV."""
    try:
        df = yf.download(
            tickers=ticker,
            start=start,
            interval=interval,
            auto_adjust=False,
            progress=False,
        )
    except Exception as exc:
        print(f"[ERROR] Failed to download {ticker}: {exc}")
        return False

    if df is None or df.empty:
        print(f"[WARN] No data returned for {ticker}.")
        return False

    df = normalize_ohlcv_columns(df, ticker)
    df.index = pd.to_datetime(df.index)
    df.index.name = "Date"

    output_path = out_dir / f"{ticker}_ohlcv.csv"
    df.to_csv(output_path)
    print(
        f"[OK] {ticker}: {len(df)} rows | "
        f"{df.index.min().date()} to {df.index.max().date()} -> {output_path}"
    )
    return True


def main() -> None:
    success_count = 0
    for ticker in TICKERS:
        if fetch_and_save_ticker(ticker, START_DATE, INTERVAL, RAW_DATA_DIR):
            success_count += 1
    print(f"\nCompleted: {success_count}/{len(TICKERS)} tickers saved to '{RAW_DATA_DIR}'.")


if __name__ == "__main__":
    main()