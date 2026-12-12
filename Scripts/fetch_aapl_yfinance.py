from pathlib import Path
import pandas as pd
import yfinance as yf

SYMBOL = "AAPL"
COLUMNS = ["Date", "Open", "High", "Low", "Close", "Adj Close", "Volume"]


def prepare_df(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    if isinstance(out.columns, pd.MultiIndex):
        out.columns = [
            col[0] if isinstance(col, tuple) and col[0] else str(col)
            for col in out.columns
        ]
    out = out.reset_index()
    if "Date" not in out.columns:
        for alt in ("Datetime", "index"):
            if alt in out.columns:
                out = out.rename(columns={alt: "Date"})
                break
    ordered = [c for c in COLUMNS if c in out.columns]
    extras = [c for c in out.columns if c not in COLUMNS]
    return out[ordered + extras]


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    csv_path = root / "data" / "raw" / "aapl_sample.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)

    df = yf.download(SYMBOL, period="1mo", interval="1d", auto_adjust=False, progress=False)
    if df is None or df.empty:
        print("Error: yfinance returned empty data.")
        return

    final_df = prepare_df(df)
    final_df.to_csv(csv_path, index=False)

    print("Saved CSV:", csv_path)
    print("Rows:", len(final_df))
    print("Columns:", list(final_df.columns))
    print("\nFirst 5 rows:")
    print(final_df.head(5).to_string(index=False))
    print("\nLast 5 rows:")
    print(final_df.tail(5).to_string(index=False))


if __name__ == "__main__":
    main()
