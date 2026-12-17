from pathlib import Path
import pandas as pd

TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

GAP_DAYS_THRESHOLD = 3
ABS_RETURN_ALERT = 0.15      # 15% single-day return flag
VOLUME_SPIKE_RATIO = 4.0     # 4x 20-day rolling average volume flag


def load_ticker_df(ticker: str, raw_dir: Path) -> pd.DataFrame | None:
    """Load raw ticker CSV with a clean DatetimeIndex."""
    path = raw_dir / f"{ticker}_ohlcv.csv"
    if not path.exists():
        print(f"[WARN] Missing file for {ticker}: {path}")
        return None

    df = pd.read_csv(path, index_col=0)
    df.index = pd.to_datetime(df.index, errors="coerce")
    df = df[df.index.notna()].sort_index()
    df.index.name = "Date"

    for col in ["Open", "High", "Low", "Close", "Adj Close", "Volume"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def analyze_ticker(ticker: str, df: pd.DataFrame, common_dates: set) -> dict:
    """Run extended sanity checks for a single ticker."""
    ticker_dates = set(df.index)
    missing_vs_union = len(common_dates - ticker_dates)

    # Multi-day gaps between consecutive trading rows
    day_diffs = df.index.to_series().diff().dt.days
    large_gaps = day_diffs[day_diffs > GAP_DAYS_THRESHOLD]

    zero_volume_days = int((df["Volume"] == 0).sum()) if "Volume" in df.columns else -1

    # Daily return and overnight gap checks
    daily_ret = df["Close"].pct_change()
    large_returns = df.loc[daily_ret.abs() >= ABS_RETURN_ALERT, "Close"]

    prev_close = df["Close"].shift(1)
    overnight_gap = (df["Open"] - prev_close) / prev_close
    large_gaps_overnight = df.loc[overnight_gap.abs() >= ABS_RETURN_ALERT, "Open"]

    # Volume spike check against 20-day rolling mean
    vol_spikes = 0
    if "Volume" in df.columns:
        vol_ma20 = df["Volume"].rolling(20, min_periods=1).mean()
        vol_spikes = int((df["Volume"] >= VOLUME_SPIKE_RATIO * vol_ma20.shift(1)).sum())

    return {
        "Ticker": ticker,
        "HasAdjClose": "Adj Close" in df.columns,
        "UnalignedDates": missing_vs_union,
        f"Gap>{GAP_DAYS_THRESHOLD}d": len(large_gaps),
        "MaxGapDays": int(day_diffs.max()) if len(day_diffs.dropna()) else 0,
        "Vol==0": zero_volume_days,
        "VolSpikes": vol_spikes,
        f"|Ret|>={int(ABS_RETURN_ALERT*100)}%": len(large_returns),
        f"|Gap|>={int(ABS_RETURN_ALERT*100)}%": len(large_gaps_overnight),
    }


def main() -> None:
    loaded: dict[str, pd.DataFrame] = {}
    for ticker in TICKERS:
        df = load_ticker_df(ticker, RAW_DATA_DIR)
        if df is not None and not df.empty:
            loaded[ticker] = df

    if not loaded:
        print("[ERROR] No raw datasets found to inspect.")
        return

    common_dates = set().union(*(df.index for df in loaded.values()))
    rows = [analyze_ticker(t, df, common_dates) for t, df in loaded.items()]
    summary = pd.DataFrame(rows)

    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 1000)

    print("=== Extended Raw OHLCV Sanity Check Summary ===")
    print(summary.to_string(index=False))

    # Print sample extreme daily return dates for manual verification
    print("\n=== Extreme Daily Return Dates (Manual Review Candidates) ===")
    for ticker, df in loaded.items():
        ret = df["Close"].pct_change().dropna()
        flagged = ret[ret.abs() >= ABS_RETURN_ALERT]
        if not flagged.empty:
            formatted = ", ".join(f"{dt.date()} ({val:+.1%})" for dt, val in flagged.items())
            print(f"{ticker}: {formatted}")
        else:
            print(f"{ticker}: None above threshold")


if __name__ == "__main__":
    main()