"""Extracts the key indicators from the NFHS-5 and NFHS-6 India fact sheets"""

import re
from pathlib import Path

import pdfplumber
import pandas as pd

# pylint: disable=too-many-branches, too-many-locals
# pylint: disable=too-many-boolean-expressions, too-many-statements

FILES = {
    "nfhs5": ("data/raw/nfhs5_india_factsheet.pdf", range(23, 27)),
    "nfhs6": ("data/raw/nfhs6_india_state_factsheet.pdf", range(26, 29)),
}

OUT_DIR = Path("data/processed")
OVERRIDES = Path("data/manual/name_overrides.csv")

INDICATOR = re.compile(r"^(\d{1,3})\.\s*([A-Za-z].*)$")

VALUE = r"(?:\(?-?[\d,]+(?:\.\d+)?\)?\*?|na|\*)"
VALUES_AT_END = re.compile(rf"\s+{VALUE}(?:\s+{VALUE}){{1,4}}\s*$")
ONLY_VALUES = re.compile(rf"^{VALUE}(?:\s+{VALUE}){{1,4}}$")

SKIP = re.compile(
    r"(Key Indicators|^Indicators|^NFHS-\d|^\(\d{4}-\d{2}\))", re.I
)

FOOTNOTE = re.compile(r"^(\d{1,2}\s?[A-Za-z(]|Note)")
UNREADABLE = re.compile(r"^(\d{1,3})(?:\s|$)")
GROUPS = {"Women", "Men"}


def clean(name: str) -> str:
    """Removes footnote numbers stuck to words and extra spaces"""
    name = re.sub(
        r"(?<=[A-Za-z\)])\d{1,2}(?:,\s*\d{1,2})*(?=\s*\(|$)", "", name
    )
    name = name.replace("+ (", " (")
    name = re.sub(r"/\s+", "/", name)
    return re.sub(r"\s+", " ", name).strip()


def clean_theme(theme):
    """Makes section names consistent across rounds"""
    if theme is None:
        return None
    theme = theme.replace("\u2013", "-")
    return re.sub(r"age 15 49", "age 15-49", theme)


def unbalanced(text: str) -> bool:
    """True if a bracket was opened but not closed,
    so the name continues in the next line"""
    return text.count("(") > text.count(")")


def extract(path: str, pages: range) -> pd.DataFrame:
    """Returns one row per indicator (number, theme, group, name, page)
    from the given PDF pages"""
    rows, theme, group = [], None, None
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
                        "group": group,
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
                        theme, group = before, None

                elif ONLY_VALUES.match(line):
                    if current:
                        current["_has_values"] = True

                elif line in GROUPS:
                    if current:
                        rows.append(current)
                        current = {}
                    group = line

                elif UNREADABLE.match(line):
                    if current:
                        rows.append(current)
                    current = {
                        "num": int(UNREADABLE.match(line).group(1)),
                        "theme": theme,
                        "group": group,
                        "name": "",
                        "page": page_no,
                        "_has_values": True,
                        "_locked": True,
                    }

                elif FOOTNOTE.match(line):
                    in_footnotes = True

                elif current.get("_locked") and (
                    line[0].islower() or line.endswith("(%)")
                ):
                    continue

                elif current and (
                    not current["_has_values"]
                    or line[0].islower()
                    or unbalanced(current["name"])
                    or (
                        not current["name"].endswith(")")
                        and line.endswith("(%)")
                    )
                ):
                    current["name"] += " " + VALUES_AT_END.sub("", line)
                    if VALUES_AT_END.search(line):
                        current["_has_values"] = True

                else:
                    if current:
                        rows.append(current)
                        current = {}
                    theme, group = line, None

            if current:
                rows.append(current)

    df = pd.DataFrame(rows, columns=["num", "theme", "group", "name", "page"])
    df["name"] = df["name"].map(clean)
    df["theme"] = df["theme"].map(clean_theme)
    return df


def apply_overrides(df: pd.DataFrame, round_name: str) -> pd.DataFrame:
    """Replaces names that were checked by hand against the PDF"""
    fixes = pd.read_csv(OVERRIDES)
    fixes = fixes[fixes["round"] == round_name].set_index("num")["name"]
    df["name_source"] = "extracted"
    hit = df["num"].isin(fixes.index)
    df.loc[hit, "name"] = df.loc[hit, "num"].map(fixes)
    df.loc[hit, "name_source"] = "manual"
    return df


def main() -> None:
    """Extracts both indicator lists, saves them as CSVs and reports gaps"""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for round_name, (path, pages) in FILES.items():
        df = apply_overrides(extract(path, pages), round_name)
        expected = set(range(1, df["num"].max() + 1))
        missing = sorted(expected - set(df["num"]))

        out = OUT_DIR / f"{round_name}_india_indicators.csv"
        df.to_csv(out, index=False)

        print(f"{round_name}: {len(df)} indicators -> {out}")
        print(f"  missing numbers: {missing or 'none'}")
        dupes = df["num"][df["num"].duplicated()].tolist()
        print(f"  duplicate numbers: {dupes or 'none'}")
        empty = df.loc[df["name"].eq(""), "num"].tolist()
        print(f"  empty names: {empty or 'none'}")
        manual = int(df["name_source"].eq("manual").sum())
        print(f"  names fixed by hand: {manual}")


if __name__ == "__main__":
    main()
