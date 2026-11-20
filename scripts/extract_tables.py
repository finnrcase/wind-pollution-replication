"""
Extract every table from the Novan manuscript PDF.

For each table ("Table N: ..." and "Appendix Table N: ..."), this script saves:
  - a .txt file with the table's text exactly as it appears in the PDF
  - a .csv file with one row per line: a label column plus one column per value
plus an index.csv listing every table, its page and its output files.

Output folder: data/processed/Extracted_tables

Run from anywhere inside the project:
    python src/extract_tables.py
or with a different PDF:
    python src/extract_tables.py --pdf data/raw/other_version.pdf
"""

import argparse
import csv
import re
from pathlib import Path

import pdfplumber

# --- Paths -------------------------------------------------------------------

# Project root = first folder (going up from this script) that has requirements.txt
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = next(
    folder for folder in [SCRIPT_DIR, *SCRIPT_DIR.parents]
    if (folder / "requirements.txt").exists()
)

DEFAULT_PDF = PROJECT_ROOT / "data" / "raw" / "manuscript.pdf"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "Extracted_tables"

# A table caption looks like "Table 3: ..." or "Appendix Table 2: ..."
CAPTION = re.compile(r"^\s*(Appendix\s+)?Table\s+(\d+)\s*:\s*(.*)$")

# A value token: a number (with optional minus, commas, stars, $) or "(0.008)"
# or Yes/No, as used in the paper's tables
VALUE = re.compile(r"^(\(?[-−]?\$?[\d,]*\.?\d+[∗*]*\)?|Yes|No)$")


# --- Helpers -----------------------------------------------------------------

def clean_line(line):
    """Use a normal minus sign and a normal star."""
    return line.replace("−", "-").replace("∗", "*").rstrip()


def split_row(line):
    """Split a table line into [label, value1, value2, ...].

    Trailing tokens that look like values become separate columns;
    everything before them is the row label.
    """
    tokens = line.split()
    values = []
    while tokens and VALUE.match(tokens[-1]):
        values.insert(0, tokens.pop())
    return [" ".join(tokens)] + values


def file_stem(is_appendix, number, title):
    """Example: Table_03_Average_Emissions_Offset_per_MWh_of_Wind_Generation"""
    prefix = "Appendix_Table" if is_appendix else "Table"
    words = re.sub(r"[^A-Za-z0-9 ]", "", title).split()
    return f"{prefix}_{int(number):02d}_" + "_".join(words)[:80]


def is_page_number(line):
    return re.fullmatch(r"\s*\d{1,3}\s*", line) is not None


# --- Main --------------------------------------------------------------------

def extract_tables(pdf_path):
    tables = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            # x_tolerance=1 keeps the spaces between words in this PDF
            text = page.extract_text(x_tolerance=1) or ""
            lines = text.splitlines()

            # Where does each caption on this page start?
            starts = [i for i, line in enumerate(lines) if CAPTION.match(line)]

            for k, start in enumerate(starts):
                end = starts[k + 1] if k + 1 < len(starts) else len(lines)
                block = [clean_line(l) for l in lines[start:end]]
                block = [l for l in block if l.strip() and not is_page_number(l)]

                match = CAPTION.match(block[0])
                tables.append({
                    "is_appendix": match.group(1) is not None,
                    "number": match.group(2),
                    "title": match.group(3).strip(),
                    "page": page_number,
                    "lines": block,
                })

    return tables


def save_tables(tables, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    index_rows = []

    for table in tables:
        stem = file_stem(table["is_appendix"], table["number"], table["title"])
        txt_path = output_dir / f"{stem}.txt"
        csv_path = output_dir / f"{stem}.csv"

        # Raw text, so anyone can check the numbers against the PDF
        txt_path.write_text("\n".join(table["lines"]) + "\n", encoding="utf-8")

        # One row per line; caption skipped, label in the first column
        rows = [split_row(line) for line in table["lines"][1:]]
        width = max(len(r) for r in rows) if rows else 1
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["label"] + [f"col_{i}" for i in range(1, width)])
            for r in rows:
                writer.writerow(r + [""] * (width - len(r)))

        index_rows.append([
            ("Appendix Table " if table["is_appendix"] else "Table ") + table["number"],
            table["title"], table["page"], txt_path.name, csv_path.name,
        ])
        print(f"Saved {stem}  (PDF page {table['page']})")

    with open(output_dir / "index.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["table", "title", "pdf_page", "txt_file", "csv_file"])
        writer.writerows(index_rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract all tables from the paper PDF.")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF,
                        help="Path to the PDF (default: data/raw/manuscript.pdf)")
    args = parser.parse_args()

    pdf_path = args.pdf if args.pdf.is_absolute() else PROJECT_ROOT / args.pdf
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    tables = extract_tables(pdf_path)
    if not tables:
        raise RuntimeError("No tables found. Check that the PDF has selectable text.")

    save_tables(tables, OUTPUT_DIR)
    print(f"\n{len(tables)} tables saved to {OUTPUT_DIR}")
