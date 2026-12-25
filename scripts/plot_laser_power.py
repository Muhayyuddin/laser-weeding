#!/usr/bin/env python3
"""Laser power reported in the reviewed studies (Fig. "laser_power" in main.tex).

One row per study, grouped by class of laser source (ordered by wavelength).
x-axis : reported optical power in watts (log scale); a bar spans a reported range
right  : operating mode of the system, as text

Usage:  python3 plot_laser_power.py [output_dir]      (default: ../figures)
Writes: laser_power.pdf and laser_power.png
Edit the GROUPS list below when the overview table in main.tex changes.
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Rectangle

# class of source -> list of (study, power low (W), power high (W), operating mode)
GROUPS = [
    ("Blue diode (405-460 nm)", [
        ("Rakhmatulin 2020", 0.3, 5, "n.r."), ("Mwitta 2024", 5, 5, "static"), ("Wang 2025a", 30, 30, "static"),
        ("Hu 2026", 50, 50, "static and dynamic"), ("Malik 2026", 60, 60, "n.r."), ("Zhang 2026", 25, 110, "n.r."),
        ("Walsh 2025", 97, 97, "static"), ("Hu 2024b", 50, 100, "n.r."), ("GSP-YOLO 2026", 200, 200, "dynamic")]),
    ("Source type not specified", [
        ("Wang 2022", 90, 90, "static and dynamic"), ("Bian 2026", 200, 200, "static and dynamic")]),
    ("Near-infrared diode (808-990 nm)", [
        ("Coleman 2021", 25, 25, "static"), ("Zhang 2026", 25, 110, "n.r."),
        ("Hu 2024b", 50, 200, "n.r.")]),
    ("Fibre (about 1 um)", [
        ("Qin 2024", 100, 100, "static"), ("Cao 2026", 300, 300, "static")]),
    ("Thulium fibre (about 2 um)", [
        ("Czymmek 2024", 50, 50, "static"), ("Andreasen 2024a", 50, 50, "static"), ("Andreasen 2024b", 50, 50, "static"),
        ("Andreasen 2024c", 50, 50, "static"), ("Vargas F. 2025", 50, 50, "dynamic"),
        ("Wane 2026", 50, 50, "static and dynamic"), ("Czymmek 2026", 200, 200, "dynamic"), ("Krupanek 2024", 500, 500, "n.r.")]),
    ("CO2 (10.6 um)", [
        ("Sosnoskie 2025", 150, 150, "n.r."), ("Jin 2025", 180, 180, "n.r."),
        ("Marx 2012", 500, 500, "static and dynamic")]),
]
# one colour per class of source (the class is also given by the group heading)
COLS = ["#2a78d6", "#1a9bb0", "#eb6834", "#d99a00", "#1baf7a", "#6250d6"]
FILL_ALPHA = 0.55
INK, MUTED, GRID = "#0b0b0b", "#0b0b0b", "#d9d8d3"
XMIN, XMAX = 0.2, 1000
BANDS = [(XMIN, 10, "Low (below 10 W)"), (10, 100, "Medium (10-100 W)"), (100, XMAX, "High (above 100 W)")]


def fmt(lo, hi):
    f = lambda v: f"{v:g}"
    return f"{f(lo)} W" if lo == hi else f"{f(lo)}-{f(hi)} W"


def main(out_dir):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42})
    nrows = sum(len(g[1]) + 1 for g in GROUPS)
    fig, ax = plt.subplots(figsize=(7.4, 0.19 * nrows + 0.8))
    for i, (lo, hi, name) in enumerate(BANDS):
        if i % 2 == 1:
            ax.axvspan(lo, hi, color="#f3f1ec", zorder=0)
        ax.text((lo * hi) ** 0.5, -0.9, name, ha="center", va="center", fontsize=6.6, color=INK, fontweight="bold")
    for x in (1, 10, 100):
        ax.axvline(x, color=GRID, linewidth=0.6, zorder=1)
    y = 0
    trans = ax.get_yaxis_transform()
    for gi, (cls, studies) in enumerate(GROUPS):
        COL = COLS[gi]
        ax.plot([-0.31, -0.31], [y - 0.32, y + 0.32], transform=trans, color=COL, linewidth=3.2, solid_capstyle="butt", clip_on=False)
        ax.text(-0.295, y, cls, transform=trans, ha="left", va="center", fontsize=7.5, fontweight="bold", color=INK)
        ax.add_patch(Rectangle((-0.31, y - 0.5), 1.58, 1.0, transform=trans, facecolor=to_rgba(COL, 0.13), edgecolor="none",
                               clip_on=False, zorder=0.5))
        ax.plot([-0.31, 1.27], [y + 0.5, y + 0.5], transform=trans, color=GRID, linewidth=0.6, clip_on=False)
        y += 1
        for name, lo, hi, mode in studies:
            ax.text(-0.29, y, name, transform=trans, ha="left", va="center", fontsize=7, color=INK)
            if hi > lo:
                ax.plot([lo, hi], [y, y], color=COL, linewidth=5.5, alpha=0.45, solid_capstyle="round", zorder=2)
                ax.plot([lo, hi], [y, y], color=COL, linestyle="", marker="|", markersize=6, zorder=3)
            else:
                ax.scatter(lo, y, s=34, facecolor=to_rgba(COL, FILL_ALPHA), edgecolor=COL, linewidth=1.0, zorder=3)
            ax.annotate(fmt(lo, hi), (hi, y), xytext=(7, 0), textcoords="offset points", ha="left", va="center",
                        fontsize=6.5, color=MUTED, zorder=4)
            ax.text(1.06, y, mode, transform=trans, ha="left", va="center", fontsize=7,
                    color=INK)
            y += 1
    ax.text(1.06, -0.9, "Operating mode", transform=trans, ha="left", va="center", fontsize=7, color=INK, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(XMIN, XMAX)
    ax.set_ylim(y - 0.4, -1.5)
    ax.set_yticks([])
    ax.set_xticks([1, 10, 100, 1000])
    ax.set_xticklabels(["1 W", "10 W", "100 W", "1000 W"], fontsize=7)
    ax.minorticks_off()
    ax.set_xlabel("Reported laser power", color=MUTED)
    ax.tick_params(colors=MUTED, length=0)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    fig.subplots_adjust(left=0.26, right=0.80, top=0.99, bottom=0.10)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "laser_power.pdf")
    fig.savefig(out / "laser_power.png", dpi=300)
    print("written:", out / "laser_power.pdf", out / "laser_power.png")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "figures")
