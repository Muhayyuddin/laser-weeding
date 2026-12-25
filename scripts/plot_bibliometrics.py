#!/usr/bin/env python3
"""Bibliometric overview of the reviewed studies (Fig. "years" in main.tex).

(a) one tile per study, stacked by publication year and coloured by family of the detection module
(b) one row per publisher; each block is a venue, its width the number of studies

Usage:  python3 plot_bibliometrics.py [output_dir]      (default: ../figures)
Writes: bibliometrics.pdf and bibliometrics.png
Edit YEARS / PUBLISHERS below when the set of included studies changes.
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import FancyBboxPatch, Rectangle

FAMILIES = ["YOLO family", "Classical image processing", "Other CNN", "No detector / not reported"]
COLOURS = ["#2a78d6", "#eb6834", "#1baf7a", "#6250d6"]
# year: counts per family, in the order of FAMILIES (all 44 studies)
YEARS = {2001: [0, 0, 0, 1], 2008: [0, 0, 0, 1], 2012: [0, 0, 0, 1], 2017: [0, 1, 0, 0], 2020: [0, 1, 0, 0],
         2021: [0, 0, 0, 1], 2022: [1, 0, 0, 1], 2023: [1, 0, 1, 0], 2024: [6, 0, 1, 5], 2025: [8, 1, 1, 2],
         2026: [7, 1, 1, 1]}
# publisher, colour, venues as (label, number of studies)
PUBLISHERS = [
    ("Elsevier", "#2a78d6", [("Computers and Electronics\nin Agriculture", 8), ("Smart Agricultural\nTechnology", 3),
                             ("Biosystems\nEngineering", 2), ("Eng.\nAppl.\nAI", 1), ("Crop\nProt.", 1)]),
    ("MDPI", "#1baf7a", [("Agriculture", 3), ("Agronomy", 4), ("AgriEngineering", 2), ("Machines", 1), ("Applied\nSciences", 1)]),
    ("Frontiers", "#eb6834", [("Frontiers in\nPlant Science", 3), ("Frontiers in\nAgronomy", 3)]),
    ("Wiley", "#6250d6", [("Weed Research", 1), ("Pest Management Science", 1), ("IET Cyber-Systems and Robotics", 1)]),
    ("IEEE", "#d99a00", [("IEEE/ASME Transactions on Mechatronics", 1), ("IEEE Transactions on AgriFood Electronics", 1)]),
    ("Springer Nature", "#1a9bb0", [("Scientific Reports", 1), ("International Journal of Life Cycle Assessment", 1)]),
    ("Other", "#8a8984", [("Weed Technology", 1), ("AAAI Conference", 1), ("Journal of Agricultural Engineering", 1),
                          ("Int. J. Agricultural and Biological Engineering", 1), ("preprint (arXiv)", 1)]),
]
INK, GRID = "#0b0b0b", "#d9d8d3"
ALPHA = 0.50


def main(out_dir):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42})
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 5.9), gridspec_kw={"height_ratios": [1.0, 1.2]})

    # ---- (a) one tile per study
    y0, y1 = min(YEARS), max(YEARS)
    for year in range(y0, y1 + 1):
        counts = YEARS.get(year, [0, 0, 0, 0])
        k = 0
        for fam, col in zip(counts, COLOURS):
            for _ in range(fam):
                a.add_patch(FancyBboxPatch((year - 0.40, k + 0.08), 0.80, 0.84, boxstyle="round,pad=0,rounding_size=0.12",
                                           facecolor=to_rgba(col, ALPHA), edgecolor=col, linewidth=0.8))
                k += 1
        if k:
            a.text(year, k + 0.25, str(k), ha="center", va="bottom", fontsize=7.5, color=INK, fontweight="bold")
    a.plot([y0 - 0.7, y1 + 0.7], [0, 0], color=INK, linewidth=0.7)
    a.set_xlim(y0 - 0.9, y1 + 0.9)
    a.set_ylim(-0.1, 14.2)
    a.set_xticks(range(y0, y1 + 1))
    a.set_xticklabels([str(y) if (y in YEARS or y % 5 == 0) else "" for y in range(y0, y1 + 1)], fontsize=6.6, rotation=90, color=INK)
    a.set_yticks([])
    a.tick_params(length=0)
    for side in ("top", "right", "left", "bottom"):
        a.spines[side].set_visible(False)
    a.set_title("(a) Publication year and family of the detection module (one tile per study)", fontsize=8,
                color=INK, loc="left", fontweight="bold")
    handles = [Rectangle((0, 0), 1, 1, facecolor=to_rgba(c, ALPHA), edgecolor=c, linewidth=0.8, label=f) for f, c in zip(FAMILIES, COLOURS)]
    a.legend(handles=handles, loc="upper left", frameon=False, fontsize=7, labelcolor=INK, handlelength=1.0, handleheight=0.9,
             bbox_to_anchor=(0.0, 0.93))
    n2426 = sum(sum(YEARS[y]) for y in (2024, 2025, 2026))
    a.annotate(f"{n2426} of {sum(sum(v) for v in YEARS.values())} studies\npublished in 2024-2026", xy=(2023.4, 9.5), xytext=(2014.5, 9.5),
               fontsize=7, color=INK, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=INK, linewidth=0.6))

    # ---- (b) publishers and venues
    for r, (pub, col, venues) in enumerate(PUBLISHERS):
        total = sum(n for _, n in venues)
        b.text(-0.25, r, pub, ha="right", va="center", fontsize=7.5, color=INK, fontweight="bold")
        singles = all(n == 1 for _, n in venues)       # rows of single-study venues: names are listed beside the tiles
        x = 0.0
        for label, n in venues:
            b.add_patch(FancyBboxPatch((x + 0.04, r - 0.38), n - 0.08, 0.76, boxstyle="round,pad=0,rounding_size=0.07",
                                       facecolor=to_rgba(col, 0.32), edgecolor=col, linewidth=0.9))
            if n > 1:
                b.text(x + n / 2, r - 0.10, label, ha="center", va="center", fontsize=6.2, color=INK, linespacing=0.98)
                b.text(x + n / 2, r + 0.25, f"{n} studies", ha="center", va="center", fontsize=5.4, color=INK, style="italic")
            elif not singles:
                b.text(x + n / 2, r, label, ha="center", va="center", fontsize=5.3, color=INK, linespacing=0.98)
            x += n
        b.text(x + 0.2, r, str(total), ha="left", va="center", fontsize=8, color=INK, fontweight="bold")
        if singles:
            names = [v[0] for v in venues]
            half = (len(names) + 1) // 2 if len(names) > 3 else len(names)
            lines = ["; ".join(names[:half]), "; ".join(names[half:])]
            b.text(x + 0.75, r, "\n".join(l for l in lines if l), ha="left", va="center", fontsize=6.0, color=INK, linespacing=1.15)
    for x in range(0, 16):
        b.plot([x, x], [-0.55, len(PUBLISHERS) - 0.45], color=GRID, linewidth=0.4, zorder=0)
    b.set_xlim(-0.05, 16.2)
    b.set_ylim(len(PUBLISHERS) - 0.4, -0.6)
    b.set_xticks([x + 0.5 for x in range(15)])
    b.set_xticklabels([str(x + 1) for x in range(15)], fontsize=6.6, color=INK)
    b.set_yticks([])
    b.set_xlabel("Number of studies", color=INK)
    b.tick_params(length=0)
    for side in ("top", "right", "left", "bottom"):
        b.spines[side].set_visible(False)
    b.set_title("(b) Publishers and venues (each block is one venue; its width is the number of studies)", fontsize=8, color=INK, loc="left", fontweight="bold")

    fig.subplots_adjust(left=0.165, right=0.995, top=0.965, bottom=0.065, hspace=0.30)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "bibliometrics.pdf")
    fig.savefig(out / "bibliometrics.png", dpi=300)
    print("written:", out / "bibliometrics.pdf", "| studies in (b):", sum(n for _, _, v in PUBLISHERS for _, n in v))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "figures")
