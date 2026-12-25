#!/usr/bin/env python3
"""Bubble chart of public weed datasets (Fig. "datasets_bubble" in main.tex).

x-axis : year of release
y-axis : number of images (log scale)
size   : number of annotated plant classes
colour : annotation type
ring   : dataset includes stem / aim-point annotations

Usage:  python3 plot_datasets_bubble.py [output_dir]      (default: ../figures)
Writes: datasets_bubble.pdf and datasets_bubble.png
Edit the DATASETS list below when the dataset table in main.tex changes.
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.colors import to_rgba

# name, year, images, plant classes, annotation type, stem annotations, label offset (points)
DATASETS = [
    ("CWFID",              2015,     60,  2, "Segmentation",   False, (0, 10)),
    ("Carrot-Weed",        2017,     39,  2, "Segmentation",   False, (0, 10)),
    ("Plant Seedlings*",   2017,    960, 12, "Classification", False, (-8, 13)),
    ("Sugar Beets 2016",   2017,  12340,  2, "Segmentation",   False, (-6, -11)),
    ("Joint stem detection", 2018, 1321,  3, "Segmentation",   True,  (22, -14)),
    ("WeedMap",            2018,  18746,  2, "Segmentation",   False, (0, 10)),
    ("DeepWeeds",          2019,  17509,  8, "Classification", False, (0, -13)),
    ("Food crops and weeds", 2020, 1118, 14, "Detection",      False, (0, 14)),
    ("CoFly-WeedDB",       2022,    201,  3, "Segmentation",   False, (0, 10)),
    ("CottonWeedDet12",    2022.6,  5648, 12, "Detection",     False, (-46, 0)),
    ("CropAndWeed",        2023,   8000, 74, "Segmentation",   True,  (0, 22)),
    ("CornWeed",           2023.35, 3574,  2, "Detection",     False, (0, -10)),
    ("PhenoBench",         2024,   2872,  2, "Segmentation",   False, (30, -1)),
    ("WSD",                2025,   7161,  4, "Detection",      True,  (0, -14)),
    ("CWD30",              2025, 219770, 30, "Classification", False, (-34, 0)),
]
# Datasets released in the same year are offset slightly along x to avoid overlap.
# Colour-blind-safe categorical colours (blue / orange / aqua)
COLOURS = {"Classification": "#2a78d6", "Detection": "#eb6834", "Segmentation": "#1baf7a"}
FILL_ALPHA = 0.35   # transparency of the bubble fill (0 = invisible, 1 = solid)
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"


def area(n_classes):
    """Marker area in points^2, increasing linearly with the number of classes."""
    return 40 + 9 * n_classes


def main(out_dir):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(7.0, 4.3))
    for name, year, images, classes, ann, stem, off in DATASETS:
        # light transparent fill with a thin solid outline in the same hue
        ax.scatter(year, images, s=area(classes), facecolor=to_rgba(COLOURS[ann], FILL_ALPHA),
                   edgecolor=COLOURS[ann], linewidth=1.0, zorder=3)
        if stem:  # outer ring marks stem / aim-point annotation
            ax.scatter(year, images, s=area(classes) + 90, facecolor="none",
                       edgecolor=INK, linewidth=1.0, zorder=4)
        ax.annotate(name, (year, images), xytext=off, textcoords="offset points",
                    ha="center", va="center", fontsize=7, color=INK, zorder=5)
    ax.set_yscale("log")
    ax.set_ylim(15, 9e5)
    ax.set_xlim(2014.2, 2025.9)
    ax.set_xticks(range(2015, 2026))
    ax.set_xlabel("Year of release", color=MUTED)
    ax.set_ylabel("Number of images (log scale)", color=MUTED)
    ax.grid(True, which="major", color=GRID, linewidth=0.6, zorder=0)
    ax.tick_params(colors=MUTED, length=0)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)

    handles = [Line2D([], [], marker="o", linestyle="", markersize=7, markerfacecolor=to_rgba(c, FILL_ALPHA),
                      markeredgecolor=c, label=k) for k, c in COLOURS.items()]
    handles.append(Line2D([], [], marker="o", linestyle="", markersize=9, markerfacecolor="none",
                          markeredgecolor=INK, label="Stem annotations"))
    leg1 = ax.legend(handles=handles, title="Annotation type", loc="upper left", frameon=False,
                     fontsize=7, title_fontsize=7, labelcolor=INK)
    ax.add_artist(leg1)
    size_handles = [ax.scatter([], [], s=area(n), facecolor=to_rgba("#8a8984", 0.25), edgecolor="#8a8984", linewidth=0.8, label=str(n))
                    for n in (2, 12, 30, 74)]
    ax.legend(handles=size_handles, title="Plant classes", loc="lower right",
              frameon=False, fontsize=7, title_fontsize=7, ncol=4, columnspacing=2.0,
              handletextpad=1.2, borderpad=1.2, labelcolor=INK)
    fig.tight_layout()
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "datasets_bubble.pdf")
    fig.savefig(out / "datasets_bubble.png", dpi=300)
    print("written:", out / "datasets_bubble.pdf", out / "datasets_bubble.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "figures")
