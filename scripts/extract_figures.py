"""
Extract every figure from the Novan manuscript PDF as a PNG image.

Each figure ("Figure N: ..." and "Appendix Figure N: ...") is cropped from its
page, from the top of its graphics down to and including its caption, and saved as:
    data/processed/Extracted_figures/Figure_01_Marginal_Emissions_Avoided_by_Wind_Generation.png
plus an index.csv listing every figure and its page.

Run from the project folder:
    python src/extract_figures.py
or with a different PDF:
    python src/extract_figures.py --pdf "path/to/manuscript.pdf"
"""

import argparse
import csv
import re
from pathlib import Path

import pdfplumber

# --- Paths -------------------------------------------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = next(
    folder for folder in [SCRIPT_DIR, *SCRIPT_DIR.parents]
    if (folder / "requirements.txt").exists()
)

DEFAULT_PDF = PROJECT_ROOT / "data" / "raw" / "manuscript.pdf"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "Extracted_figures"

CAPTION = re.compile(r"^\s*(Appendix\s+)?Figure\s+(\d+)\s*:\s*(.*)$")
RESOLUTION = 200   # dots per inch of the saved images
PADDING = 6        # points of white space kept around each figure


# --- Helpers -----------------------------------------------------------------

def file_stem(is_appendix, number, title):
    prefix = "Appendix_Figure" if is_appendix else "Figure"
    words = re.sub(r"[^A-Za-z0-9 ]", "", title).split()
    return f"{prefix}_{int(number):02d}_" + "_".join(words)[:80]


def find_captions(page):
    """Return (match, top, bottom) for each figure caption on the page."""
    captions = []
    lines = page.extract_text_lines(x_tolerance=1)
    for line in lines:
        match = CAPTION.match(line["text"])
        if match:
            captions.append((match, line["top"], line["bottom"]))
    return sorted(captions, key=lambda c: c[1])


def graphics_bbox(page, top, bottom):
    """Smallest box around all lines, curves, rectangles and text between top and bottom."""
    objects = page.lines + page.curves + page.rects + page.chars + page.images
    inside = [o for o in objects if o["top"] >= top and o["bottom"] <= bottom]
    if not inside:
        return None
    x0 = min(o["x0"] for o in inside)
    x1 = max(o["x1"] for o in inside)
    y0 = min(o["top"] for o in inside)
    y1 = max(o["bottom"] for o in inside)
    return (max(x0 - PADDING, 0), max(y0 - PADDING, 0),
            min(x1 + PADDING, page.width), min(y1 + PADDING, page.height))


# --- Main --------------------------------------------------------------------

def extract_figures(pdf_path, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    index_rows = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            captions = find_captions(page)

            # Each figure sits between the previous caption (or page top) and its own caption
            region_top = 0
            for match, cap_top, cap_bottom in captions:
                bbox = graphics_bbox(page, region_top, cap_bottom + 1)
                region_top = cap_bottom + 1
                if bbox is None:
                    continue

                is_appendix = match.group(1) is not None
                number, title = match.group(2), match.group(3).strip()
                stem = file_stem(is_appendix, number, title)
                png_path = output_dir / f"{stem}.png"

                page.crop(bbox).to_image(resolution=RESOLUTION).save(png_path)

                label = ("Appendix Figure " if is_appendix else "Figure ") + number
                index_rows.append([label, title, page_number, png_path.name])
                print(f"Saved {stem}.png  (PDF page {page_number})")

    with open(output_dir / "index.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["figure", "title", "pdf_page", "png_file"])
        writer.writerows(index_rows)

    return len(index_rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract all figures from the paper PDF.")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF,
                        help="Path to the PDF (default: data/raw/manuscript.pdf)")
    args = parser.parse_args()

    pdf_path = args.pdf if args.pdf.is_absolute() else PROJECT_ROOT / args.pdf
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    count = extract_figures(pdf_path, OUTPUT_DIR)
    if count == 0:
        raise RuntimeError("No figures found. Check that the PDF has selectable text.")
    print(f"\n{count} figures saved to {OUTPUT_DIR}")
