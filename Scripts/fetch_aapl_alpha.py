
### Step 2.3: Draft for `scripts/fetch_aapl_alpha.py`

#Make sure you have a `scripts` folder inside `StockMarketProject` and create `scripts/fetch_aapl_alpha.py`[cite: 9]. Here is a clean English script that follows every requirement of Step 2.3 (without hardcoding any API key):

#AI Assistance Declaration: I used Google Gemini on December 8, 2026 to assist with planning and structuring scripts/fetch_aapl_alpha.py for Alpha Vantage TIME_SERIES_DAILY retrieval.
#Prompts used:
# "PS F:\\Me\\2026\\CDI\\Course\\Week49-50-51-52-53\\StockMarketProject> py -3.13 -m pip show requests ..." (Continuing Part 2 API setup and script creation)
#I manually verified all AI-generated outputs by running the script in Python 3.13.7 and inspecting the terminal output and returned records.
#All final work, including calculations and scripting, was done by me. I take full responsibility for the accuracy, originality, and completeness of this submission.

import getpass
import os
import requests

ENDPOINT = "https://www.alphavantage.co/query"
SYMBOL = "AAPL"
FUNCTION = "TIME_SERIES_DAILY"


def get_api_key() -> str:
    """Read API key from environment variable or prompt securely via getpass."""
    api_key = os.getenv("ALPHA_VANTAGE_API_KEY", "").strip()
    if not api_key:
        api_key = getpass.getpass("Enter your Alpha Vantage API key: ").strip()
    return api_key


def fetch_daily_aapl(api_key: str) -> None:
    """Fetch daily AAPL data from Alpha Vantage and print summary + 5 recent dates."""
    params = {
        "function": FUNCTION,
        "symbol": SYMBOL,
        "apikey": api_key,
    }

    try:
        response = requests.get(ENDPOINT, params=params, timeout=30)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        print("Error: Request timed out after 30 seconds.")
        return
    except requests.exceptions.HTTPError as exc:
        print(f"HTTP error occurred: {exc}")
        return
    except requests.exceptions.RequestException as exc:
        print(f"Network/request error occurred: {exc}")
        return

    try:
        payload = response.json()
    except ValueError as exc:
        print(f"Error: Failed to decode response as JSON ({exc}).")
        return

    if not isinstance(payload, dict):
        print("Error: Unexpected JSON response structure.")
        return

    if "Error Message" in payload:
        print(f"Alpha Vantage Error Message: {payload['Error Message']}")
        return
    if "Note" in payload:
        print(f"Alpha Vantage Note: {payload['Note']}")
        return
    if "Information" in payload:
        print(f"Alpha Vantage Information: {payload['Information']}")
        return

    time_series = payload.get("Time Series (Daily)")
    if not isinstance(time_series, dict) or not time_series:
        print("Error: 'Time Series (Daily)' missing or empty in response.")
        print(f"Returned keys: {list(payload.keys())}")
        return

    sorted_dates = sorted(time_series.keys(), reverse=True)
    record_count = len(sorted_dates)

    print(f"Success: Retrieved daily data for {SYMBOL} from Alpha Vantage.")
    print(f"Total trading-day records: {record_count}")
    print("Five most recent trading dates:")

    for trade_date in sorted_dates[:5]:
        day_data = time_series[trade_date]
        open_val = day_data.get("1. open")
        high_val = day_data.get("2. high")
        low_val = day_data.get("3. low")
        close_val = day_data.get("4. close")
        volume_val = day_data.get("5. volume")
        print(
            f"  {trade_date} | Open: {open_val} | High: {high_val} | "
            f"Low: {low_val} | Close: {close_val} | Volume: {volume_val}"
        )


def main() -> None:
    api_key = get_api_key()
    if not api_key:
        print("Error: No Alpha Vantage API key provided.")
        return
    fetch_daily_aapl(api_key)


if __name__ == "__main__":
    main()


