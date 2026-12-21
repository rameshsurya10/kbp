"""Chapter 11 — fabrication math diagrams (fillet throat, groove area, trig, conversions).

Run:  python3 img/fabmath.py   ->  images/diagrams/ch11-*.png
"""
import math

import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon, Rectangle

from style import WELD_FILL, dim, metal, save

GRAY = "#e6e6e6"


def _save(fig, name):
    for ax in fig.axes:
        for t in ax.texts:
            t.set_zorder(10)
    save(fig, name)


def _off(ax, lim):
    ax.set_xlim(lim[0], lim[1])
    ax.set_ylim(lim[2], lim[3])
    ax.set_aspect("equal")
    ax.axis("off")


def _box(ax, x, y, text, size=10):
    ax.text(x, y, text, ha="center", va="center", fontsize=size,
            bbox={"boxstyle": "round,pad=0.5", "fc": "white", "ec": "black", "lw": 0.9})


# ---------------------------------------------------------------- fillet throat
def fillet_throat():
    fig, ax = plt.subplots(figsize=(8, 5.4))
    L = 3.0
    metal(ax, [(-0.5, -0.5), (5.2, -0.5), (5.2, 0), (-0.5, 0)])
    metal(ax, [(-0.5, 0), (0, 0), (0, 4.6), (-0.5, 4.6)])
    ax.add_patch(Polygon([(0, 0), (L, 0), (0, L)], closed=True, fc=WELD_FILL, ec="black",
                         lw=1.4))
    t = L / math.sqrt(2) / math.sqrt(2)     # foot of the throat on the face
    ax.annotate("", xy=(0.04, 0.04), xytext=(t, t),
                arrowprops={"arrowstyle": "<|-|>", "lw": 1.1, "color": "black"})
    ax.text(t / 2 + 0.45, t / 2 - 0.05, "throat", fontsize=10, rotation=45, va="center",
            ha="center")
    ax.add_patch(Arc((L, 0), 1.1, 1.1, theta1=135, theta2=180, lw=1.0))
    ax.text(L - 0.85, 0.22, "45°", fontsize=9.5, va="center")
    dim(ax, (0, -0.95), (L, -0.95))
    ax.text(L / 2, -1.25, "leg", ha="center", va="center", fontsize=10)
    dim(ax, (-0.95, 0), (-0.95, L))
    ax.text(-1.25, L / 2, "leg", ha="center", va="center", fontsize=10, rotation=90)
    _box(ax, 4.0, 3.6, "Equal-leg, flat-faced fillet:\n\nthroat = 0.707 × leg\n"
         "leg = throat ÷ 0.707\n\n0.707 = cos 45° ≈ 1/√2", size=10)
    _off(ax, (-1.6, 6.3, -1.6, 4.7))
    _save(fig, "ch11-fillet-throat")


# ---------------------------------------------------------------- groove area
def groove_area():
    fig, ax = plt.subplots(figsize=(10, 5.4))
    T, G, ang = 2.4, 0.5, math.radians(30)        # thickness, root opening, bevel angle
    w = T * math.tan(ang)                         # horizontal width of each bevel
    left = -G / 2
    right = G / 2
    metal(ax, [(-4.2, 0), (left, 0), (left - w, T), (-4.2, T)])
    metal(ax, [(right, 0), (4.2, 0), (4.2, T), (right + w, T)])
    ax.add_patch(Rectangle((left, 0), G, T, fc=WELD_FILL, ec="black", lw=1.2))
    ax.add_patch(Polygon([(left, 0), (left, T), (left - w, T)], closed=True, fc="#c8c8c8",
                         ec="black", lw=1.2))
    ax.add_patch(Polygon([(right, 0), (right, T), (right + w, T)], closed=True, fc="#c8c8c8",
                         ec="black", lw=1.2))
    ax.text(0, T / 2, "A1", ha="center", va="center", fontsize=11, fontweight="bold")
    ax.text(left - w / 3, T * 0.85, "A2", ha="center", va="center", fontsize=11,
            fontweight="bold")
    ax.text(right + w / 3, T * 0.85, "A2", ha="center", va="center", fontsize=11,
            fontweight="bold")
    dim(ax, (left, -0.45), (right, -0.45))
    ax.text(0, -0.8, "root opening R", ha="center", va="center", fontsize=9.5)
    dim(ax, (4.55, 0), (4.55, T))
    ax.text(4.75, T / 2, "thickness T", va="center", fontsize=9.5)
    ax.add_patch(Arc((left, 0), 1.5 * T, 1.5 * T, theta1=90, theta2=90 + math.degrees(ang),
                     lw=1.2, zorder=5))
    ax.text(left - 0.2, 0.5 * T, "θ", ha="center", va="center", fontsize=12, zorder=6)
    dim(ax, (left - w, T + 0.2), (left, T + 0.2))
    ax.text(left - w / 2, T + 0.45, "T × tan θ", ha="center", va="bottom", fontsize=9.5)
    ax.text(-3.0, T + 0.45, "θ = bevel angle", ha="center", va="bottom", fontsize=9.5)
    _box(ax, 0, -2.3, "Cross-section area (no reinforcement):\n"
         "A1 = R × T     each A2 = ½ × T × (T × tan θ)\n"
         "Total = R×T + T² × tan θ        Weld volume = area × weld length",
         size=9.5)
    _off(ax, (-4.6, 6.2, -3.3, 4.0))
    _save(fig, "ch11-groove-area")


# ---------------------------------------------------------------- right triangle
def right_triangle():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    a, b = 4.0, 2.6
    ax.add_patch(Polygon([(0, 0), (a, 0), (a, b)], closed=True, fc="white", ec="black",
                         lw=1.6))
    ax.add_patch(Rectangle((a - 0.3, 0), 0.3, 0.3, fc="none", ec="black", lw=1.0))
    ax.add_patch(Arc((0, 0), 1.6, 1.6, theta1=0, theta2=math.degrees(math.atan2(b, a)),
                     lw=1.0))
    ax.text(0.95, 0.25, "θ", fontsize=13, va="center")
    ax.text(a / 2, -0.35, "adjacent (A)", ha="center", va="center", fontsize=10.5)
    ax.text(a + 0.2, b / 2, "opposite (O)", ha="left", va="center", fontsize=10.5)
    ax.text(a / 2 - 0.35, b / 2 + 0.35, "hypotenuse (H)", ha="center", va="center",
            fontsize=10.5, rotation=math.degrees(math.atan2(b, a)))
    _box(ax, 2.0, -1.9, "sin θ = O / H     cos θ = A / H     tan θ = O / A\n"
         "Pythagoras:  H² = A² + O²", size=10.5)
    _off(ax, (-0.5, 6.2, -2.7, 3.0))
    _save(fig, "ch11-right-triangle")


# ---------------------------------------------------------------- conversions card
def conversions():
    fig, ax = plt.subplots(figsize=(10, 5.6))
    rows = [
        ("Length", "1 in = 25.4 mm", "1 mm ≈ 0.03937 in"),
        ("Length", "1 ft = 12 in = 304.8 mm", "1 m ≈ 39.37 in"),
        ("Temperature", "°F = (°C × 1.8) + 32", "°C = (°F − 32) ÷ 1.8"),
        ("Stress", "1 ksi = 1,000 psi", "1 ksi ≈ 6.895 MPa"),
        ("Force / mass", "1 lbf ≈ 4.448 N", "1 lb ≈ 0.4536 kg"),
        ("Energy", "1 ft·lbf ≈ 1.356 J", "1 J ≈ 0.7376 ft·lbf"),
        ("Area", "1 in² = 645.16 mm²", "area of a circle = π × d² ÷ 4"),
    ]
    xs = [0.2, 2.6, 6.2, 9.8]
    rh = 0.62
    top = 5.0
    heads = ("Quantity", "US customary", "Metric / reverse")
    for i, h in enumerate(heads):
        ax.add_patch(Rectangle((xs[i], top), xs[i + 1] - xs[i], rh, fc=GRAY, ec="black",
                               lw=1.0))
        ax.text((xs[i] + xs[i + 1]) / 2, top + rh / 2, h, ha="center", va="center",
                fontsize=10.5, fontweight="bold")
    for r, row in enumerate(rows):
        y = top - (r + 1) * rh
        for i, cell in enumerate(row):
            ax.add_patch(Rectangle((xs[i], y), xs[i + 1] - xs[i], rh, fc="white", ec="black",
                                   lw=1.0))
            ax.text((xs[i] + xs[i + 1]) / 2, y + rh / 2, cell, ha="center", va="center",
                    fontsize=10)
    _off(ax, (0, 10, top - (len(rows) + 0.3) * rh, top + rh + 0.2))
    _save(fig, "ch11-conversions")


if __name__ == "__main__":
    fillet_throat()
    groove_area()
    right_triangle()
    conversions()
    print("ok")
