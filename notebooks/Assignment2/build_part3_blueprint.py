from pathlib import Path
import shutil
import subprocess
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

PART3_LOG_MARKER = "PROJECT 2 - PART 3: EDA BLUEPRINT"


def set_cell_shading(cell, fill_hex: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, border_color: str = "CBD5E1") -> None:
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f"""
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>
            <w:bottom w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>
            <w:insideV w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>
        </w:tblBorders>
        """
    )
    tblPr.append(borders)


def add_section_heading(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True

    run = p.add_run(text)
    run.bold = True
    run.font.name = "Calibri"
    run.font.size = Pt(12.5)
    run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="2" w:color="93C5FD"/></w:pBdr>'
    )
    pPr.append(pBdr)


def add_styled_table(doc: Document, headers: list[str], rows: list[list[str]], col_widths: list[float]) -> None:
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table)

    hdr_cells = table.rows[0].cells
    for idx, header_text in enumerate(headers):
        cell = hdr_cells[idx]
        cell.width = Inches(col_widths[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, "1E3A8A")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(header_text)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for row_idx, row_data in enumerate(rows):
        row_cells = table.rows[row_idx + 1].cells
        bg_hex = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, val in enumerate(row_data):
            cell = row_cells[col_idx]
            cell.width = Inches(col_widths[col_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            set_cell_shading(cell, bg_hex)
            set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(val)
            r.font.name = "Consolas" if col_idx == 1 else "Calibri"
            r.font.size = Pt(9.2 if col_idx == 1 else 9.5)
            if col_idx == 0:
                r.bold = True
            r.font.color.rgb = RGBColor(0x11, 0x18, 0x27)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def add_pseudocode_block(doc: Document, lines: list[str]) -> None:
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.rows[0].cells[0]
    cell.width = Inches(7.1)
    set_cell_shading(cell, "F1F5F9")
    set_cell_margins(cell, top=140, bottom=140, left=160, right=160)

    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f"""
        <w:tcBorders {nsdecls("w")}>
            <w:left w:val="single" w:sz="20" w:space="0" w:color="2563EB"/>
            <w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
            <w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
            <w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
        </w:tcBorders>
        """
    )
    tcPr.append(borders)

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.25
    for i, line in enumerate(lines):
        run = p.add_run(line + ("\n" if i < len(lines) - 1 else ""))
        run.font.name = "Consolas"
        run.font.size = Pt(9.0)
        run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)


def export_to_pdf(docx_path: Path, pdf_path: Path) -> None:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        from docx2pdf import convert
        convert(str(docx_path), str(pdf_path))
        if pdf_path.exists():
            print(f"Exported PDF via docx2pdf: {pdf_path}")
            return
    except Exception as exc:
        print(f"docx2pdf unavailable or failed ({exc}); trying LibreOffice...")

    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if soffice:
        subprocess.run(
            [soffice, "--headless", "--convert-to", "pdf", str(docx_path), "--outdir", str(pdf_path.parent)],
            check=True,
        )
        default_pdf = pdf_path.parent / f"{docx_path.stem}.pdf"
        if default_pdf.exists() and default_pdf != pdf_path:
            default_pdf.replace(pdf_path)
        print(f"Exported PDF via LibreOffice: {pdf_path}")
    else:
        print(f"DOCX saved to {docx_path}. Open it in Word and Save As PDF -> {pdf_path}.")


def build_blueprint(project_root: Path) -> None:
    docs_dir = project_root / "docs"
    outputs_dir = project_root / "outputs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    outputs_dir.mkdir(parents=True, exist_ok=True)

    docx_path = docs_dir / "Part3_EDA_Blueprint.docx"
    pdf_path = outputs_dir / "Part3_EDA_Blueprint.pdf"

    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.65)
        section.bottom_margin = Inches(0.65)
        section.left_margin = Inches(0.7)
        section.right_margin = Inches(0.7)

    # ==================== PAGE 1 ====================
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(4)
    title_run = title_p.add_run("Exploratory Data Analysis (EDA) Blueprint")
    title_run.bold = True
    title_run.font.name = "Calibri"
    title_run.font.size = Pt(18)
    title_run.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_before = Pt(0)
    sub_p.paragraph_format.space_after = Pt(10)
    sub_p.paragraph_format.line_spacing = 1.2
    sub_run = sub_p.add_run(
        "Tickers: AAPL, MSFT, NVDA, AMZN, GOOGL (data/clean/cleaned_<TICKER>.csv)\n"
        "Data Source: Yahoo Finance via yfinance  |  Observations: 251 records per stock (2025-12-12 to 2026-12-11)\n"
        "Columns: Date, Open, High, Low, Close, Volume  |  Note: Planning document only; no final performance results reported."
    )
    sub_run.font.name = "Calibri"
    sub_run.font.size = Pt(9.5)
    sub_run.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    add_section_heading(doc, "1. Analytical Questions")
    questions = [
        ("Average Daily Return: ", "What is the average daily return for each stock across the observation window?"),
        ("Return Volatility: ", "Which stock has the highest daily return volatility based on return dispersion?"),
        ("Closing Price Trends: ", "How have closing prices changed over the observation period for each stock?"),
        ("Return Distributions: ", "What is the distribution of daily returns for each stock (shape, spread, and symmetry)?"),
        ("Cross-Stock Correlations: ", "How strongly are the daily returns of different stocks correlated when aligned by date?"),
    ]
    for lead, body in questions:
        qp = doc.add_paragraph()
        qp.paragraph_format.left_indent = Inches(0.18)
        qp.paragraph_format.space_before = Pt(2)
        qp.paragraph_format.space_after = Pt(3)
        qp.paragraph_format.line_spacing = 1.15
        r1 = qp.add_run(f"• {lead}")
        r1.bold = True
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
        r2 = qp.add_run(body)
        r2.font.name = "Calibri"
        r2.font.size = Pt(10)
        r2.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    add_section_heading(doc, "2. Planned Statistical Calculations")
    calc_rows = [
        ["Daily returns", 'df["Close"].pct_change()', "Computes day-to-day percentage price changes; first row is NaN with no prior close."],
        ["Average daily returns", ".mean()", "Measures mean daily return per stock over the 250 valid return observations."],
        ["Return volatility", ".std()", "Quantifies daily return variability to compare risk levels across the five stocks."],
        ["Descriptive summary", ".describe()", "Summarizes count, mean, std, min, quartiles, and max for daily returns."],
        ["Return correlations", "returns_df.corr()", "Calculates pairwise correlation of daily returns aligned on matching dates."],
    ]
    add_styled_table(
        doc,
        headers=["Statistical Calculation", "Python Method", "Purpose"],
        rows=calc_rows,
        col_widths=[1.65, 1.85, 3.6],
    )

    add_section_heading(doc, "3. Planned Visualizations")
    viz_rows = [
        ["Closing price trends", "plt.plot()", "Tracks each stock's Close price trajectory chronologically across Date."],
        ["Average return comparison", "plt.bar()", "Compares average daily returns side by side across AAPL, MSFT, NVDA, AMZN, and GOOGL."],
        ["Volatility comparison", "plt.bar()", "Compares daily return standard deviation across all five stocks."],
        ["Return distributions", "plt.hist()", "Displays frequency, spread, and tail behavior of daily returns per stock."],
        ["Correlation heatmap", "sns.heatmap()", "Visualizes pairwise return correlation coefficients across all five stocks."],
    ]
    add_styled_table(
        doc,
        headers=["Visualization", "Python Method", "Purpose"],
        rows=viz_rows,
        col_widths=[1.75, 1.45, 3.9],
    )

    # ==================== EXPLICIT PAGE BREAK -> PAGE 2 ====================
    doc.add_page_break()

    add_section_heading(doc, "4. EDA Pseudocode")
    pseudocode_lines = [
        'tickers = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL"]',
        "",
        "FOR each ticker in tickers:",
        "    Load data/clean/cleaned_<ticker>.csv into a DataFrame using pandas",
        "    Convert Date column to datetime and sort rows chronologically by Date",
        "    Calculate daily_return = Close.pct_change()  # first row is NaN (no prior close)",
        "    Compute mean_return = daily_return.mean()",
        "    Compute std_return  = daily_return.std()",
        "    Generate summary statistics with daily_return.describe()",
        "    Plot closing price trend (Close vs. Date) using plt.plot()",
        "    Plot daily_return distribution histogram using plt.hist()",
        "",
        "Combine daily_return series across all 5 tickers aligned by matching Date",
        "Drop initial missing (NaN) return rows before cross-stock comparison",
        "Plot bar chart comparing mean_return across all 5 tickers using plt.bar()",
        "Plot bar chart comparing std_return across all 5 tickers using plt.bar()",
        "Compute corr_matrix = aligned_returns.corr()",
        "Display corr_matrix as an annotated heatmap using sns.heatmap()",
    ]
    add_pseudocode_block(doc, pseudocode_lines)

    add_section_heading(doc, "5. Summary of AI Recommendations Used")
    ai_points = [
        ("Question Clarity & Scope: ", "AI feedback helped tighten the five analytical questions so every question maps directly to the six cleaned OHLCV columns without introducing speculative claims or unrequested metrics."),
        ("Method Selection: ", "Recommended beginner-friendly pandas, matplotlib, and seaborn workflows (pct_change(), mean(), std(), describe(), corr(), plt.plot(), plt.hist(), plt.bar(), and sns.heatmap()) were reviewed and selected for transparency and reproducibility."),
        ("Pseudocode Verification: ", "AI review highlighted three critical dependencies incorporated into Section 4: parsing and sorting Date chronologically before lag calculations, explicitly handling the undefined first daily return from pct_change(), and aligning all five return series by Date prior to correlation analysis."),
        ("Planning Boundary: ", "This blueprint strictly documents planned analytical methods and visualization designs; no computed stock performance results are reported here."),
    ]
    for lead, body in ai_points:
        ap = doc.add_paragraph()
        ap.paragraph_format.left_indent = Inches(0.18)
        ap.paragraph_format.space_before = Pt(3)
        ap.paragraph_format.space_after = Pt(4)
        ap.paragraph_format.line_spacing = 1.2
        r1 = ap.add_run(f"• {lead}")
        r1.bold = True
        r1.font.name = "Calibri"
        r1.font.size = Pt(10)
        r1.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
        r2 = ap.add_run(body)
        r2.font.name = "Calibri"
        r2.font.size = Pt(10)
        r2.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    doc.save(str(docx_path))
    print(f"Saved 2-page DOCX: {docx_path}")
    export_to_pdf(docx_path, pdf_path)


if __name__ == "__main__":
    cwd = Path.cwd()
    project_root = cwd.parents[1] if cwd.name == "Assignment2" else cwd
    build_blueprint(project_root)
    from pathlib import Path
from pypdf import PdfReader  # یا PyPDF2

pdf_file = Path("outputs/Part3_EDA_Blueprint.pdf").resolve()
print("PDF path:", pdf_file)
print("Exists:", pdf_file.exists())
if pdf_file.exists():
    print("Pages:", len(PdfReader(str(pdf_file)).pages))