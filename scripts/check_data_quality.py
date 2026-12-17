# AI Assistance Declaration: I used Gemini on December 12, 2026 to assist with translating
# Step 5.4 data quality validation rules into pandas checks and generating outputs/data_quality_summary.csv.
# Prompts used: Request to implement check_data_quality.py with PASS/REVIEW status logic and calendar-gap separation.
# I manually verified all AI-generated outputs by running the script in Python 3.13 and inspecting outputs/data_quality_summary.csv.
# All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

from pathlib import Path
import pandas as pd

TICKERS = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]
REQUIRED_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]
PRICE_COLUMNS = ["Open", "High", "Low", "Close"]

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"


def inspect_ticker(ticker: str, raw_dir: Path) -> dict:
    """Inspect a single raw ticker CSV without modifying it."""
    csv_path = raw_dir / f"{ticker}.csv"
    base_result = {
        "Ticker": ticker,
        "Status": "ERROR",
        "Records": 0,
        "Missing_Values": 0,
        "Invalid_Dates": 0,
        "Duplicate_Dates": 0,
        "Gaps_Over_3_Days": 0,
        "Invalid_OHLC_Rows": 0,
        "Negative_Volume_Rows": 0,
    }

    if not csv_path.exists():
        print(f"[{ticker}] FILE MISSING: {csv_path}")
        base_result["Status"] = "FILE MISSING"
        return base_result

    try:
        df = pd.read_csv(csv_path)
    except Exception as exc:
        print(f"[{ticker}] ERROR reading file: {exc}")
        base_result["Status"] = "ERROR"
        return base_result

    if any(col not in df.columns for col in REQUIRED_COLUMNS):
        print(f"[{ticker}] MISSING COLUMNS in {csv_path}")
        base_result["Status"] = "MISSING COLUMNS"
        return base_result

    try:
        work = df[REQUIRED_COLUMNS].copy()
        record_count = len(work)

        # Convert Date and OHLCV fields, coercing invalid entries to NaT/NaN
        work["Date"] = pd.to_datetime(work["Date"], errors="coerce")
        for col in PRICE_COLUMNS + ["Volume"]:
            work[col] = pd.to_numeric(work[col], errors="coerce")

        per_col_missing = work[REQUIRED_COLUMNS].isna().sum().to_dict()
        total_missing = int(sum(per_col_missing.values()))
        invalid_dates = int(work["Date"].isna().sum())

        valid_dates = work["Date"].dropna()
        duplicate_dates = int(valid_dates.duplicated().sum())

        # Sort unique valid dates and count calendar-day gaps > 3 days (flag only)
        unique_sorted_dates = valid_dates.drop_duplicates().sort_values()
        day_diffs = unique_sorted_dates.diff().dt.days
        gaps_over_3_days = int((day_diffs > 3).sum())

        # Check OHLC consistency on rows with numeric OHLC values
        ohlc_present = work[PRICE_COLUMNS].notna().all(axis=1)
        low_gt_high = work["Low"] > work["High"]
        open_out_range = (work["Open"] < work["Low"]) | (work["Open"] > work["High"])
        close_out_range = (work["Close"] < work["Low"]) | (work["Close"] > work["High"])
        non_positive_price = (work[PRICE_COLUMNS] <= 0).any(axis=1)

        invalid_ohlc_rows = int(
            (ohlc_present & (low_gt_high | open_out_range | close_out_range | non_positive_price)).sum()
        )
        negative_volume_rows = int((work["Volume"].notna() & (work["Volume"] < 0)).sum())

        # PASS if combined core issues == 0 (invalid dates are already in total_missing)
        combined_issues = total_missing + duplicate_dates + invalid_ohlc_rows + negative_volume_rows
        status = "PASS" if combined_issues == 0 else "REVIEW"

        print(f"\n=== {ticker} ({status}) ===")
        print(f"Records: {record_count} | Total Missing: {total_missing} {per_col_missing}")
        print(
            f"Invalid Dates: {invalid_dates} | Duplicate Dates: {duplicate_dates} | "
            f"Gaps > 3 Days (Review Flag): {gaps_over_3_days}"
        )
        print(f"Invalid OHLC Rows: {invalid_ohlc_rows} | Negative Volume Rows: {negative_volume_rows}")

        return {
            "Ticker": ticker,
            "Status": status,
            "Records": record_count,
            "Missing_Values": total_missing,
            "Invalid_Dates": invalid_dates,
            "Duplicate_Dates": duplicate_dates,
            "Gaps_Over_3_Days": gaps_over_3_days,
            "Invalid_OHLC_Rows": invalid_ohlc_rows,
            "Negative_Volume_Rows": negative_volume_rows,
        }
    except Exception as exc:
        print(f"[{ticker}] ERROR during inspection: {exc}")
        base_result["Status"] = "ERROR"
        return base_result


def main() -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    results = [inspect_ticker(ticker, RAW_DATA_DIR) for ticker in TICKERS]
    summary_df = pd.DataFrame(results)

    summary_path = OUTPUTS_DIR / "data_quality_summary.csv"
    summary_df.to_csv(summary_path, index=False)

    print("\n=== Data Quality Summary Saved ===")
    print(summary_df.to_string(index=False))
    print(f"\nSaved summary CSV -> {summary_path}")


if __name__ == "__main__":
    main()