from pathlib import Path
import textwrap
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt

project_dir = Path.cwd().parents[1] if Path.cwd().name == "Assignment2" else Path.cwd()
outputs_dir = project_dir / "outputs"
outputs_dir.mkdir(parents=True, exist_ok=True)
pdf_path = outputs_dir / "Part3_EDA_Blueprint.pdf"

sections = [
    (
        "1. Objective & Analytical Scope",
        [
            "Explore daily price dynamics, trading volume patterns, return distributions, and cross-ticker relationships across AAPL, MSFT, NVDA, AMZN, and GOOGL using the five cleaned 251-row datasets (data/clean/cleaned_<TICKER>.csv).",
            "Establish a structured, reproducible analytical roadmap prior to computing descriptive statistics and return histograms (Part 4) and correlation matrices (Part 5).",
        ],
    ),
    (
        "2. Dataset Baseline & Schema Summary",
        [
            "Tickers & Files: cleaned_AAPL.csv, cleaned_MSFT.csv, cleaned_NVDA.csv, cleaned_AMZN.csv, and cleaned_GOOGL.csv (251 trading records each; 6 columns: Date, Open, High, Low, Close, Volume).",
            "Verified Quality State: 0 exact duplicate rows, 0 repeated/conflicting dates, and 0 missing values across all five files; raw originals remain preserved in data/raw/.",
        ],
    ),
    (
        "3. Planned EDA Analyses & Visualizations",
        [
            "Temporal Preparation: Parse Date from string (object, YYYY-MM-DD) into datetime64, sort chronologically, and verify alignment across all five tickers.",
            "Price & Intraday Volatility Trends: Plot daily Close trajectories and intraday trading range (High - Low) to inspect trend regimes and high-volatility sessions.",
            "Volume & Activity Spikes: Examine Volume distributions and compare high-volume sessions against large daily price moves.",
            "Daily Return Distributions: Compute daily percentage returns from Close, summarize central tendency, dispersion, skewness, and outliers, and inspect histograms.",
            "Cross-Ticker Comparison: Compare normalized price paths (base = 100), volatility levels, and return co-movement across the five technology stocks.",
        ],
    ),
    (
        "4. Data Caveats & Analytical Risks",
        [
            "Data Type Note: Date is stored as text (object) in the cleaned CSVs and must be converted to datetime before time-series indexing or lag operations.",
            "Completeness Scope: Zero missing cells and zero duplicate rows confirm integrity within the 251 recorded rows, not necessarily a complete exchange calendar check.",
            "Price Definition: Close reflects unadjusted regular-session closing prices in the cleaned schema; return formulas and assumptions must be stated explicitly in Part 4.",
        ],
    ),
    (
        "5. Expected Deliverables & Verification",
        [
            "Editable blueprint document saved at docs/Part3_EDA_Blueprint.docx and formatted PDF exported to outputs/Part3_EDA_Blueprint.pdf.",
            "AI assistance declaration and prompt history logged in AI_Log.txt.",
        ],
    ),
]

with PdfPages(pdf_path) as pdf:
    fig = plt.figure(figsize=(8.5, 11))
    fig.patch.set_facecolor("white")

    ax = fig.add_axes([0.07, 0.06, 0.86, 0.88])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    y = 0.98
    ax.text(0.0, y, "Exploratory Data Analysis (EDA) Blueprint", fontsize=17.5, fontweight="bold", color="#111827", va="top")
    y -= 0.034
    ax.text(
        0.0,
        y,
        "StockMarketProject — Assignment 2 (Part 3)  |  Tickers: AAPL, MSFT, NVDA, AMZN, GOOGL (251 rows each)",
        fontsize=9.2,
        color="#4B5563",
        va="top",
    )
    y -= 0.026
    ax.plot([0.0, 1.0], [y, y], color="#CBD5E1", linewidth=1.1)
    y -= 0.024

    for heading, bullets in sections:
        ax.text(0.0, y, heading, fontsize=11.2, fontweight="bold", color="#1E293B", va="top")
        y -= 0.025
        for item in bullets:
            wrapped = textwrap.wrap(item, width=98)
            for idx, line in enumerate(wrapped):
                prefix = "- " if idx == 0 else "  "
                ax.text(0.01, y, f"{prefix}{line}", fontsize=8.8, color="#1F2937", va="top")
                y -= 0.021
            y -= 0.006
        y -= 0.012

    ax.plot([0.0, 1.0], [0.035, 0.035], color="#E2E8F0", linewidth=0.8)
    ax.text(
        0.0,
        0.015,
        "StockMarketProject — Part 3 EDA Blueprint  |  Page 1 of 1",
        fontsize=8.5,
        color="#6B7280",
        va="bottom",
    )

    pdf.savefig(fig)
    plt.close(fig)

print(f"Updated single-page PDF at: {pdf_path}")