#!/usr/bin/env python3
"""Vision-guided laser weeding as a closed loop (Fig. "process" in main.tex).

Six panels: image acquisition, crop and weed detection, target localization, tracking and dosing,
laser aiming and treatment, treatment verification. Panel 2 shows a procedurally generated top view of a
crop row (render_scene.py) with detection boxes; panels 4, 5 and the right half of 6 are drawn;
panels 1, 3 and 6 use computer-generated top views from render_scene.py (no photographs);
photographs of your own can be passed instead as optional arguments:

Usage:  python3 plot_process.py [output_dir] [field_photo] [weed_photo]
Writes: process.pdf and process.png
"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.patches import FancyBboxPatch, Ellipse, Rectangle, Circle, Polygon, FancyArrowPatch
from matplotlib.colors import to_rgba
from matplotlib.transforms import Bbox

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render_scene import render, render_rows, render_closeup
INK, GRID = "#0b0b0b", "#c9c8c3"
BLUE, ORANGE, GREEN, VIOLET, RED = "#2a78d6", "#eb6834", "#1baf7a", "#6250d6", "#d03b3b"
CROP, WEED, SOIL = "#2f8f4e", "#8fbf5a", "#e9dfd0"
FW, FH = 7.4, 4.75            # figure size in inches
PANEL_TINT = 0.0               # opacity of a light background tint inside each panel (0 = white panels)
BACKGROUND = "#eef2ee"         # light colour behind the panels ("white" for none)
PAD = 0.13                     # margin of background around the panels, in inches


def panel(fig, col, row, num, title, colour):
    """Rounded panel with numbered header; returns an axes in 0-1 panel coordinates below the header."""
    w, h, gx, gy, x0, y0 = 0.306, 0.455, 0.041, 0.075, 0.0, 0.0
    x = x0 + col * (w + gx)
    y = y0 + (1 - row) * (h + gy)
    bg = fig.add_axes([x, y, w, h]); bg.axis("off"); bg.set_xlim(0, 1); bg.set_ylim(0, 1)
    bg.add_patch(FancyBboxPatch((0.006, 0.008), 0.988, 0.984, boxstyle="round,pad=0,rounding_size=0.03",
                                facecolor=to_rgba(colour, PANEL_TINT) if PANEL_TINT else "white",
                                edgecolor=colour, linewidth=1.0, mutation_aspect=w * FW / (h * FH)))
    bg.plot([0.045, 0.955], [0.865, 0.865], color=colour, linewidth=0.7)      # thin rule under the title
    bg.text(0.045, 0.925, num, fontsize=8.5, fontweight="bold", color=colour, va="center", ha="left")
    bg.text(0.135, 0.925, title, fontsize=8.5, fontweight="bold", color=INK, va="center", ha="left")
    ax = fig.add_axes([x + 0.012, y + 0.02, w - 0.024, h * 0.86 - 0.03]); ax.axis("off")
    return ax, (x, y, w, h)


def photo(ax, img, extent, colour=GRID, k=2.087 / 1.716):
    """Show a photograph in the given extent, centre-cropped so that it is not distorted (k = x-to-y scale of the axes)."""
    x0, x1, y0, y1 = extent
    want = (x1 - x0) * k / (y1 - y0)                 # width / height of the box on paper
    h, w = img.shape[:2]
    if w / h > want:
        nw = int(round(h * want)); c0 = (w - nw) // 2; img = img[:, c0:c0 + nw]
    else:
        nh = int(round(w / want)); r0 = (h - nh) // 2; img = img[r0:r0 + nh]
    ax.imshow(img, extent=extent, aspect="auto", zorder=1)
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=colour, linewidth=0.7, zorder=2))


def crosshair(ax, x, y, r, colour=RED, lw=1.1, aspect=1.0):
    ax.add_patch(Ellipse((x, y), 2 * r, 2 * r * aspect, fill=False, edgecolor=colour, linewidth=lw, zorder=6))
    ax.plot([x - 1.7 * r, x + 1.7 * r], [y, y], color=colour, linewidth=lw * 0.8, zorder=6)
    ax.plot([x, x], [y - 1.7 * r * aspect, y + 1.7 * r * aspect], color=colour, linewidth=lw * 0.8, zorder=6)


def crop_top(ax, x, y, s, rot=0):
    """Maize seedling seen from above: four narrow leaves."""
    for k, (ang, ln) in enumerate([(20, 1.0), (200, 0.95), (110, 0.7), (290, 0.65)]):
        a = np.radians(ang + rot)
        ax.add_patch(Ellipse((x + 0.5 * ln * s * np.cos(a), y + 0.5 * ln * s * np.sin(a)), ln * s, 0.24 * s, angle=ang + rot,
                             facecolor=CROP, edgecolor="#1f6b37", linewidth=0.5, zorder=3))
    ax.add_patch(Circle((x, y), 0.07 * s, color="#1f6b37", zorder=4))


def weed_top(ax, x, y, s, rot=0):
    """Broadleaf weed seedling seen from above: two cotyledons and two true leaves."""
    for ang, ln, wd in [(0, 0.55, 0.36), (180, 0.55, 0.36), (90, 0.36, 0.26), (270, 0.36, 0.26)]:
        a = np.radians(ang + rot)
        ax.add_patch(Ellipse((x + 0.5 * ln * s * np.cos(a), y + 0.5 * ln * s * np.sin(a)), ln * s, wd * s, angle=ang + rot,
                             facecolor=WEED, edgecolor="#5c8f33", linewidth=0.5, zorder=3))
    ax.add_patch(Circle((x, y), 0.05 * s, color="#5c8f33", zorder=4))


def arrow(fig, p0, p1, colour=INK, style="-|>", ls="-", lw=1.1, rad=0.0):
    fig.add_artist(FancyArrowPatch(p0, p1, transform=fig.transFigure, arrowstyle=style, mutation_scale=9, color=colour,
                                   linewidth=lw, linestyle=ls, connectionstyle=f"arc3,rad={rad}", zorder=10))


def main(out_dir, field_path=None, weed_path=None):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "pdf.fonttype": 42})
    # all images are computer-generated illustrations (render_scene.py); photographs can be passed instead
    close, (sx, sy) = render_closeup()
    aim = (sx / close.shape[1], sy / close.shape[0])
    field = mpimg.imread(field_path) if field_path else render_rows()
    weed = mpimg.imread(weed_path) if weed_path else close
    fig = plt.figure(figsize=(FW, FH), facecolor=BACKGROUND)

    # ---------- 01 image acquisition
    ax, r1 = panel(fig, 0, 0, "1", "Image acquisition", BLUE)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    photo(ax, field, (0.0, 0.46, 0.30, 1.0))
    ax.add_patch(Rectangle((0.15, 0.44), 0.16, 0.24, fill=False, edgecolor="white", linewidth=1.1, linestyle=(0, (3, 2)), zorder=5))
    ax.text(0.23, 0.71, "field of view", color="white", fontsize=5.2, ha="center", va="bottom", zorder=5, fontweight="bold")
    # rover (side view) carrying a downward-looking camera and the laser unit
    K = 2.087 / 1.716                                  # x-to-y scale of this axes, to keep the wheels round
    gy = 0.41                                          # ground level
    ax.plot([0.52, 1.0], [gy, gy], color="#8a7a5a", linewidth=0.9)
    for wxc in (0.61, 0.89):
        ax.add_patch(Ellipse((wxc, gy + 0.062), 0.10, 0.10 * K, facecolor="#3c3c3c", edgecolor=INK, linewidth=0.6, zorder=4))
        ax.add_patch(Ellipse((wxc, gy + 0.062), 0.04, 0.04 * K, facecolor="#bdbdbd", edgecolor="none", zorder=5))
        ax.plot([wxc, wxc], [gy + 0.10, 0.74], color=INK, linewidth=1.6, zorder=3)
    ax.add_patch(FancyBboxPatch((0.57, 0.74), 0.36, 0.11, boxstyle="round,pad=0,rounding_size=0.015", facecolor="#dfe7f3",
                                edgecolor=INK, linewidth=0.8, zorder=4))
    ax.text(0.75, 0.795, "rover", fontsize=5.6, color=INK, ha="center", va="center", zorder=5)
    cxm, lxm = 0.69, 0.81
    ax.add_patch(Rectangle((cxm - 0.03, 0.675), 0.06, 0.065, facecolor=BLUE, edgecolor=INK, linewidth=0.6, zorder=4))
    ax.add_patch(Polygon([(cxm, 0.675), (cxm - 0.075, gy), (cxm + 0.075, gy)], closed=True, facecolor=to_rgba(BLUE, 0.13),
                         edgecolor=BLUE, linewidth=0.6, linestyle=(0, (3, 2)), zorder=2))
    ax.add_patch(Rectangle((lxm - 0.035, 0.675), 0.07, 0.065, facecolor=ORANGE, edgecolor=INK, linewidth=0.6, zorder=4))
    ax.plot([lxm, lxm + 0.012], [0.675, gy + 0.02], color=RED, linewidth=1.1, zorder=3)
    # plants on the ground: a crop plant and two weeds
    for px_, hgt, col in [(0.75, 0.13, "#1f6b37"), (cxm, 0.045, "#5c8f33"), (lxm + 0.012, 0.045, "#5c8f33")]:
        ax.plot([px_, px_], [gy, gy + hgt], color=col, linewidth=1.0, zorder=3)
        for sgn in (-1, 1):
            ax.add_patch(Ellipse((px_ + sgn * 0.022, gy + hgt), 0.045, 0.022 * K, angle=sgn * 25, facecolor=CROP if hgt > 0.1 else WEED,
                                 edgecolor=col, linewidth=0.4, zorder=3))
    ax.text(0.595, 0.69, "camera", fontsize=5.2, color=INK, ha="right", va="center")
    ax.text(0.905, 0.69, "laser", fontsize=5.2, color=INK, ha="left", va="center")
    ax.annotate("", xy=(0.90, 0.93), xytext=(0.60, 0.93), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8))
    ax.text(0.75, 0.965, "travel", fontsize=5.2, color=INK, ha="center", va="center")
    ax.text(0.0, 0.20, "a rover carries the camera and the laser", fontsize=6.2, color=INK, va="center")
    ax.text(0.0, 0.07, "over the crop row and images it from above", fontsize=6.2, color=INK, va="center")

    # ---------- 02 crop and weed detection (top view, as seen by the camera)
    ax, r2 = panel(fig, 1, 0, "2", "Crop and weed detection", BLUE)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.1); ax.set_aspect("auto")
    # procedurally generated top view of a crop row with weeds (render_scene.py), with detection boxes drawn on top
    SW, SH = 900, 588
    scene, boxes = render(SW, SH, seed=3)
    X0, X1, Y0, Y1 = 0.0, 10.0, 1.25, 6.1
    ax.imshow(scene, extent=(X0, X1, Y0, Y1), aspect="auto", zorder=1, interpolation="lanczos")
    ax.add_patch(Rectangle((X0, Y0), X1 - X0, Y1 - Y0, fill=False, edgecolor=GRID, linewidth=0.7, zorder=2))
    for kind, bx0, by0, bx1, by1 in boxes:
        col = "#52e07c" if kind == "crop" else "#ff5648"
        ux0, ux1 = X0 + bx0 / SW * (X1 - X0), X0 + bx1 / SW * (X1 - X0)
        uy1, uy0 = Y1 - by0 / SH * (Y1 - Y0), Y1 - by1 / SH * (Y1 - Y0)
        ax.add_patch(Rectangle((ux0, uy0), ux1 - ux0, uy1 - uy0, fill=False, edgecolor=col, linewidth=0.9, zorder=5))
        top = uy1 + 0.04 < Y1 - 0.42
        ax.text(ux0, uy1 if top else uy0, kind, fontsize=4.0, color=INK, va="bottom" if top else "top", ha="left", zorder=6,
                bbox=dict(boxstyle="square,pad=0.08", facecolor=col, edgecolor=col, linewidth=0.5))
    ax.text(0, 0.78, "a detector or segmenter separates crop,", fontsize=6.2, color=INK, va="center")
    ax.text(0, 0.27, "weed and soil in every frame", fontsize=6.2, color=INK, va="center")

    # ---------- 03 target localization
    ax, r3 = panel(fig, 2, 0, "3", "Target localization", BLUE)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    photo(ax, weed, (0.0, 0.42, 0.30, 1.0))
    crosshair(ax, 0.42 * aim[0], 0.30 + 0.70 * (1 - aim[1]), 0.035, aspect=1.45, lw=1.3)
    ax.text(0.21, 0.20, "aim point at the stem,", fontsize=6.2, color=INK, ha="center", va="center")
    ax.text(0.21, 0.07, "image frame (u, v)", fontsize=6.2, color=INK, ha="center", va="center")
    ax.annotate("", xy=(0.61, 0.62), xytext=(0.45, 0.62), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0))
    ax.text(0.53, 0.67, "camera-\nlaser\ncalibration", fontsize=5.2, color=INK, ha="center", va="bottom", linespacing=1.0)
    ox, oy = 0.71, 0.45
    for dx, dy, lab, ha, va in [(0.22, 0, "x", "left", "center"), (0, 0.44, "z", "center", "bottom"), (-0.09, -0.13, "y", "right", "top")]:
        ax.annotate("", xy=(ox + dx, oy + dy), xytext=(ox, oy), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0))
        ax.text(ox + dx * 1.04, oy + dy * 1.04, lab, fontsize=6.5, color=INK, ha=ha, va=va, style="italic")
    px, py = ox + 0.15, oy + 0.27
    ax.plot([px, px], [oy, py], color=RED, linewidth=0.7, linestyle=(0, (2, 2)))
    ax.plot([ox, px], [py, py], color=RED, linewidth=0.7, linestyle=(0, (2, 2)))
    crosshair(ax, px, py, 0.028, aspect=1.45)
    ax.text(0.80, 0.20, "same point,", fontsize=6.2, color=INK, ha="center", va="center")
    ax.text(0.80, 0.07, "laser frame (x, y, z)", fontsize=6.2, color=INK, ha="center", va="center")

    # ---------- 04 tracking and dosing (second row, right)
    ax, r4 = panel(fig, 2, 1, "4", "Tracking and dosing", ORANGE)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.annotate("", xy=(0.47, 0.37), xytext=(0.03, 0.37), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.8))
    ax.text(0.25, 0.335, "direction of travel", fontsize=5.2, color=INK, ha="center", va="center")
    for k, (x, y, a) in enumerate([(0.09, 0.80, 0.30), (0.22, 0.80, 0.55), (0.35, 0.80, 1.0)]):
        ax.add_patch(Ellipse((x, y), 0.07, 0.10, facecolor=to_rgba(WEED, a), edgecolor=to_rgba("#5c8f33", a), linewidth=0.6))
        ax.text(x, y - 0.115, f"t{k + 1}", fontsize=5.4, color=INK, ha="center", va="center", style="italic")
    ax.plot([0.09, 0.35], [0.80, 0.80], color=RED, linewidth=0.8, linestyle=(0, (2, 2)), zorder=0)
    ax.text(0.25, 0.93, "one weed, three frames", fontsize=5.4, color=INK, ha="center", va="center")
    ax.text(0.25, 0.52, "firing order: 7, 9, 4 ...", fontsize=5.6, color=INK, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=GRID, linewidth=0.6))
    ax.text(0.56, 0.94, "Dose per target", fontsize=6.8, color=INK, fontweight="bold", va="center")
    for k, (sym, lab) in enumerate([("P", "laser power"), ("t", "dwell time"), ("d", "spot diameter")]):
        yy = 0.80 - 0.135 * k
        ax.text(0.57, yy, sym, fontsize=8, color=ORANGE, fontweight="bold", va="center", style="italic")
        ax.text(0.65, yy, lab, fontsize=6.6, color=INK, va="center")
    ax.text(0.57, 0.385, "E = P t", fontsize=7.2, color=INK, va="center", style="italic",
            bbox=dict(boxstyle="round,pad=0.3", facecolor=to_rgba(ORANGE, 0.14), edgecolor=ORANGE, linewidth=0.7))
    ax.text(0.0, 0.20, "targets are tracked and scheduled; the", fontsize=6.2, color=INK, va="center")
    ax.text(0.0, 0.07, "dose follows species and growth stage", fontsize=6.2, color=INK, va="center")

    # ---------- 05 laser aiming and treatment (second row, centre)
    ax, r5 = panel(fig, 1, 1, "5", "Laser aiming and treatment", ORANGE)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.1)
    ax.plot([0.2, 9.8], [1.8, 1.8], color="#8a7a5a", linewidth=0.9)
    ax.add_patch(FancyBboxPatch((0.4, 4.55), 2.7, 1.05, boxstyle="round,pad=0,rounding_size=0.12", facecolor="#eceae6", edgecolor=INK, linewidth=0.8))
    ax.text(1.75, 5.08, "laser source", fontsize=5.8, color=INK, ha="center", va="center")
    mx, my = 6.0, 5.08
    ax.plot([mx - 0.45, mx + 0.45], [my + 0.32, my - 0.32], color=INK, linewidth=2.2, solid_capstyle="round", zorder=5)
    ax.text(mx + 0.6, my + 0.1, "beam steering\n(e.g. galvanometer\nmirrors)", fontsize=5.3, color=INK, ha="left", va="center", linespacing=1.0)
    wx, wy = 5.6, 1.8
    ax.plot([3.1, mx], [my, my], color=RED, linewidth=1.3, zorder=4)
    ax.plot([mx, wx], [my, wy + 0.25], color=RED, linewidth=1.3, zorder=4)
    # crop plant (side view), left untouched
    cx = 2.2
    ax.plot([cx, cx], [1.8, 3.45], color="#1f6b37", linewidth=1.6, solid_capstyle="round")
    for ang, ln, yb in [(35, 1.5, 2.5), (145, 1.4, 2.9), (60, 1.0, 3.4), (125, 0.9, 3.4)]:
        a = np.radians(ang)
        ax.add_patch(Ellipse((cx + 0.5 * ln * np.cos(a), yb + 0.5 * ln * np.sin(a) * 0.9), ln, 0.26, angle=np.degrees(np.arctan2(np.sin(a) * 0.9, np.cos(a))),
                             facecolor=CROP, edgecolor="#1f6b37", linewidth=0.5))
    ax.text(cx, 0.95, "crop", fontsize=5.8, color=INK, ha="center", va="center")
    # weed (side view) with the beam on the stem base
    ax.plot([wx, wx], [1.8, 2.45], color="#5c8f33", linewidth=1.3, solid_capstyle="round")
    for sgn in (-1, 1):
        ax.add_patch(Ellipse((wx + sgn * 0.42, 2.55), 0.8, 0.26, angle=sgn * 12, facecolor=WEED, edgecolor="#5c8f33", linewidth=0.5))
    ax.add_patch(Circle((wx, wy + 0.25), 0.16, facecolor=to_rgba(RED, 0.35), edgecolor=RED, linewidth=0.9, zorder=6))
    ax.text(wx + 0.3, 0.95, "weed, beam on the stem base", fontsize=5.8, color=INK, ha="center", va="center")
    ax.text(0, 0.27, "a safety interlock can inhibit firing at any time", fontsize=6.2, color=INK, va="center")

    # ---------- 06 treatment verification (second row, left)
    ax, r6 = panel(fig, 0, 1, "6", "Treatment verification", GREEN)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    photo(ax, weed, (0.0, 0.44, 0.36, 1.0))
    ax.text(0.22, 0.30, "before", fontsize=6.2, color=INK, ha="center", va="center")
    ax.annotate("", xy=(0.56, 0.68), xytext=(0.46, 0.68), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.0))
    # wilted weed after treatment (drawn): collapsed leaves and a scorched stem base
    bx, by = 0.79, 0.50
    ax.plot([bx, bx + 0.02, bx + 0.07], [by, by + 0.16, by + 0.20], color="#8a7a4a", linewidth=1.4, solid_capstyle="round")
    ax.add_patch(Ellipse((bx + 0.13, by + 0.13), 0.15, 0.055, angle=-50, facecolor="#b9b178", edgecolor="#8a7a4a", linewidth=0.5))
    ax.add_patch(Ellipse((bx - 0.04, by + 0.10), 0.14, 0.05, angle=60, facecolor="#b9b178", edgecolor="#8a7a4a", linewidth=0.5))
    ax.add_patch(Ellipse((bx, by + 0.005), 0.07, 0.035, facecolor="#4a3b2a", edgecolor="none"))
    ax.plot([0.60, 0.98], [by, by], color="#8a7a5a", linewidth=0.9)
    ax.text(0.79, 0.93, "illustration", fontsize=5.2, color=INK, ha="center", va="center", style="italic")
    ax.text(0.79, 0.30, "after", fontsize=6.2, color=INK, ha="center", va="center")
    ax.text(0.0, 0.17, "a post-shot image confirms the hit;", fontsize=6.2, color=INK, va="center")
    ax.text(0.0, 0.05, "missed weeds are queued again", fontsize=6.2, color=INK, va="center")

    # ---------- arrows between panels (serpentine) and the feedback loop
    def mid_r(r): return (r[0] + r[2], r[1] + r[3] / 2)
    def mid_l(r): return (r[0], r[1] + r[3] / 2)
    arrow(fig, (mid_r(r1)[0] + 0.004, mid_r(r1)[1]), (mid_l(r2)[0] - 0.004, mid_l(r2)[1]))
    arrow(fig, (mid_r(r2)[0] + 0.004, mid_r(r2)[1]), (mid_l(r3)[0] - 0.004, mid_l(r3)[1]))
    arrow(fig, (r3[0] + r3[2] / 2, r3[1] - 0.006), (r4[0] + r4[2] / 2, r4[1] + r4[3] + 0.006))
    arrow(fig, (mid_l(r4)[0] - 0.004, mid_l(r4)[1]), (mid_r(r5)[0] + 0.004, mid_r(r5)[1]))
    arrow(fig, (mid_l(r5)[0] - 0.004, mid_l(r5)[1]), (mid_r(r6)[0] + 0.004, mid_r(r6)[1]))
    arrow(fig, (r6[0] + r6[2] / 2, r6[1] + r6[3] + 0.006), (r1[0] + r1[2] / 2, r1[1] - 0.006), colour=GREEN, ls=(0, (4, 2)))
    fig.text(r1[0] + r1[2] / 2 + 0.012, (r6[1] + r6[3] + r1[1]) / 2, "next frame", fontsize=6.3, color=INK,
             va="center", ha="left")
    fig.text(r3[0] + r3[2] / 2 - 0.012, (r4[1] + r4[3] + r3[1]) / 2, "target coordinates", fontsize=6.3, color=INK,
             va="center", ha="right")
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    kw = dict(facecolor=BACKGROUND, bbox_inches=Bbox([[-PAD, -PAD], [FW + PAD, FH + PAD]]))
    fig.savefig(out / "process.pdf", dpi=400, **kw)
    fig.savefig(out / "process.png", dpi=300, **kw)
    print("written:", out / "process.pdf")


if __name__ == "__main__":
    a = sys.argv
    main(a[1] if len(a) > 1 else HERE.parent / "figures", a[2] if len(a) > 2 else None, a[3] if len(a) > 3 else None)
