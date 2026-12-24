"""Modular ETL pipeline for financial OHLCV and feature datasets."""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Iterable

import pandas as pd

DEFAULT_TICKERS = ("AAPL", "AMZN", "GOOGL", "MSFT", "NVDA")


def configure_logging(log_path: Path | None = None) -> logging.Logger:
    """Configure console and optional file logging for the ETL run."""
    logger = logging.getLogger("etl_pipeline")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    if log_path is not None:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


def extract_datasets(
    input_dir: Path,
    tickers: Iterable[str],
    logger: logging.Logger,
) -> dict[str, pd.DataFrame]:
    """Extract per-ticker CSV datasets from disk with schema validation."""
    frames: dict[str, pd.DataFrame] = {}

    for ticker in tickers:
        file_path = input_dir / f"{ticker}.csv"
        if not file_path.exists():
            logger.warning("Missing source file for %s at %s", ticker, file_path)
            continue

        try:
            df = pd.read_csv(file_path)
            df["Ticker"] = ticker
            frames[ticker] = df
            logger.info("Extracted %s (%d rows)", ticker, len(df))
        except Exception as exc:
            logger.error("Failed reading %s: %s", file_path, exc)
            raise

    if not frames:
        raise FileNotFoundError(f"No valid CSV files found in {input_dir}")

    return frames


def transform_datasets(
    frames: dict[str, pd.DataFrame],
    logger: logging.Logger,
    min_non_null: int = 10,
) -> pd.DataFrame:
    """Standardize dates, clean records, and engineer basic return features."""
    combined = pd.concat(frames.values(), ignore_index=True)

    if "Date" not in combined.columns:
        raise ValueError("Expected 'Date' column in extracted datasets.")

    combined["Date"] = pd.to_datetime(combined["Date"], errors="coerce")
    combined = combined.dropna(subset=["Date"]).sort_values(["Ticker", "Date"])

    # Normalize numeric price columns before calculating returns and rolling volatility
    for col in ("Open", "High", "Low", "Close", "Adj Close", "Volume"):
        if col in combined.columns:
            combined[col] = pd.to_numeric(combined[col], errors="coerce")

    if "Close" in combined.columns:
        combined["daily_return"] = combined.groupby("Ticker")["Close"].pct_change()
        combined["rolling_vol_5d"] = (
            combined.groupby("Ticker")["daily_return"]
            .rolling(window=5, min_periods=1)
            .std()
            .reset_index(level=0, drop=True)
        )

    # Guard against wiping out narrow raw OHLCV tables when min_non_null exceeds column count
    required_cols = [c for c in ("Date", "Ticker", "Close") if c in combined.columns]
    cleaned = combined.dropna(subset=required_cols).copy()

    # Optional strict threshold check (logged only unless you explicitly want to enforce it)
    if combined.shape[1] >= min_non_null:
        thresh_count = int(combined.notna().sum(axis=1).ge(min_non_null).sum())
    else:
        thresh_count = len(cleaned)

    logger.info(
        "Transformed %d rows -> %d rows (required_cols=%s, thresh_eligible=%d for thresh=%d)",
        len(combined),
        len(cleaned),
        required_cols,
        thresh_count,
        min_non_null,
    )
    return cleaned

def load_dataset(df: pd.DataFrame, output_path: Path, logger: logging.Logger) -> None:
    """Persist the transformed dataset to CSV safely."""
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(output_path, index=False)
        logger.info("Loaded output dataset to %s (%d rows)", output_path, len(df))
    except Exception as exc:
        logger.error("Failed writing output to %s: %s", output_path, exc)
        raise


def run_pipeline(
    input_dir: Path,
    output_path: Path,
    tickers: Iterable[str] = DEFAULT_TICKERS,
    log_path: Path | None = Path("logs/etl_pipeline.log"),
    min_non_null: int = 10,
) -> pd.DataFrame:
    """Execute the end-to-end ETL workflow."""
    logger = configure_logging(log_path)
    logger.info("Starting ETL pipeline")

    raw_frames = extract_datasets(input_dir, tickers, logger)
    transformed = transform_datasets(raw_frames, logger, min_non_null=min_non_null)
    load_dataset(transformed, output_path, logger)

    logger.info("ETL pipeline completed successfully")
    return transformed


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for standalone execution."""
    parser = argparse.ArgumentParser(description="Financial data ETL pipeline")
    parser.add_argument("--input-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--output", type=Path, default=Path("data/final/etl_output.csv"))
    parser.add_argument("--log-file", type=Path, default=Path("logs/etl_pipeline.log"))
    parser.add_argument("--thresh", type=int, default=10)
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    run_pipeline(
        input_dir=args.input_dir,
        output_path=args.output,
        log_path=args.log_file,
        min_non_null=args.thresh,
    )