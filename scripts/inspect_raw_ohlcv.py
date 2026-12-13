from pathlib import Path
import pandas as pd

TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
REQUIRED_COLS = ["Open", "High", "Low", "Close", "Volume"]


def inspect_ticker_file(ticker: str, raw_dir: Path) -> dict:
    """Run preliminary integrity and OHLCV sanity checks on a raw CSV file."""
    file_path = raw_dir / f"{ticker}_ohlcv.csv"
    if not file_path.exists():
        return {"Ticker": ticker, "Status": "MISSING_FILE"}

    df = pd.read_csv(file_path, index_col=0)
    parsed_dates = pd.to_datetime(df.index, errors="coerce")
    invalid_dates = int(parsed_dates.isna().sum())

    valid_idx = parsed_dates.dropna()
    duplicate_dates = int(valid_idx.duplicated().sum())
    is_sorted = bool(valid_idx.is_monotonic_increasing)

    missing_cols = [c for c in REQUIRED_COLS if c not in df.columns]
    null_total = int(df.isna().sum().sum()) if not missing_cols else -1

    # Check basic OHLCV logical consistency when required columns exist
    hl_invalid = 0
    low_high_bound_issues = 0
    non_positive_prices = 0
    negative_volume = 0

    if not missing_cols:
        num_df = df[REQUIRED_COLS].apply(pd.to_numeric, errors="coerce")
        hl_invalid = int((num_df["High"] < num_df["Low"]).sum())
        low_high_bound_issues = int(
            (
                (num_df["Open"] < num_df["Low"])
                | (num_df["Open"] > num_df["High"])
                | (num_df["Close"] < num_df["Low"])
                | (num_df["Close"] > num_df["High"])
            ).sum()
        )
        non_positive_prices = int(
            ((num_df[["Open", "High", "Low", "Close"]] <= 0).any(axis=1)).sum()
        )
        negative_volume = int((num_df["Volume"] < 0).sum())

    return {
        "Ticker": ticker,
        "Rows": len(df),
        "Start": str(valid_idx.min().date()) if len(valid_idx) else "N/A",
        "End": str(valid_idx.max().date()) if len(valid_idx) else "N/A",
        "NullCells": null_total,
        "BadDates": invalid_dates,
        "DupDates": duplicate_dates,
        "SortedAsc": is_sorted,
        "High<Low": hl_invalid,
        "O/C_Out_H/L": low_high_bound_issues,
        "Price<=0": non_positive_prices,
        "Vol<0": negative_volume,
    }


def main() -> None:
    results = [inspect_ticker_file(t, RAW_DATA_DIR) for t in TICKERS]
    summary_df = pd.DataFrame(results)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 1000)

    print("=== Preliminary Raw OHLCV Integrity Summary ===")
    print(summary_df.to_string(index=False))


if __name__ == "__main__":
    main()
