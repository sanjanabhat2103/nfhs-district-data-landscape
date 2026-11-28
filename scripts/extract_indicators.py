"""Extracts the key indicators from the NFHS-5 and NFHS-6 India fact sheets"""

import re
from pathlib import Path

import pdfplumber
import pandas as pd

# pylint: disable=too-many-branches

FILES = {
    "nfhs5": ("data/raw/nfhs5_india_factsheet.pdf", range(23, 27)),
    "nfhs6": ("data/raw/nfhs6_india_state_factsheet.pdf", range(26, 29)),
}

OUT_DIR = Path("data/processed")

INDICATOR = re.compile(r"^(\d{1,3})\.\s*([A-Za-z].*)$")

VALUE = r"(?:\(?-?[\d,]+(?:\.\d+)?\)?\*?|na|\*)"
VALUES_AT_END = re.compile(rf"\s+{VALUE}(?:\s+{VALUE}){{1,4}}\s*$")
ONLY_VALUES = re.compile(rf"^{VALUE}(?:\s+{VALUE}){{1,4}}$")

SKIP = re.compile(
    r"(Key Indicators|^Indicators|^NFHS-\d|^\(\d{4}-\d{2}\))", re.I
)

FOOTNOTE = re.compile(r"^(\d{1,2}\s?[A-Za-z(]|Note)")


def clean(name: str) -> str:
    """Removes footnote numbers stuck to words and extra spaces"""
    name = re.sub(
        r"(?<=[A-Za-z\)])\d{1,2}(?:,\s*\d{1,2})*(?=\s*\(|$)", "", name
    )
    return re.sub(r"\s+", " ", name).strip()


def unbalanced(text: str) -> bool:
    """True if a bracket was opened but not closed,
    so the name continues in the next line"""
    return text.count("(") > text.count(")")


def extract(path: str, pages: range) -> pd.DataFrame:
    """Returns one row per indicator (number, theme, name, page)
    from the given PDF pages"""
    rows, theme = [], None
    with pdfplumber.open(path) as pdf:
        for page_no in pages:
            current, in_footnotes = {}, False
            text = pdf.pages[page_no - 1].extract_text() or ""

            for line in text.splitlines():
                line = line.strip()
                if not line or in_footnotes or SKIP.search(line):
                    continue

                match = INDICATOR.match(line)
                if match:
                    if current:
                        rows.append(current)
                    number, rest = match.groups()
                    current = {
                        "num": int(number),
                        "theme": theme,
                        "name": VALUES_AT_END.sub("", rest),
                        "page": page_no,
                        "_has_values": bool(VALUES_AT_END.search(rest)),
                    }

                elif re.search(r"Urban\s+Rural", line):
                    before = line.split("Urban")[0].strip()
                    if before and before != "Indicators":
                        if current:
                            rows.append(current)
                            current = {}
                        theme = before

                elif ONLY_VALUES.match(line):
                    if current:
                        current["_has_values"] = True

                elif re.fullmatch(r"\d{1,3}", line):
                    continue

                elif FOOTNOTE.match(line):
                    in_footnotes = True

                elif current and (
                    not current["_has_values"]
                    or line[0].islower()
                    or unbalanced(current["name"])
                ):
                    current["name"] += " " + VALUES_AT_END.sub("", line)
                    if VALUES_AT_END.search(line):
                        current["_has_values"] = True

                else:
                    if current:
                        rows.append(current)
                        current = {}
                    theme = line

            if current:
                rows.append(current)

    df = pd.DataFrame(rows, columns=["num", "theme", "name", "page"])
    df["name"] = df["name"].map(clean)
    return df


def main() -> None:
    """Extracts both indicator lists, saves them as CSVs and reports gaps"""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for round_name, (path, pages) in FILES.items():
        df = extract(path, pages)
        expected = set(range(1, df["num"].max() + 1))
        missing = sorted(expected - set(df["num"]))

        out = OUT_DIR / f"{round_name}_india_indicators.csv"
        df.to_csv(out, index=False)

        print(f"{round_name}: {len(df)} indicators -> {out}")
        print(f"  missing numbers: {missing or 'none'}")
        dupes = df["num"][df["num"].duplicated()].tolist()
        print(f"  duplicate numbers: {dupes or 'none'}")


if __name__ == "__main__":
    main()
