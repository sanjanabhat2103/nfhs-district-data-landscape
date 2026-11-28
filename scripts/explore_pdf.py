"""Prints the raw text of the India fact sheet pages to see the layout"""

import pdfplumber

FILES = {
    "NFHS-5": ("data/raw/nfhs5_india_factsheet.pdf", range(23, 27)),
    "NFHS-6": ("data/raw/nfhs6_india_state_factsheet.pdf", range(26, 29)),
}

for round_name, (path, pages) in FILES.items():
    with pdfplumber.open(path) as pdf:
        first_page = pdf.pages[pages[0] - 1]
        print(f"===== {round_name}, viewer page {pages[0]} =====")
        print(first_page.extract_text()[:1500])
        print()
