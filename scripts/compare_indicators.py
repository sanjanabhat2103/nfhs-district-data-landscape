"""Compares the NFHS-5 and NFHS-6 India indicator lists"""

from difflib import SequenceMatcher
from pathlib import Path

import pandas as pd

PROCESSED = Path("data/processed")
NFHS5 = PROCESSED / "nfhs5_india_indicators.csv"
NFHS6 = PROCESSED / "nfhs6_india_indicators.csv"
MANUAL_MATCHES = Path("data/manual/manual_matches.csv")
OUT = PROCESSED / "indicator_comparison.csv"

SUGGEST_ABOVE = 0.75


def load(path: Path) -> pd.DataFrame:
    """Loads an indicator list and adds a matching key (group + name)"""
    df = pd.read_csv(path)
    df["group"] = df["group"].fillna("")
    df["key"] = df["group"] + "|" + df["name"].str.lower()
    return df


def similarity(a: str, b: str) -> float:
    """Returns how alike 2 strings are - 0 (no similarity) to 1 (identical)"""
    return SequenceMatcher(None, a, b).ratio()


def match(n5: pd.DataFrame, n6: pd.DataFrame) -> pd.DataFrame:
    """Returns pairs of matched indicator numbers with the matching method"""
    exact = n5.merge(n6, on="key", suffixes=("_5", "_6"))
    pairs = exact[["num_5", "num_6"]].assign(match_method="exact")

    manual = pd.read_csv(MANUAL_MATCHES)
    manual = manual.rename(
        columns={"nfhs5_num": "num_5", "nfhs6_num": "num_6"}
    )
    manual = manual[["num_5", "num_6"]].assign(match_method="manual")

    pairs = pd.concat([pairs, manual], ignore_index=True)

    for col in ("num_5", "num_6"):
        dupes = pairs[col][pairs[col].duplicated()].tolist()
        if dupes:
            raise ValueError(f"{col} matched more than once: {dupes}")
    return pairs


def suggest(n5: pd.DataFrame, n6: pd.DataFrame, pairs: pd.DataFrame) -> None:
    """Prints unmatched NFHS-6 indicators that look like an unmatched
    NFHS-5 one"""
    left5 = n5[~n5["num"].isin(pairs["num_5"])]
    left6 = n6[~n6["num"].isin(pairs["num_6"])]
    print(f"\nNear-misses to review (similarity >= {SUGGEST_ABOVE}):")
    found = False
    for _, row6 in left6.iterrows():
        scores = left5["key"].map(
            lambda k, key=row6["key"]: similarity(key, k)
        )
        best = scores.idxmax()
        if scores[best] >= SUGGEST_ABOVE:
            found = True
            print(f"  NFHS-6 #{row6['num']}: {row6['name']}")
            print(
                f"  NFHS-5 #{left5.at[best, 'num']}: {left5.at[best, 'name']}"
            )
            print(f"  similarity {scores[best]:.2f}\n")
    if not found:
        print("  none")


def build(
    n5: pd.DataFrame, n6: pd.DataFrame, pairs: pd.DataFrame
) -> pd.DataFrame:
    """Builds one table with every indicator from both rounds"""
    cols = ["num", "theme", "group", "name"]
    a = n5[cols].add_suffix("_nfhs5")
    b = n6[cols].add_suffix("_nfhs6")

    table = pairs.merge(
        a, left_on="num_5", right_on="num_nfhs5", how="outer"
    ).merge(b, left_on="num_6", right_on="num_nfhs6", how="outer")
    table["status"] = "kept"
    table.loc[table["num_nfhs6"].isna(), "status"] = "dropped"
    table.loc[table["num_nfhs5"].isna(), "status"] = "added"
    table["match_method"] = table["match_method"].fillna("")

    for field in ("theme", "group", "name"):
        table[field] = table[f"{field}_nfhs6"].fillna(table[f"{field}_nfhs5"])

    table = table[
        [
            "status",
            "theme",
            "group",
            "name",
            "num_nfhs5",
            "num_nfhs6",
            "name_nfhs5",
            "name_nfhs6",
            "match_method",
        ]
    ]
    for col in ("num_nfhs5", "num_nfhs6"):
        table[col] = table[col].astype("Int64")

    order = {"kept": 0, "dropped": 1, "added": 2}
    return table.sort_values(
        ["status", "num_nfhs5", "num_nfhs6"],
        key=lambda s: s.map(order) if s.name == "status" else s,
    ).reset_index(drop=True)


def main() -> None:
    """Matches the two lists, saves the comparison and prints a summary"""
    n5, n6 = load(NFHS5), load(NFHS6)
    pairs = match(n5, n6)
    table = build(n5, n6, pairs)
    table.to_csv(OUT, index=False)

    counts = table["status"].value_counts()
    print(f"NFHS-5: {len(n5)} indicators, NFHS-6: {len(n6)} indicators")
    print(f"kept:    {counts.get('kept', 0)}")
    print(f"dropped: {counts.get('dropped', 0)}")
    print(f"added:   {counts.get('added', 0)}")
    print(f"-> {OUT}")

    suggest(n5, n6, pairs)


if __name__ == "__main__":
    main()
