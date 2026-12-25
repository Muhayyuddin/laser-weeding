#!/usr/bin/env python3
"""Operating wavelengths of weeding lasers on the absorption spectrum of water
(Fig. "laser_spectrum" in main.tex).

Top panel   : emission bands of the laser classes used in the reviewed studies
              (all on one line, named in a single-row legend),
              with the number of studies per class, the range of leaf-pigment
              absorption and the retinal hazard region (400-1400 nm).
Bottom panel: absorption coefficient of liquid water (Hale and Querry, 1973),
              with the 1/e penetration depth at each laser band.

Usage:  python3 plot_laser_spectrum.py [output_dir]      (default: ../figures)
Writes: laser_spectrum.pdf and laser_spectrum.png
"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Patch

# Absorption coefficient of liquid water, wavelength (nm) -> alpha (1/cm).
# Source: G. M. Hale and M. R. Querry, Appl. Opt. 12, 555-563 (1973), tabulated values.
WATER = [(300, 0.0067), (350, 0.00233), (400, 0.00058), (450, 0.00028), (500, 0.00025), (550, 0.00045),
         (600, 0.0023), (650, 0.0032), (700, 0.0060), (750, 0.026), (800, 0.020), (850, 0.043),
         (900, 0.068), (950, 0.39), (1000, 0.36), (1100, 0.17), (1200, 1.04), (1300, 1.11),
         (1400, 12.39), (1440, 28.8), (1500, 17.59), (1600, 6.72), (1700, 4.44), (1800, 8.03),
         (1900, 66.14), (1940, 119.83), (2000, 69.12), (2100, 26.93), (2200, 16.51), (2300, 22.40),
         (2400, 50.06), (2500, 90.48), (2600, 153.21), (2700, 884.3), (2800, 5161.2), (2900, 11613),
         (3000, 11394), (3200, 3628.6), (3400, 720.72), (3600, 179.77), (3800, 112.44), (4000, 144.51),
         (4500, 374.0), (5000, 312.0), (5500, 265.0), (6000, 2241.0), (6500, 758.0), (7000, 574.0),
         (8000, 539.0), (9000, 557.0), (10000, 638.0), (10500, 792.0), (11000, 1106.0), (12000, 2084.0)]

# name, band start (nm), band end (nm), number of reviewed studies, colour, row in the top panel,
# wavelength at which the penetration depth is annotated, annotation text, text offset (points)
LASERS = [
    ("Blue diode\n405-460 nm", 405, 460, 12, "#2a78d6", 2, 450, "~36 m", (34, -13)),
    ("NIR diode\n808-990 nm", 808, 990, 4, "#eb6834", 1, 900, "~15 cm", (-6, -24)),
    ("Fibre\n1060-1080 nm", 1060, 1080, 2, "#1baf7a", 2, 1100, "~6 cm", (20, -22)),
    ("Thulium fibre\n1908-2050 nm", 1908, 2050, 8, "#6250d6", 1, 1940, "~0.1 mm", (0, 14)),
    ("CO$_2$\n10.6 µm", 10400, 10800, 5, "#b97f00", 2, 10500, "~13 µm", (-4, 14)),
]
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"


def main(out_dir):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42})
    fig, (top, ax) = plt.subplots(2, 1, figsize=(7.4, 4.9), sharex=True,
                                  gridspec_kw={"height_ratios": [0.8, 2.2], "hspace": 0.06})
    lam = np.array([w for w, _ in WATER], dtype=float)
    alpha = np.array([a for _, a in WATER], dtype=float)

    # ---- top panel: laser bands, pigment absorption range, retinal hazard region
    top.set_ylim(-0.6, 2.75)
    top.axvspan(400, 1400, ymin=0.0, ymax=0.16, color=to_rgba("#d03b3b", 0.16), lw=0)
    top.text(750, -0.28, "Retinal hazard region (400-1400 nm)", ha="center", va="center", fontsize=6.5, color="#9a2424")
    top.axvspan(400, 700, ymin=0.16, ymax=0.30, color=to_rgba("#1baf7a", 0.18), lw=0)
    top.text(530, 0.27, "Leaf pigments absorb", ha="center", va="center", fontsize=6.5, color="#11714f")
    top.text(2400, -0.28, "Absorbed in cornea and anterior eye (> 1400 nm)", ha="left", va="center",
             fontsize=6.5, color=MUTED)
    handles = []
    for name, lo, hi, n, col, row, *_ in LASERS:
        # all emission bands on one line; names go into a single-row legend above
        top.barh(1.05, hi - lo, left=lo, height=0.55, color=to_rgba(col, 0.45), edgecolor=col, linewidth=1.0, zorder=3)
        title, band = name.split("\n")
        handles.append(Patch(facecolor=to_rgba(col, 0.45), edgecolor=col, linewidth=1.0,
                             label=f"{title} (n = {n})\n{band}"))
    top.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.0), ncol=len(handles), frameon=False,
               fontsize=6.8, labelcolor=INK, handlelength=1.2, handleheight=1.2, columnspacing=1.6,
               handletextpad=0.5, borderaxespad=0.0)
    top.set_yticks([])
    top.tick_params(length=0)
    for side in ("top", "right", "left", "bottom"):
        top.spines[side].set_visible(False)

    # ---- bottom panel: absorption coefficient of water
    for name, lo, hi, n, col, row, wl, depth, off in LASERS:
        ax.axvspan(lo, hi, color=to_rgba(col, 0.22), lw=0, zorder=1)
        a = float(np.exp(np.interp(np.log(wl), np.log(lam), np.log(alpha))))
        ax.scatter([wl], [a], s=26, facecolor=to_rgba(col, 0.5), edgecolor=col, linewidth=1.0, zorder=4)
        ax.annotate("1/α " + depth, (wl, a), xytext=off, textcoords="offset points",
                    ha="center", va="center", fontsize=6.8, color=INK, zorder=5,
                    arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.5, shrinkA=1, shrinkB=3))
    ax.plot(lam, alpha, color="#33322f", linewidth=1.6, zorder=3)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(300, 12500); ax.set_ylim(3e-5, 5e4)
    ticks = [300, 400, 500, 700, 1000, 1400, 2000, 3000, 5000, 7000, 10000]
    ax.set_xticks(ticks); ax.set_xticklabels([f"{t / 1000:g}" for t in ticks])
    ax.minorticks_off()
    ax.set_xlabel("Wavelength (µm, log scale)", color=MUTED)
    ax.set_ylabel("Absorption coefficient of water, α (cm$^{-1}$)", color=MUTED)
    ax.grid(True, which="major", color=GRID, linewidth=0.6, zorder=0)
    ax.tick_params(colors=MUTED, length=0)
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.text(0.985, 0.06, "Water absorption: Hale and Querry (1973)", transform=ax.transAxes, ha="right",
            va="bottom", fontsize=6.5, color=MUTED)

    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "laser_spectrum.pdf", bbox_inches="tight", pad_inches=0.04)
    fig.savefig(out / "laser_spectrum.png", dpi=300, bbox_inches="tight", pad_inches=0.04)
    print("written:", out / "laser_spectrum.pdf")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "figures")
