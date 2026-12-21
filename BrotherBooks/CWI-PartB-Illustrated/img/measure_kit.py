"""Shared measuring-scale helpers for the Chapter 4 and Chapter 7 drill figures.

All drawing coordinates are real inches of the part. Figures are drawn enlarged, so
every reading is taken from a graduated scale drawn in the picture, never from the
printed page. Graduations are exact by construction.
"""
import json
import math
from fractions import Fraction

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Wedge

from style import LINE, OUT_DIR, WELD_FILL, save

TOOL = "#e2e2e2"            # light grey = measuring tool / scale body
DRILL_SIZE = (5.4, 2.45)     # qfigure prints at <= 80% of 7.0 in (5.6 in) x 2.7 in: ~1:1
FS = 9.5                    # minimum label size for drills (pt)
TAG_FS = 9
HALO = [pe.withStroke(linewidth=3.2, foreground="white")]


def frac(x, den=32):
    """Inch value as a reduced fraction string: 0.40625 -> '13/32', 1.5 -> '1-1/2'."""
    f = Fraction(round(x * den), den)
    if f == 0:
        return "0"
    whole, rem = divmod(f.numerator, f.denominator)
    if rem == 0:
        return str(whole)
    part = f"{rem}/{f.denominator}"
    return f"{whole}-{part}" if whole else part


def new_drill():
    fig, ax = plt.subplots(figsize=DRILL_SIZE)
    fig.subplots_adjust(0, 0, 1, 1)
    return fig, ax


def finish(fig, ax, xlim, ylim, name, tag=None):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    if tag:
        ax.text(0.998, 0.01, tag, transform=ax.transAxes, ha="right", va="bottom",
                fontsize=TAG_FS, color="#555555", bbox={"fc": "white", "ec": "none", "pad": 1})
    for t in ax.texts:
        t.set_zorder(12)
    return save(fig, name)


def zig(x0, x1, y, amp, n=6):
    """Points of a horizontal break (zigzag) line from x0 to x1 at height y."""
    pts = []
    for i in range(2 * n + 1):
        x = x0 + (x1 - x0) * i / (2 * n)
        dy = 0 if i in (0, 2 * n) else (amp if i % 2 else -amp)
        pts.append((x, y + dy))
    return pts


def zig_v(x, y0, y1, amp, n=4):
    """Points of a vertical break line from y0 to y1 at x."""
    return [(p[1], p[0]) for p in zig(y0, y1, x, amp, n)]


def plate(ax, pts, hatch="////", zorder=2):
    ax.add_patch(Polygon(pts, closed=True, facecolor="white", edgecolor="black",
                         hatch=hatch, linewidth=LINE, zorder=zorder))


def weld_poly(ax, pts, zorder=3):
    ax.add_patch(Polygon(pts, closed=True, facecolor=WELD_FILL, edgecolor="black",
                         linewidth=LINE, zorder=zorder))


def proj(ax, p, q):
    """Dashed projection line from a feature to a scale (white halo keeps it visible
    over hatching)."""
    ax.plot([p[0], q[0]], [p[1], q[1]], color="black", lw=0.9, ls=(0, (4, 2)),
            path_effects=HALO, zorder=9)


def rule(ax, x0, y0, length, *, axis="y", direction=1, side=1, width=0.12, minor=1 / 32,
         label_step=1 / 16, fs=FS, margin=None, title=None):
    """Graduated steel scale.

    The graduated edge lies on the line x = x0 (axis 'y') or y = y0 (axis 'x'); the
    zero graduation is at (x0, y0) and values grow in `direction` (+1 up/right,
    -1 down/left). The scale body extends to `side` (+1 right/up, -1 left/down) of the
    edge, and the labels sit beyond the body.
    """
    margin = minor * 1.6 if margin is None else margin
    lo, hi = -margin, length + margin
    if axis == "y":
        ys = sorted([y0 + direction * lo, y0 + direction * hi])
        x_body = x0 if side > 0 else x0 - width
        ax.add_patch(Rectangle((x_body, ys[0]), width, ys[1] - ys[0], fc=TOOL, ec="black",
                               lw=1.0, zorder=7))
    else:
        xs = sorted([x0 + direction * lo, x0 + direction * hi])
        y_body = y0 if side > 0 else y0 - width
        ax.add_patch(Rectangle((xs[0], y_body), xs[1] - xs[0], width, fc=TOOL, ec="black",
                               lw=1.0, zorder=7))
    n = int(round(length / minor))
    lab_every = max(1, int(round(label_step / minor)))
    for k in range(n + 1):
        v = k * minor
        for big, frac_len in ((1 / 4, 0.62), (1 / 8, 0.5), (1 / 16, 0.38), (1 / 32, 0.25)):
            if abs((v / big) - round(v / big)) < 1e-9:
                tl = frac_len * width
                break
        else:
            tl = 0.2 * width
        if axis == "y":
            y = y0 + direction * v
            ax.plot([x0, x0 + side * tl], [y, y], color="black", lw=0.8, zorder=8)
            if k % lab_every == 0:
                ax.text(x0 + side * (width + 0.02), y, frac(v), ha="left" if side > 0
                        else "right", va="center", fontsize=fs, zorder=12,
                        bbox={"fc": "white", "ec": "none", "pad": 0.5})
        else:
            x = x0 + direction * v
            ax.plot([x, x], [y0, y0 + side * tl], color="black", lw=0.8, zorder=8)
            if k % lab_every == 0:
                ax.text(x, y0 + side * (width + 0.02), frac(v), ha="center",
                        va="bottom" if side > 0 else "top", fontsize=fs, zorder=12)
    if title:
        if axis == "y":
            yt = y0 + direction * (hi + 0.03)
            ax.text(x0 + side * width / 2, yt, title, ha="center",
                    va="bottom" if direction > 0 else "top", fontsize=fs, zorder=12)
        else:
            ax.text(x0 + direction * (hi + 0.03), y0 + side * width / 2, title,
                    ha="left" if direction > 0 else "right", va="center", fontsize=fs,
                    zorder=12)


def protractor(ax, c, r, span=40, band=None, fs=FS):
    """Arc scale centred on c, graduated in degrees measured from the vertical
    (0 at the top, rising to `span` on each side). 1-degree graduations."""
    band = r * 0.12 if band is None else band
    ax.add_patch(Wedge(c, r + band, 90 - span - 1, 90 + span + 1, width=band, fc=TOOL,
                       ec="black", lw=1.0, zorder=7))
    for d in range(-span, span + 1):
        a = math.radians(90 - d)
        ln = band * (0.75 if d % 10 == 0 else 0.5 if d % 5 == 0 else 0.28)
        x0, y0 = c[0] + r * math.cos(a), c[1] + r * math.sin(a)
        x1, y1 = c[0] + (r + ln) * math.cos(a), c[1] + (r + ln) * math.sin(a)
        ax.plot([x0, x1], [y0, y1], color="black", lw=0.7, zorder=8)
        if d % 10 == 0:
            rl = r + band + 0.06 * r
            ax.text(c[0] + rl * math.cos(a), c[1] + rl * math.sin(a), f"{abs(d)}°",
                    ha="center", va="center", fontsize=fs, rotation=-d, zorder=12)


def write_answers(answers, name):
    path = OUT_DIR / name
    path.write_text(json.dumps(answers, indent=2, ensure_ascii=False) + "\n")
    return path
