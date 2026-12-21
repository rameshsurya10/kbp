"""Shared helpers for drill figures: fraction text, drawn rules, tags, flowchart boxes.

Used by strips.py, bends.py, inprocess.py and misc.py. Data units are inches along x.
"""
import json
from fractions import Fraction

from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

from style import OUT_DIR

TAG_SIZE = 8
LABEL_SIZE = 9
RULE_FILL = "#e6e6e6"


def frac(x):
    """Fraction -> '3/32', '1-1/4', '1' (no units)."""
    x = Fraction(x)
    whole, rem = divmod(x.numerator, x.denominator)
    if rem == 0:
        return str(whole)
    part = f"{rem}/{x.denominator}"
    return f"{whole}-{part}" if whole else part


def tag(ax, text):
    """Neutral traceability tag in the lower-right corner of the axes."""
    ax.text(0.995, 0.01, text, transform=ax.transAxes, ha="right", va="bottom",
            fontsize=TAG_SIZE, color="#444444")


def draw_rule(ax, x0, length, y, height, minor, label_every=1, unit_label="in.",
              numbers_below=False):
    """Draw a steel rule from x0 to x0+length with its graduated edge at y.

    minor is the finest graduation in inches (e.g. 1/16). Ticks hang down from y if
    numbers_below is False (rule sits below the feature), else they rise from y.
    """
    sign = -1 if not numbers_below else 1
    body_y = y - height if sign < 0 else y
    ax.add_patch(Rectangle((x0, body_y), length, height,
                           fc=RULE_FILL, ec="black", lw=0.9, zorder=2))
    steps = int(round(length / minor))
    for k in range(steps + 1):
        pos = Fraction(minor) * k
        if pos % 1 == 0:
            tl = 0.55
        elif pos % Fraction(1, 2) == 0:
            tl = 0.40
        elif pos % Fraction(1, 4) == 0:
            tl = 0.30
        elif pos % Fraction(1, 8) == 0:
            tl = 0.22
        elif pos % Fraction(1, 16) == 0:
            tl = 0.15
        else:
            tl = 0.10
        xx = x0 + float(pos)
        ax.plot([xx, xx], [y, y + sign * tl * height], color="black", lw=0.6, zorder=3)
        if pos % 1 == 0 and int(pos) % label_every == 0:
            ax.text(xx, y + sign * 0.72 * height, str(int(pos)), ha="center",
                    va="center", fontsize=LABEL_SIZE, zorder=4)
    ax.annotate(unit_label, (x0 + length, y + sign * 0.5 * height), xytext=(9, 0),
                textcoords="offset points", ha="left", va="center", fontsize=LABEL_SIZE)


def box(ax, xy, text, w=2.2, h=0.8, fill="white", bold=False, size=LABEL_SIZE + 0.5):
    """Rounded flowchart box centered on xy. Returns its (x, y, w, h)."""
    x, y = xy
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fill, ec="black", lw=1.1, zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=size, zorder=3,
            fontweight="bold" if bold else "normal")
    return (x, y, w, h)


def arrow(ax, a, b, text=None, side="right"):
    """Flowchart arrow from point a to point b, optional small label beside it."""
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=11, lw=1.0,
                                 color="black", zorder=1))
    if text:
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx = 0.08 if side == "right" else -0.08
        ax.text(mx + dx, my + 0.05, text, ha="left" if side == "right" else "right",
                va="bottom", fontsize=LABEL_SIZE, fontstyle="italic")


def write_answers(name, data):
    """Write images/diagrams/<name>.json with stable key order."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / f"{name}.json"
    path.write_text(json.dumps(data, indent=2) + "\n")
    return path
