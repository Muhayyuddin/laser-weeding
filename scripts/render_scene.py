#!/usr/bin/env python3
"""Synthetic top-view image of a crop row with weeds, used in panel 2 of the process figure.

The image is generated procedurally (soil texture, maize-like seedlings, broadleaf and grass weeds) so that the
figure does not depend on a photograph. It is an illustration, not a photograph and not the output of a detector.
render(width, height, seed) returns (RGB uint8 array, list of (kind, x0, y0, x1, y1) boxes in pixels).
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter

SS = 3   # supersampling factor


def _soil(w, h, rng):
    n = sum(wt * gaussian_filter(rng.standard_normal((h, w)), s) * s for s, wt in [(1, 0.55), (3, 0.9), (9, 1.0), (30, 0.8)])
    n = (n - n.min()) / (n.max() - n.min())
    dark, light = np.array([62, 46, 36.0]), np.array([146, 120, 98.0])
    img = dark + (light - dark) * n[..., None] ** 1.15
    return np.clip(img + rng.normal(0, 5, (h, w, 1)), 0, 255)


def _leaf(cx, cy, ang, length, width, bend, n=26, tip=1.0):
    """Outline of a tapered, slightly curved leaf starting at (cx, cy)."""
    t = np.linspace(0, 1, n)
    a = np.radians(ang) + bend * t ** 1.5
    dx, dy = np.cos(a), np.sin(a)
    x = cx + np.cumsum(dx) * length / n
    y = cy + np.cumsum(dy) * length / n
    half = width * np.sin(np.pi * np.clip(t, 0, 1) ** 0.75) ** 0.85 * (1 - 0.25 * t * tip)
    nx, ny = -dy, dx
    left = np.c_[x + nx * half, y + ny * half]
    right = np.c_[x - nx * half, y - ny * half][::-1]
    return np.vstack([left, right]), np.c_[x, y]


def render(width=900, height=588, seed=3):
    rng = np.random.default_rng(seed)
    W, H = width * SS, height * SS
    soil = _soil(width, height, rng)
    base = Image.fromarray(soil.astype(np.uint8)).resize((W, H), Image.BICUBIC)
    d = ImageDraw.Draw(base, "RGBA")
    for _ in range(170):                                   # crop residue: short pale straws
        x, y, L, a = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(10, 46) * SS / 3, rng.uniform(0, np.pi)
        c = int(rng.uniform(150, 205))
        d.line([(x, y), (x + L * np.cos(a), y + L * np.sin(a))], fill=(c, c - 12, c - 40, int(rng.uniform(70, 150))), width=int(rng.uniform(1, 3) * SS / 2) + 1)
    for _ in range(260):                                   # small clods and stones
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 5.5) * SS
        g = int(rng.uniform(95, 165))
        d.ellipse([x - r + 2, y - r * 0.8 + 3, x + r + 2, y + r * 0.8 + 3], fill=(20, 14, 10, 90))
        d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=(g, g - 18, g - 34, 200))

    shadow = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(shadow)
    plants = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dp = ImageDraw.Draw(plants)
    boxes = []

    def put(poly, mid, fill, rib, off=(7, 9)):
        ds.polygon([(px + off[0] * SS / 3 * 1.6, py + off[1] * SS / 3 * 1.6) for px, py in poly], fill=150)
        dp.polygon([tuple(p) for p in poly], fill=fill, outline=tuple(int(c * 0.72) for c in fill[:3]) + (255,))
        dp.line([tuple(p) for p in mid[1:-2]], fill=rib, width=max(1, int(SS * 0.9)))

    def bbox(polys, kind, pad):
        pts = np.vstack(polys)
        x0, y0 = pts.min(0) - pad * SS; x1, y1 = pts.max(0) + pad * SS
        boxes.append((kind, max(x0, 2 * SS) / SS, max(y0, 2 * SS) / SS, min(x1, W - 2 * SS) / SS, min(y1, H - 2 * SS) / SS))

    row_y = H * 0.50
    for k, fx in enumerate([0.17, 0.50, 0.83]):            # maize-like crop seedlings in a row
        cx, cy = W * fx + rng.normal(0, 6 * SS), row_y + rng.normal(0, 8 * SS)
        rot = rng.uniform(0, 360); polys = []
        for j, (da, ln, wd) in enumerate([(0, 1.0, 1.0), (172, 0.95, 0.95), (95, 0.62, 0.8), (265, 0.55, 0.75), (40, 0.30, 0.6)]):
            L = ln * rng.uniform(112, 128) * SS; g = int(rng.uniform(112, 138))
            poly, mid = _leaf(cx, cy, rot + da + rng.normal(0, 8), L, wd * 15.5 * SS, rng.uniform(-0.55, 0.55))
            put(poly, mid, (int(g * 0.46), int(g * 0.95), int(g * 0.36), 255), (158, 196, 122, 230)); polys.append(poly)
        dp.ellipse([cx - 6 * SS, cy - 6 * SS, cx + 6 * SS, cy + 6 * SS], fill=(40, 96, 44, 255))
        bbox(polys, "crop", 5)

    weed_xy = [(0.335, 0.20), (0.33, 0.82), (0.665, 0.83), (0.675, 0.17), (0.93, 0.84), (0.055, 0.14)]
    for k, (fx, fy) in enumerate(weed_xy):                 # broadleaf weed seedlings at different growth stages
        cx, cy = W * fx, H * fy
        rot = rng.uniform(0, 360); s = rng.uniform(0.75, 1.15) * SS; polys = []
        hue = rng.uniform(0.9, 1.1)
        for da, ln, wd in [(0, 30, 11), (180, 30, 11)]:    # cotyledons
            poly, mid = _leaf(cx, cy, rot + da, ln * s, wd * s, rng.uniform(-0.2, 0.2), tip=0.2)
            put(poly, mid, (int(116 * hue), int(152 * hue), 84, 255), (176, 206, 142, 220), off=(4, 5)); polys.append(poly)
        for da, ln, wd in [(90, 40, 17), (270, 37, 16)] + ([(45, 24, 11), (225, 22, 10)] if k % 2 == 0 else []):   # true leaves
            poly, mid = _leaf(cx, cy, rot + da + rng.normal(0, 7), ln * s, wd * s, rng.uniform(-0.3, 0.3), tip=0.6)
            put(poly, mid, (int(84 * hue), int(132 * hue), 66, 255), (150, 190, 120, 220), off=(4, 5)); polys.append(poly)
        bbox(polys, "weed", 4)
    cx, cy = W * 0.50, H * 0.13                            # one grass weed
    polys = []
    for da in (15, 140, 255, 320):
        poly, mid = _leaf(cx, cy, da, rng.uniform(34, 50) * SS, 3.4 * SS, rng.uniform(-0.6, 0.6))
        put(poly, mid, (86, 150, 70, 255), (160, 205, 130, 200), off=(3, 4)); polys.append(poly)
    bbox(polys, "weed", 4)

    shadow = shadow.filter(ImageFilter.GaussianBlur(4.5 * SS / 3 * 1.6))
    black = Image.new("RGBA", (W, H), (12, 8, 6, 255))
    base = base.convert("RGBA")
    base.paste(black, (0, 0), shadow.point(lambda v: int(v * 0.62)))
    base.alpha_composite(plants)
    out = base.convert("RGB").resize((width, height), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.55))
    arr = np.asarray(out).astype(float)
    arr += rng.normal(0, 3.0, arr.shape[:2] + (1,))        # sensor grain
    yy, xx = np.mgrid[0:height, 0:width]
    vig = 1 - 0.16 * (((xx - width / 2) / (width / 2)) ** 2 + ((yy - height / 2) / (height / 2)) ** 2)
    return np.clip(arr * vig[..., None], 0, 255).astype(np.uint8), boxes


def _plant_canvas(width, height, rng, residue, clods):
    W, H = width * SS, height * SS
    base = Image.fromarray(_soil(width, height, rng).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    d = ImageDraw.Draw(base, "RGBA")
    for _ in range(residue):
        x, y, L, a = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(10, 46) * SS / 3, rng.uniform(0, np.pi)
        c = int(rng.uniform(150, 205))
        d.line([(x, y), (x + L * np.cos(a), y + L * np.sin(a))], fill=(c, c - 12, c - 40, int(rng.uniform(70, 150))), width=SS)
    for _ in range(clods):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 5.5) * SS
        g = int(rng.uniform(95, 165))
        d.ellipse([x - r + 2, y - r * 0.8 + 3, x + r + 2, y + r * 0.8 + 3], fill=(20, 14, 10, 90))
        d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=(g, g - 18, g - 34, 200))
    return base, Image.new("L", (W, H), 0), Image.new("RGBA", (W, H), (0, 0, 0, 0))


def _finish(base, shadow, plants, width, height, rng, blur=4.5, vignette=0.16):
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur * SS / 3 * 1.6))
    base = base.convert("RGBA")
    base.paste(Image.new("RGBA", base.size, (12, 8, 6, 255)), (0, 0), shadow.point(lambda v: int(v * 0.62)))
    base.alpha_composite(plants)
    out = base.convert("RGB").resize((width, height), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.55))
    arr = np.asarray(out).astype(float) + rng.normal(0, 3.0, (height, width, 1))
    yy, xx = np.mgrid[0:height, 0:width]
    vig = 1 - vignette * (((xx - width / 2) / (width / 2)) ** 2 + ((yy - height / 2) / (height / 2)) ** 2)
    return np.clip(arr * vig[..., None], 0, 255).astype(np.uint8)


def _draw(ds, dp, poly, mid, fill, rib, off):
    ds.polygon([(px + off * 1.6 * SS / 3 * 4, py + off * 1.6 * SS / 3 * 5) for px, py in poly], fill=150)
    dp.polygon([tuple(q) for q in poly], fill=fill, outline=tuple(int(c * 0.72) for c in fill[:3]) + (255,))
    dp.line([tuple(q) for q in mid[1:-2]], fill=rib, width=max(1, int(SS * 0.9)))


def _weed(ds, dp, cx, cy, s, rot, rng, true_leaves=4, off=1.0):
    for da, ln, wd in [(0, 30, 11), (180, 30, 11)]:
        poly, mid = _leaf(cx, cy, rot + da, ln * s, wd * s, rng.uniform(-0.2, 0.2), tip=0.2)
        _draw(ds, dp, poly, mid, (116, 152, 84, 255), (176, 206, 142, 220), off)
    for da, ln, wd in [(90, 40, 17), (270, 37, 16), (45, 24, 11), (225, 22, 10)][:true_leaves]:
        poly, mid = _leaf(cx, cy, rot + da + rng.normal(0, 7), ln * s, wd * s, rng.uniform(-0.3, 0.3), tip=0.6)
        _draw(ds, dp, poly, mid, (84, 132, 66, 255), (150, 190, 120, 220), off)


def render_rows(width=420, height=520, seed=11):
    """Top view of a field section with three crop rows and scattered weeds (computer-generated illustration)."""
    rng = np.random.default_rng(seed)
    base, shadow, plants = _plant_canvas(width, height, rng, 110, 160)
    ds, dp = ImageDraw.Draw(shadow), ImageDraw.Draw(plants)
    W, H = width * SS, height * SS
    for fx in (0.2, 0.5, 0.8):
        for fy in np.linspace(0.07, 0.93, 7):
            cx, cy = W * fx + rng.normal(0, 4 * SS), H * fy + rng.normal(0, 5 * SS)
            rot = rng.uniform(0, 360)
            for da, ln, wd in [(0, 1.0, 1.0), (172, 0.95, 0.95), (95, 0.6, 0.8), (265, 0.55, 0.75)]:
                g = int(rng.uniform(112, 138))
                poly, mid = _leaf(cx, cy, rot + da + rng.normal(0, 8), ln * 34 * SS, wd * 5.2 * SS, rng.uniform(-0.5, 0.5))
                _draw(ds, dp, poly, mid, (int(g * 0.46), int(g * 0.95), int(g * 0.36), 255), (158, 196, 122, 230), 0.45)
    for _ in range(16):
        fx = rng.choice([0.35, 0.65, 0.06, 0.94]) + rng.normal(0, 0.035)
        _weed(ds, dp, W * fx, H * rng.uniform(0.04, 0.96), rng.uniform(0.22, 0.34) * SS, rng.uniform(0, 360), rng, true_leaves=2, off=0.35)
    return _finish(base, shadow, plants, width, height, rng, blur=2.0)


def render_closeup(width=420, height=520, seed=5):
    """Close top view of a single broadleaf weed seedling; returns the image and the stem position (pixels)."""
    rng = np.random.default_rng(seed)
    base, shadow, plants = _plant_canvas(width, height, rng, 26, 46)
    ds, dp = ImageDraw.Draw(shadow), ImageDraw.Draw(plants)
    cx, cy = width * SS * 0.5, height * SS * 0.52
    _weed(ds, dp, cx, cy, 3.1 * SS, 22, rng, true_leaves=4, off=2.2)
    dp.ellipse([cx - 7 * SS, cy - 7 * SS, cx + 7 * SS, cy + 7 * SS], fill=(72, 112, 58, 255))
    return _finish(base, shadow, plants, width, height, rng, blur=7.0), (cx / SS, cy / SS)


if __name__ == "__main__":
    import sys
    img, boxes = render()
    Image.fromarray(img).save(sys.argv[1] if len(sys.argv) > 1 else "scene.png")
    print(boxes)
