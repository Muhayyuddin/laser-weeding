#!/usr/bin/env python3
"""Crops addressed by the reviewed laser-weeding studies (Fig. "crops" in main.tex).

One row per crop group; every study is drawn as a labelled tile, so the length of a
row gives the number of studies and the tiles show which studies they are.
A study that reports several crops appears once in each corresponding row.

Usage:  python3 plot_crops.py [output_dir]      (default: ../figures)
Writes: crops.pdf and crops.png
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import FancyBboxPatch

GREEN, AMBER, VIOLET, BLUE, GREY, SLATE = "#1baf7a", "#d99a00", "#6250d6", "#2a78d6", "#8a8984", "#eb6834"
# crop group, colour (crop category), list of (study, detail shown on the second line of the tile)
ROWS = [
    ("Lettuce", GREEN, [("Hu 2024a", ""), ("Hu 2024b", ""), ("Jin 2025", "with cotton"), ("Wang 2025a", ""),
                        ("GSP-YOLO 2026", "with oilseed rape"), ("Hu 2026", ""), ("Wane 2026", "")]),
    ("Maize and sweet corn", AMBER, [("Zhu 2022", ""), ("Du 2024", ""), ("Zhu 2024", ""), ("Krupanek 2024", "cereals, sugar beet"),
                                     ("Zhao L. 2025", ""), ("Liu 2025", "soybean, mung bean"), ("Zhang 2026", "sweet corn")]),
    ("Other vegetables\nand strawberry", GREEN, [("Rakhmatulin 2020", "tomato"), ("Fatima 2023", "gourds, okra"), ("Zhao P. 2025", "strawberry"),
                                               ("Gao 2026", "cabbage"), ("Malik 2026", "onion")]),
    ("Carrot, beet,\nspinach, pea", GREEN, [("Czymmek 2024", "carrot"), ("Sosnoskie 2025", "beet, pea, spinach"),
                                          ("Czymmek 2026", "carrot, beet")]),
    ("Medicinal and\nornamental crops", VIOLET, [("Xu 2024", "Dictamnus"), ("Xu 2025", "lily"), ("Cao 2026", "Salvia")]),
    ("Cotton", AMBER, [("Mwitta 2024", ""), ("Jin 2025", "with lettuce"), ("Bian 2026", "")]),
    ("Oilseed rape", AMBER, [("Qin 2024", ""), ("GSP-YOLO 2026", "with lettuce")]),
    ("Multiple crops", BLUE, [("Bajraktari 2025", "several fields"), ("Vargas F. 2025", "16 crops")]),
    ("Crop not reported", GREY, [("Marx 2012", ""), ("Xiong 2017", ""), ("Wang 2022", ""), ("Wang 2025b", ""),
                                 ("Moeinnia 2026", ""), ("Usama 2025", ""), ("Arsa 2023", "")]),
    ("No crop (dose-\nresponse experiments)", SLATE, [("Heisel 2001", ""), ("W\u00f6ltjen 2008", ""), ("Coleman 2021", ""), ("Andreasen 2024a", ""),
                                                       ("Andreasen 2024b", ""), ("Andreasen 2024c", "weed seeds"), ("Walsh 2025", "")]),
]
LEGEND = [(GREEN, "Vegetables and strawberry"), (AMBER, "Arable field crops"), (VIOLET, "Medicinal and ornamental"),
          (BLUE, "Multiple crops"), (GREY, "Not reported"), (SLATE, "No crop")]
INK, GRID = "#0b0b0b", "#d9d8d3"
TW, TH = 0.94, 0.74     # tile width and height in axis units (tile pitch is 1 x 1)


def main(out_dir):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42})
    nmax = max(len(r[2]) for r in ROWS)
    fig, ax = plt.subplots(figsize=(7.4, 0.50 * len(ROWS) + 0.75))
    for y, (crop, col, studies) in enumerate(ROWS):
        ax.text(-0.15, y, crop, ha="right", va="center", fontsize=7.5, color=INK, fontweight="bold", linespacing=1.05)
        for x, (name, detail) in enumerate(studies):
            ax.add_patch(FancyBboxPatch((x + (1 - TW) / 2, y - TH / 2), TW, TH, boxstyle="round,pad=0,rounding_size=0.06",
                                        facecolor=to_rgba(col, 0.30), edgecolor=col, linewidth=0.9))
            if detail:
                ax.text(x + 0.5, y - 0.13, name, ha="center", va="center", fontsize=5.7, color=INK)
                ax.text(x + 0.5, y + 0.16, detail, ha="center", va="center", fontsize=4.7, color=INK, style="italic")
            else:
                ax.text(x + 0.5, y, name, ha="center", va="center", fontsize=5.7, color=INK)
        ax.text(len(studies) + 0.12, y, f"{len(studies)}", ha="left", va="center", fontsize=8, color=INK, fontweight="bold")
    for x in range(nmax + 1):
        ax.plot([x, x], [-0.5, len(ROWS) - 0.5], color=GRID, linewidth=0.5, zorder=0)
    ax.set_xlim(-0.02, nmax + 0.5)
    ax.set_ylim(len(ROWS) - 0.45, -0.55)
    ax.set_xticks([x + 0.5 for x in range(nmax)])
    ax.set_xticklabels([str(x + 1) for x in range(nmax)], fontsize=7, color=INK)
    ax.set_yticks([])
    ax.set_xlabel("Number of studies", color=INK)
    ax.tick_params(length=0)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=to_rgba(c, 0.30), edgecolor=c, linewidth=0.9, label=l) for c, l in LEGEND]
    fig.legend(handles=handles, loc="upper center", ncol=6, frameon=False, fontsize=6.3, labelcolor=INK,
               handlelength=1.1, handleheight=0.9, columnspacing=1.4, bbox_to_anchor=(0.56, 1.0))
    fig.subplots_adjust(left=0.19, right=0.995, top=0.94, bottom=0.115)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "crops.pdf")
    fig.savefig(out / "crops.png", dpi=300)
    print("written:", out / "crops.pdf")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "figures")
