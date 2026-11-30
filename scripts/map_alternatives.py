"""Joins the hand-checked alternative sources to the dropped indicators."""

from pathlib import Path

import pandas as pd

COMPARISON = Path("data/processed/indicator_comparison.csv")
ALTERNATIVES = Path("data/manual/alternative_sources.csv")
OUT = Path("data/processed/dropped_indicator_coverage.csv")

COVERAGE_ORDER = ["district_proxy", "state_only", "outdated_only", "none"]


def main() -> None:
    """Checks if every dropped indicator has a mapping, saves and summarises"""
    table = pd.read_csv(COMPARISON)
    dropped = table[table["status"] == "dropped"]
    alternatives = pd.read_csv(ALTERNATIVES)

    missing = sorted(
        set(dropped["num_nfhs5"]) - set(alternatives["nfhs5_num"])
    )
    extra = sorted(set(alternatives["nfhs5_num"]) - set(dropped["num_nfhs5"]))
    if missing or extra:
        raise ValueError(f"Not mapped: {missing}; not dropped: {extra}")
    bad = set(alternatives["coverage"]) - set(COVERAGE_ORDER)
    if bad:
        raise ValueError(f"Unknown coverage values: {sorted(bad)}")

    out = (
        dropped[["num_nfhs5", "theme", "group", "name"]]
        .merge(alternatives, left_on="num_nfhs5", right_on="nfhs5_num")
        .drop(columns="nfhs5_num")
    )
    out["num_nfhs5"] = out["num_nfhs5"].astype(int)
    out.to_csv(OUT, index=False)

    counts = (
        out["coverage"].value_counts().reindex(COVERAGE_ORDER, fill_value=0)
    )
    print(f"{len(out)} dropped indicators")
    for level, n in counts.items():
        print(f"  {level:<15} {n}")
    print(f"-> {OUT}")


if __name__ == "__main__":
    main()
