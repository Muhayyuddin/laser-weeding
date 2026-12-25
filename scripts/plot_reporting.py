#!/usr/bin/env python3
"""Reporting completeness of the reviewed studies (Fig. "reporting" in main.tex).

Matrix of the 44 studies (columns) against eight items (rows): a filled cell means that the
study reports the item, an empty cell that it does not, and a hatched cell that the item does not
apply (detection module, detection performance and crop in the seven dose-response experiments). Bars on the right give the number of
studies that report each item; the bottom row gives the number of items reported by each study.
The matrix is derived from the overview, crop/weed and performance tables of main.tex:
only the studies that do NOT report an item are listed below.

Usage:  python3 plot_reporting.py [output_dir]      (default: ../figures)
Writes: reporting.pdf and reporting.png
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Rectangle

STUDIES = ["Heisel 2001", "W\u00f6ltjen 2008", "Marx 2012", "Xiong 2017", "Rakhmatulin 2020", "Coleman 2021", "Zhu 2022", "Wang 2022",
           "Fatima 2023", "Arsa 2023", "Mwitta 2024", "Qin 2024", "Andreasen 2024a", "Andreasen 2024b", "Andreasen 2024c",
           "Du 2024", "Zhu 2024", "Hu 2024a", "Hu 2024b", "Xu 2024", "Czymmek 2024", "Krupanek 2024", "Zhao P. 2025", "Liu 2025",
           "Bajraktari 2025", "Xu 2025", "Jin 2025", "Wang 2025a", "Vargas F. 2025", "Zhao L. 2025", "Wang 2025b", "Sosnoskie 2025", "Usama 2025",
           "Walsh 2025", "Bian 2026",
           "Wane 2026", "Hu 2026", "Cao 2026", "Moeinnia 2026", "Czymmek 2026", "Malik 2026", "Gao 2026", "Zhang 2026",
           "GSP-YOLO 2026"]
BLUE, GREEN, ORANGE, VIOLET = "#2a78d6", "#1baf7a", "#eb6834", "#6250d6"
# dose-response experiments: the detection module, detection performance and crop do not apply to them
DOSE = ["Heisel 2001", "W\u00f6ltjen 2008", "Coleman 2021", "Andreasen 2024a", "Andreasen 2024b", "Andreasen 2024c", "Walsh 2025"]
NA_ITEMS = ["Detection method", "Detection performance", "Crop"]
# item, group colour, studies that do NOT report it
ITEMS = [
    ("Detection method", BLUE, ["Hu 2024b", "Marx 2012", "Wang 2022", "Wang 2025b", "Krupanek 2024"]),
    ("Detection performance", BLUE, ["Wane 2026", "Xiong 2017", "Hu 2026", "Malik 2026", "Hu 2024b", "Wang 2025b",
                                     "Krupanek 2024", "Sosnoskie 2025", "Wang 2022"]),
    ("Crop", GREEN, ["Usama 2025", "Xiong 2017", "Moeinnia 2026", "Marx 2012", "Wang 2022", "Wang 2025b", "Arsa 2023"]),
    ("Weed taxa or groups", GREEN, ["Usama 2025", "Zhao P. 2025", "Xiong 2017", "Liu 2025", "Xu 2025", "Du 2024", "Zhu 2024",
                             "Wang 2022", "Zhao L. 2025", "Krupanek 2024", "Arsa 2023", "Bian 2026"]),
    ("Laser type", ORANGE, ["Bajraktari 2025", "Moeinnia 2026", "Wang 2025b", "Gao 2026", "Liu 2025", "Fatima 2023", "Xu 2025", "Zhu 2024", "Hu 2024a", "Wang 2022", "Zhao L. 2025",
                            "Xu 2024", "Zhao P. 2025", "Arsa 2023", "Bian 2026"]),
    ("Laser power or energy", ORANGE, ["Usama 2025", "Moeinnia 2026", "Wang 2025b", "Gao 2026", "Liu 2025", "Bajraktari 2025", "Fatima 2023", "Xu 2025", "Du 2024", "Hu 2024a",
                                       "Zhao L. 2025", "Xu 2024", "Zhao P. 2025", "Xiong 2017", "Arsa 2023", "Zhu 2024",
                                       "W\u00f6ltjen 2008"]),
    ("Operating mode", ORANGE, ["Liu 2025", "Bajraktari 2025", "Fatima 2023", "Xu 2025", "Jin 2025",
                                "Rakhmatulin 2020", "Malik 2026", "Zhu 2024", "Hu 2024a", "Hu 2024b", "Zhang 2026",
                                "Zhao L. 2025", "Xu 2024", "Krupanek 2024", "Sosnoskie 2025", "Arsa 2023"]),
    ("Outcome or timing", VIOLET, ["Zhu 2024", "Bajraktari 2025", "Fatima 2023", "Jin 2025", "Hu 2024a",
                                       "Zhao L. 2025", "Xu 2024", "Arsa 2023"]),
]
LEGEND = [(BLUE, "Perception"), (GREEN, "Crop and weed"), (ORANGE, "Laser"), (VIOLET, "Outcome")]
INK, GRID = "#0b0b0b", "#c9c8c3"


def main(out_dir):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42, "hatch.linewidth": 0.5})
    for _, _, miss in ITEMS:
        assert all(m in STUDIES for m in miss) and len(set(miss)) == len(miss)
    na = lambda s, item: s in DOSE and item in NA_ITEMS
    score = {s: sum(s not in miss and not na(s, item) for item, _, miss in ITEMS) for s in STUDIES}
    appl = {s: sum(not na(s, item) for item, _, _ in ITEMS) for s in STUDIES}
    # studies to which all items apply first (most complete first, then chronological), dose-response experiments last
    order = sorted(STUDIES, key=lambda s: (s in DOSE, -score[s], STUDIES.index(s)))
    n, m = len(order), len(ITEMS)
    fig, ax = plt.subplots(figsize=(7.4, 3.7))
    x0, bw = n + 0.6, 9.0
    for r, (item, col, miss) in enumerate(ITEMS):
        ax.text(-0.75, r, item, ha="right", va="center", fontsize=7.2, color=INK)
        for c, s in enumerate(order):
            if na(s, item):
                ax.add_patch(Rectangle((c - 0.42, r - 0.40), 0.84, 0.80, facecolor="#efeeea", edgecolor=GRID, linewidth=0.6,
                                       hatch="////"))
                continue
            rep = s not in miss
            ax.add_patch(Rectangle((c - 0.42, r - 0.40), 0.84, 0.80, facecolor=to_rgba(col, 0.55) if rep else "white",
                                   edgecolor=col if rep else GRID, linewidth=0.7))
        den = sum(not na(s, item) for s in STUDIES)
        k = den - len(miss)
        ax.add_patch(Rectangle((x0, r - 0.30), bw, 0.60, facecolor="white", edgecolor=GRID, linewidth=0.6))
        ax.add_patch(Rectangle((x0, r - 0.30), bw * k / den, 0.60, facecolor=to_rgba(col, 0.55), edgecolor=col, linewidth=0.8))
        ax.text(x0 + bw + 0.4, r, f"{k}/{den} ({100 * k / den:.0f}%)", ha="left", va="center", fontsize=6.8, color=INK)
    for c, s in enumerate(order):
        ax.text(c, -0.65, s, rotation=90, ha="center", va="bottom", fontsize=5.6, color=INK)
        ax.text(c, m - 0.15, str(score[s]), ha="center", va="center", fontsize=5.8, color=INK, fontweight="bold")
    nd = len(DOSE)
    ax.plot([n - nd - 0.5, n - nd - 0.5], [-0.55, m + 0.2], color=INK, linewidth=0.6, linestyle=(0, (3, 2)))
    ax.text(n - nd / 2 - 0.5, m + 0.75, "dose-response\nexperiments (of 5)", ha="center", va="center", fontsize=5.8, color=INK,
            linespacing=1.0)
    ax.text((n - nd) / 2 - 0.5, m + 0.75, "studies to which all eight items apply", ha="center", va="center", fontsize=5.8, color=INK)
    ax.text(-0.75, m - 0.15, "Items reported", ha="right", va="center", fontsize=7.2, color=INK, fontweight="bold")
    ax.text(x0, -0.65, "Studies reporting\nthe item", ha="left", va="bottom", fontsize=6.8, color=INK, fontweight="bold",
            linespacing=1.05)
    ax.set_xlim(-0.6, n + 17.5)
    ax.set_ylim(m + 1.25, -4.6)
    ax.axis("off")
    handles = [Rectangle((0, 0), 1, 1, facecolor=to_rgba(c, 0.55), edgecolor=c, linewidth=0.8, label=l) for c, l in LEGEND]
    handles.append(Rectangle((0, 0), 1, 1, facecolor="white", edgecolor=GRID, linewidth=0.8, label="Unavailable"))
    handles.append(Rectangle((0, 0), 1, 1, facecolor="#efeeea", edgecolor=GRID, linewidth=0.6, hatch="////", label="Not applicable"))
    fig.legend(handles=handles, loc="lower center", ncol=6, frameon=False, fontsize=6.8, labelcolor=INK, handlelength=1.0,
               handleheight=0.9, columnspacing=1.4, bbox_to_anchor=(0.55, 0.0))
    fig.subplots_adjust(left=0.165, right=0.995, top=0.995, bottom=0.07)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "reporting.pdf")
    fig.savefig(out / "reporting.png", dpi=300)
    full = sum(1 for s in STUDIES if s not in DOSE and score[s] == 8)
    low = sum(1 for s in STUDIES if s not in DOSE and score[s] <= 4)
    print("written:", out / "reporting.pdf", "| all eight:", full, "| four or fewer:", low,
          "| dose studies complete:", sum(1 for s in DOSE if score[s] == appl[s]))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "figures")
