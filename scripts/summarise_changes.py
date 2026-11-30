"""Summarises the indicator changes from NFHS-5 to NFHS-6"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import pandas as pd

COMPARISON = Path("data/processed/indicator_comparison.csv")
OUT_CSV = Path("data/processed/changes_by_theme.csv")
OUT_PNG = Path("figures/indicator_changes_by_theme.png")

THEME_LABELS = {
    "Population and Household Profile": "Population & household",
    "Characteristics of Adults (age 15-49 years)": "Adult education & internet",
    "Marriage and Fertility": "Marriage & fertility",
    "Infant and Child Mortality Rates (per 1,000 live births)": "Child mortality",
    (
        "Current Use of Family Planning Methods "
        "(currently married women age 15-49 years)"
    ): "Family planning: methods",
    (
        "Unmet Need for Family Planning "
        "(currently married women age 15-49 years)"
    ): "Family planning: unmet need",
    "Quality of Family Planning Services": "Family planning: service quality",
    "Maternity Care (for last birth in the 5 years before the survey)": "Maternal care",
    "Antenatal Care (for last birth in the 5 years before the survey)": "Maternal care",
    "Postnatal Care (for last birth in the 5 years before the survey)": "Maternal care",
    "Delivery Care (for births in the 5 years before the survey)": "Delivery care",
    "Child Vaccinations and Vitamin A Supplementation": "Child vaccination",
    "Treatment of Childhood Diseases (children under age 5 years)": "Childhood illness & treatment",
    "Child Feeding Practices and Nutritional Status of Children": "Child feeding & nutrition",
    "Nutritional Status of Adults (age 15-49 years)": "Adult nutrition",
    "Anaemia among Children and Adults": "Anaemia",
    "Blood Sugar Level among Adults (age 15 years and above)": "Blood sugar",
    "Hypertension among Adults (age 15 years and above)": "Hypertension",
    "Screening for Cancer among Adults (age 30-49 years)": "Cancer screening",
    "Knowledge of HIV/AIDS among Adults (age 15-49 years)": "HIV/AIDS knowledge",
    "Women's Empowerment (women age 15-49 years)": "Women's empowerment",
    "Gender Based Violence (age 18-49 years)": "Gender-based violence",
    (
        "Tobacco Use and Alcohol Consumption among Adults "
        "(age 15 years and above)"
    ): "Tobacco & alcohol",
}

STATUS = ["kept", "dropped", "added"]

COLOURS = {"kept": "#257de0", "dropped": "#f47230", "added": "#00b894"}
LABEL_INK = {"kept": "#ffffff", "dropped": "#191919", "added": "#191919"}
TEXT = "#191919"
TEXT_MUTED = "#666666"
GRID = "#e5e5e5"


def summarise(table: pd.DataFrame) -> pd.DataFrame:
    """Counts kept / dropped / added indicators per theme"""
    unknown = sorted(set(table["theme"]) - set(THEME_LABELS))
    if unknown:
        raise ValueError(f"Add these themes to THEME_LABELS: {unknown}")

    table = table.assign(area=table["theme"].map(THEME_LABELS))
    summary = (
        table.groupby(["area", "status"])
        .size()
        .unstack(fill_value=0)
        .reindex(columns=STATUS, fill_value=0)
    )
    summary["nfhs5_total"] = summary["kept"] + summary["dropped"]
    summary["nfhs6_total"] = summary["kept"] + summary["added"]
    summary["share_dropped"] = (
        summary["dropped"] / summary["nfhs5_total"]
    ).round(2)
    return summary.sort_values(
        ["dropped", "nfhs5_total"], ascending=[False, False]
    )


def draw(summary: pd.DataFrame) -> None:
    """Draws one horizontal stacked bar per area: kept, dropped, added"""
    data = summary.iloc[::-1]
    fig, ax = plt.subplots(figsize=(9, 7.5), dpi=200)
    bar_height = 0.62
    gap = 0.12

    left = pd.Series(0.0, index=data.index)
    for status in STATUS:
        widths = data[status]
        for y, (area, width) in enumerate(widths.items()):
            if width == 0:
                continue
            ax.barh(
                y,
                width - gap,
                left=left[area] + gap / 2,
                height=bar_height,
                color=COLOURS[status],
                linewidth=0,
            )
            ax.text(
                left[area] + width / 2,
                y,
                str(width),
                ha="center",
                va="center",
                fontsize=8,
                color=LABEL_INK[status],
                fontweight="bold",
            )
        left += widths

    ax.set_yticks(range(len(data)), data.index, fontsize=9, color=TEXT)
    ax.set_xlabel(
        "Indicators that appear in either round", fontsize=9, color=TEXT_MUTED
    )
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_xlim(0, None)
    ax.tick_params(axis="x", colors=TEXT_MUTED, labelsize=8)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    totals = summary[STATUS].sum()
    fig.text(
        0.02,
        0.975,
        "NFHS-5 vs NFHS-6 fact sheet indicators, by area",
        ha="left",
        va="top",
        fontsize=13,
        color=TEXT,
        fontweight="bold",
    )
    fig.text(
        0.02,
        0.94,
        f"NFHS-5 (2019-21) had {totals['kept'] + totals['dropped']} indicators. "
        f"NFHS-6 (2023-24) has {totals['kept'] + totals['added']}: "
        f"{totals['kept']} kept and {totals['added']} added. "
        f"{totals['dropped']} were dropped.",
        ha="left",
        va="top",
        fontsize=9,
        color=TEXT_MUTED,
    )
    handles = [plt.Rectangle((0, 0), 1, 1, color=COLOURS[s]) for s in STATUS]
    fig.legend(
        handles,
        ["Kept", "Dropped", "Added"],
        ncols=3,
        frameon=False,
        loc="upper left",
        bbox_to_anchor=(0.01, 0.915),
        fontsize=9,
        handlelength=1,
        handleheight=1,
        labelcolor=TEXT,
    )
    fig.text(
        0.02,
        0.01,
        "Source: NFHS-5 and NFHS-6 India fact sheets (IIPS / MoHFW). "
        "Women's and men's versions of an indicator are counted separately.",
        fontsize=7,
        color=TEXT_MUTED,
    )
    fig.tight_layout(rect=(0, 0.03, 1, 0.87))
    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG, facecolor="white")
    plt.close(fig)


def main() -> None:
    """Builds the theme summary, saves it and draws the chart"""
    table = pd.read_csv(COMPARISON)
    summary = summarise(table)
    summary.to_csv(OUT_CSV)
    draw(summary)

    print(summary[STATUS + ["nfhs5_total", "nfhs6_total"]].to_string())
    print(f"\n-> {OUT_CSV}\n-> {OUT_PNG}")


if __name__ == "__main__":
    main()
