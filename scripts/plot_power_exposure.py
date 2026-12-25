#!/usr/bin/env python3
"""Nominal laser energy delivered per weed (Fig. "power_exposure" in main.tex).

One row per study that reports both a laser power and an exposure time per weed.
The bar shows the nominal energy E = power x exposure time (joules, log scale);
a wide bar spans the range that follows from a reported range of power or time.
Rows are ordered from the lowest to the highest energy.

Usage:  python3 plot_power_exposure.py [output_dir]      (default: ../figures)
Writes: power_exposure.pdf and power_exposure.png
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

# study, laser class, power low (W), power high (W), exposure low (s), exposure high (s)
STUDIES = [
    ("Czymmek 2026", "Thulium fibre", 200, 200, 0.05, 0.2),
    ("Wang 2025a (limit)", "Blue diode", 30, 30, 1, 1),
    ("Bian 2026 (static)", "Unspecified", 200, 200, 0.47, 0.47),
    ("Zhang 2026", "NIR diode", 75, 110, 0.05, 0.05),
    ("Hu 2024b (blue)", "Blue diode", 100, 100, 0.25, 0.25),
    ("Mwitta 2024", "Blue diode", 5, 5, 2, 2),

    ("Wane 2026", "Thulium fibre", 50, 50, 0.5, 0.5),

    ("Rakhmatulin 2020", "Blue diode", 5, 5, 6, 6),
    ("Malik 2026", "Blue diode", 60, 60, 0.5, 3),
    ("Coleman 2021", "NIR diode", 25, 25, 1, 60),
    ("Walsh 2025", "Blue diode", 97, 97, 0.5, 16),
]
COLS = {"Unspecified": "#72777a", "Blue diode": "#2a78d6", "NIR diode": "#eb6834", "Thulium fibre": "#1baf7a", "Diode": "#6250d6"}
FILL_ALPHA = 0.55
INK, MUTED, GRID = "#0b0b0b", "#0b0b0b", "#d9d8d3"
XMIN, XMAX = 0.5, 9000


def rng(lo, hi, unit):
    f = lambda v: f"{v:g}"
    return f"{f(lo)} {unit}" if lo == hi else f"{f(lo)}-{f(hi)} {unit}"


def tfmt(lo, hi):
    if hi < 1:
        return rng(round(lo * 1000), round(hi * 1000), "ms")
    return rng(lo, hi, "s")


def main(out_dir):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42})
    rows = sorted(STUDIES, key=lambda s: (s[2] * s[4] * s[3] * s[5]) ** 0.5)
    fig, ax = plt.subplots(figsize=(7.4, 0.34 * len(rows) + 1.0))
    trans = ax.get_yaxis_transform()
    cols = [(-1.15, "Study"), (-0.655, "Laser"), (-0.41, "Power"), (-0.215, "Exposure")]
    for x, head in cols:
        ax.text(x, -1, head, transform=trans, ha="left", va="center", fontsize=7, color=INK, fontweight="bold")
    ax.text(0.0, -1, "Nominal energy (J) = power (W) × exposure (s)", transform=trans, ha="left", va="center",
            fontsize=7, color=INK, fontweight="bold")
    ax.plot([-1.15, 1.0], [-0.5, -0.5], transform=trans, color=GRID, linewidth=0.8, clip_on=False)
    for x in (1, 10, 100, 1000):
        ax.axvline(x, color=GRID, linewidth=0.6, zorder=1)
    for y, (name, cls, p0, p1, t0, t1) in enumerate(rows):
        e0, e1 = p0 * t0, p1 * t1
        COL = COLS[cls]
        ax.scatter(-0.685, y, s=22, marker="s", color=COL, transform=trans, clip_on=False, zorder=3)
        for x, text in zip([c[0] for c in cols], [name, cls, rng(p0, p1, "W"), tfmt(t0, t1)]):
            ax.text(x, y, text, transform=trans, ha="left", va="center", fontsize=7, color=INK)
        # bar from the axis origin to the lower energy, hatched extension up to the higher energy
        ax.barh(y, e0 - XMIN, left=XMIN, height=0.52, color=to_rgba(COL, FILL_ALPHA), edgecolor=COL, linewidth=0.8, zorder=2)
        if e1 > e0:
            ax.barh(y, e1 - e0, left=e0, height=0.52, color=to_rgba(COL, 0.18), edgecolor=COL, linewidth=0.8,
                    linestyle=(0, (3, 2)), zorder=2)
        ax.annotate(rng(float(f"{e0:.3g}"), float(f"{e1:.3g}"), "J"), (e1, y), xytext=(6, 0), textcoords="offset points",
                    ha="left", va="center", fontsize=7, color=INK, zorder=4)
    ax.set_xscale("log")
    ax.set_xlim(XMIN, XMAX)
    ax.set_ylim(len(rows) - 0.4, -1.6)
    ax.set_yticks([])
    ax.set_xticks([1, 10, 100, 1000])
    ax.set_xticklabels(["1 J", "10 J", "100 J", "1000 J"], fontsize=7)
    ax.minorticks_off()
    ax.set_xlabel("Nominal energy per target", color=MUTED)
    ax.tick_params(colors=MUTED, length=0)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    fig.subplots_adjust(left=0.54, right=0.975, top=0.99, bottom=0.15)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "power_exposure.pdf")
    fig.savefig(out / "power_exposure.png", dpi=300)
    print("written:", out / "power_exposure.pdf")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "figures")
