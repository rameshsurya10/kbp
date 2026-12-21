"""Chapter 10 — inspection tools & measurement diagrams.

Run:  python3 img/tools.py   ->  images/diagrams/ch10-*.png
Readings drawn here are exact by construction (see VERNIER_MM / MIC_IN) so picture
questions can rely on them.
"""
import math

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

from style import LINE, WELD_FILL, callout, dim, metal, save

GAUGE = "#cfcfcf"
VERNIER_MM = 23.4          # reading shown on the vernier figure
MIC_IN = 0.287             # reading shown on the micrometer figure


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


def _tee(ax):
    """T-joint with the stem on the left (x <= 0) and the base below (y <= 0)."""
    metal(ax, [(-0.45, -0.45), (4.2, -0.45), (4.2, 0), (-0.45, 0)])
    metal(ax, [(-0.45, 0), (0, 0), (0, 4.0), (-0.45, 4.0)])


def _fillet(ax, leg, bulge):
    """Equal-leg fillet; bulge > 0 convex face, < 0 concave face."""
    t = np.linspace(0, 1, 40)
    x = leg * t
    y = leg * (1 - t)
    n = bulge * np.sin(np.pi * t)
    face = list(zip(x + n / math.sqrt(2), y + n / math.sqrt(2)))
    weld = [(0, 0)] + face
    ax.add_patch(Polygon(weld, closed=True, fc=WELD_FILL, ec="black", lw=LINE, zorder=3))


# ---------------------------------------------------------------- fillet gauge
def fillet_gauge():
    fig, axs = plt.subplots(1, 2, figsize=(11, 5.2))
    L = 1.4
    # (a) convex: the leg side of the gauge; the weld fits inside the square notch
    ax = axs[0]
    _tee(ax)
    _fillet(ax, L, 0.32)
    gauge = [(0, L), (L, L), (L, 0), (3.6, 0), (3.6, 3.4), (0, 3.4)]
    ax.add_patch(Polygon(gauge, closed=True, fc=GAUGE, ec="black", lw=1.2, alpha=0.75,
                         zorder=4))
    ax.text(2.4, 2.4, "fillet gauge\n(leg side)", ha="center", va="center", fontsize=9.5)
    dim(ax, (0, -0.85), (L, -0.85))
    ax.text(L / 2, -1.15, "leg", ha="center", va="center", fontsize=9.5)
    ax.text(2.0, -1.9, "(a) CONVEX fillet: check the LEGS.\nBoth toes reach the notch, "
            "so the weld is at\nleast the size stamped on the gauge.", ha="center",
            va="center", fontsize=9)
    _off(ax, (-0.8, 4.4, -2.5, 3.8))
    # (b) concave: throat side of the gauge touches the middle of the face
    ax = axs[1]
    _tee(ax)
    _fillet(ax, L, -0.28)
    thr = L / math.sqrt(2) - 0.28           # actual throat along the 45-degree line
    c = thr * math.sqrt(2)                  # chamfer line x + y = c touches the face
    ax.plot([0, L], [L, 0], ls="--", lw=1.0, color="black", zorder=5)
    m = (c / 2, c / 2)                      # middle of the dished face
    u = [(math.cos(math.radians(45 + d)), math.sin(math.radians(45 + d))) for d in (-22, 22)]
    tip = [m, (m[0] + 1.0 * u[0][0], m[1] + 1.0 * u[0][1]), (m[0] + 2.4 * u[0][0],
           m[1] + 2.4 * u[0][1]), (m[0] + 2.4 * u[1][0],
           m[1] + 2.4 * u[1][1]), (m[0] + 1.0 * u[1][0], m[1] + 1.0 * u[1][1])]
    ax.add_patch(Polygon(tip, closed=True, fc=GAUGE, ec="black", lw=1.2, zorder=4))
    ax.text(m[0] + 1.3, m[1] + 1.3, "gauge tip\n(throat side)", ha="center", va="center",
            fontsize=7.5, rotation=45)
    ax.annotate("", xy=(0.03, 0.03), xytext=m,
                arrowprops={"arrowstyle": "<|-|>", "lw": 1.0, "color": "black"})
    callout(ax, "actual throat", (c / 4 + 0.05, c / 4 - 0.05), (2.7, -0.9))
    ax.text(2.0, -1.9, "(b) CONCAVE fillet: check the THROAT.\nThe dashed line is the flat "
            "face the legs\nwould give; the dished face is shorter.", ha="center",
            va="center", fontsize=9)
    _off(ax, (-0.8, 4.4, -2.5, 3.8))
    fig.tight_layout()
    _save(fig, "ch10-fillet-gauge")


# ---------------------------------------------------------------- bridge-type checks
def _gauge_bar(ax, x0, x1, y, pointer_x, tip_y):
    ax.add_patch(Rectangle((x0, y), x1 - x0, 0.28, fc=GAUGE, ec="black", lw=1.2, zorder=4))
    ax.add_patch(Rectangle((x0, y - 0.35), 0.18, 0.35, fc=GAUGE, ec="black", lw=1.0, zorder=4))
    ax.add_patch(Rectangle((x1 - 0.18, y - 0.35), 0.18, 0.35, fc=GAUGE, ec="black", lw=1.0,
                           zorder=4))
    ax.plot([pointer_x, pointer_x], [y + 0.6, tip_y], color="black", lw=2.4, zorder=6)


def weld_gauge_checks():
    fig, axs = plt.subplots(1, 3, figsize=(14, 4.4))
    # (a) reinforcement height
    ax = axs[0]
    metal(ax, [(0, 0), (1.95, 0), (1.75, 1.0), (0, 1.0)])
    metal(ax, [(2.25, 0), (4.2, 0), (4.2, 1.0), (2.45, 1.0)])
    t = np.linspace(0, 1, 40)
    crown = [(2.6 - 1.0 * u, 1.0 + 0.45 * math.sin(math.pi * u)) for u in t]
    ax.add_patch(Polygon([(1.95, 0), (2.25, 0), (2.45, 1.0)] + crown + [(1.75, 1.0)],
                         closed=True, fc=WELD_FILL, ec="black", lw=LINE, zorder=2))
    _gauge_bar(ax, 0.3, 3.9, 1.6, 2.1, 1.45)
    dim(ax, (3.1, 1.0), (3.1, 1.45))
    ax.text(3.25, 1.22, "h", fontsize=10, va="center")
    ax.text(2.1, -0.55, "(a) Reinforcement: feet on the plate,\npointer on the crown, read h",
            ha="center", va="center", fontsize=9)
    _off(ax, (-0.2, 4.4, -1.1, 2.5))
    # (b) undercut depth
    ax = axs[1]
    metal(ax, [(0, 0), (4.2, 0), (4.2, 1.0), (2.2, 1.0), (2.05, 0.82), (1.9, 1.0), (0, 1.0)])
    ax.add_patch(Polygon([(0, 1.0), (1.9, 1.0), (1.55, 1.3), (0, 1.3)], closed=True,
                         fc=WELD_FILL, ec="black", lw=LINE, zorder=2))
    ax.text(0.8, 1.15, "weld", fontsize=9, ha="center", va="center")
    _gauge_bar(ax, 2.2, 4.0, 1.35, 2.05, 0.84)
    dim(ax, (2.55, 0.82), (2.55, 1.0))
    ax.text(2.7, 0.9, "d", fontsize=10, va="center")
    ax.text(2.1, -0.55, "(b) Undercut: pointer to the bottom of the\nnotch in the base metal, "
            "read depth d", ha="center", va="center", fontsize=9)
    _off(ax, (-0.2, 4.4, -1.1, 2.5))
    # (c) misalignment (high-low) at the root of a butt joint
    ax = axs[2]
    metal(ax, [(0, 0.3), (1.95, 0.3), (1.95, 1.3), (0, 1.3)])
    metal(ax, [(2.25, 0.0), (4.2, 0.0), (4.2, 1.0), (2.25, 1.0)])
    dim(ax, (2.1, 0.0), (2.1, 0.3))
    callout(ax, "high-low\n(misalignment)", (2.1, 0.15), (3.3, -0.55))
    ax.add_patch(FancyArrowPatch((1.2, -0.7), (1.2, 0.28), arrowstyle="-|>",
                                 mutation_scale=12, lw=1.2, color="black"))
    ax.text(1.2, -0.85, "measure from the\nroot side", ha="center", va="top", fontsize=8.5)
    ax.text(2.1, 2.05, "(c) High-low: offset between the two\nsurfaces, checked at fit-up",
            ha="center", va="center", fontsize=9)
    _off(ax, (-0.2, 4.4, -1.6, 2.5))
    fig.tight_layout()
    _save(fig, "ch10-weld-gauge-checks")


# ---------------------------------------------------------------- vernier caliper
def vernier():
    fig, ax = plt.subplots(figsize=(11, 3.6))
    lo, hi = 15, 40
    ax.add_patch(Rectangle((lo - 0.5, 0), hi - lo + 1, 3.0, fc="white", ec="black", lw=1.2))
    for mm in range(lo, hi + 1):
        h = 1.4 if mm % 10 == 0 else (1.05 if mm % 5 == 0 else 0.75)
        ax.plot([mm, mm], [0, h], color="black", lw=1.0)
        if mm % 10 == 0:
            ax.text(mm, h + 0.2, f"{mm // 10}", ha="center", va="bottom", fontsize=11,
                    fontweight="bold")
    ax.text(hi + 0.9, 1.5, "main scale\n(mm; numbers\nare cm)", fontsize=9, va="center")
    # vernier plate: 10 divisions spread over 9 mm -> reads to 0.1 mm
    v0 = VERNIER_MM
    ax.add_patch(Rectangle((v0 - 1.0, -1.4), 11.0, 1.4, fc=GAUGE, ec="black", lw=1.2))
    for i in range(11):
        x = v0 + 0.9 * i
        ax.plot([x, x], [0, -0.5 if i % 5 else -0.75], color="black", lw=1.1)
        if i % 5 == 0:
            ax.text(x, -1.15, str(i), ha="center", va="center", fontsize=9)
    ax.text(v0 + 11.2, -0.7, "vernier scale\n(10 divisions)", fontsize=9, va="center")
    _off(ax, (lo - 1, hi + 6, -1.8, 4.0))
    _save(fig, "ch10-vernier")


# ---------------------------------------------------------------- micrometer
def micrometer():
    fig, ax = plt.subplots(figsize=(10, 4.2))
    s = 30.0                                    # drawing units per inch
    edge = MIC_IN * s
    ax.add_patch(Rectangle((-1.0, -1.0), edge + 1.0, 2.0, fc="white", ec="black", lw=1.2))
    ax.plot([-1.0, edge], [0, 0], color="black", lw=1.2)
    k = 0
    while k * 0.025 <= MIC_IN + 1e-9:
        x = k * 0.025 * s
        if k % 4 == 0:
            ax.plot([x, x], [0, 0.8], color="black", lw=1.2)
            ax.text(x, 1.05, str(k // 4), ha="center", va="bottom", fontsize=11,
                    fontweight="bold")
        else:
            ax.plot([x, x], [0, 0.45], color="black", lw=1.0)
        k += 1
    ax.text(-1.0, -1.45, "sleeve: each number = 0.100 in; each small line = 0.025 in",
            fontsize=9, va="center")
    # thimble: 25 divisions of 0.001 in; division 12 sits on the reference line
    th = round((MIC_IN * 1000) % 25)
    pitch = 0.42
    ax.add_patch(Rectangle((edge, -2.6), 4.5, 5.2, fc=GAUGE, ec="black", lw=1.4))
    for n in range(th - 6, th + 7):
        y = (th - n) * pitch * -1
        ax.plot([edge, edge + (1.3 if n % 5 == 0 else 0.8)], [y, y], color="black", lw=1.0)
        if n % 5 == 0:
            ax.text(edge + 1.55, y, str(n % 25), va="center", fontsize=10)
    ax.text(edge + 2.4, 2.95, "thimble: 25 lines,\neach = 0.001 in", ha="center",
            va="bottom", fontsize=9)
    _off(ax, (-2, edge + 6, -3.2, 4.2))
    _save(fig, "ch10-micrometer")


# ---------------------------------------------------------------- temperature crayon
def temp_crayon():
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.8))
    for ax, hot in zip(axs, (False, True)):
        ax.add_patch(Rectangle((0, 0), 6, 3, fc="white", ec="black", lw=LINE))
        ax.add_patch(Rectangle((2.85, 0), 0.3, 3, fc=WELD_FILL, ec="black", lw=1.0))
        if hot:
            ax.add_patch(Polygon([(4.0, 1.3), (4.9, 1.45), (5.0, 1.75), (4.1, 1.7)],
                                 closed=True, fc="#5a5a5a", ec="black", lw=0.8))
            txt = "AT or ABOVE the crayon's rating:\nthe mark melts to a glossy smear"
        else:
            for k in range(5):
                ax.plot([4.0 + 0.18 * k, 4.1 + 0.18 * k], [1.35, 1.75], color="#7a7a7a",
                        lw=2.0)
            txt = "BELOW the crayon's rating:\nthe mark stays dry and chalky"
        ax.add_patch(Polygon([(4.4, 1.9), (4.55, 1.9), (5.6, 3.4), (5.45, 3.5)], closed=True,
                             fc="white", ec="black", lw=1.0))
        dim(ax, (3.15, 0.55), (4.0, 0.55))
        ax.plot([4.0, 4.0], [0.4, 1.35], color="black", lw=0.7, ls=":")
        ax.text(4.15, 0.55, "distance from the joint\n(as the WPS states)", ha="left",
                va="center", fontsize=8)
        ax.text(3.0, -0.7, txt, ha="center", va="center", fontsize=9.5)
        ax.text(3.0, 3.15, "joint", ha="center", va="bottom", fontsize=8.5)
        _off(ax, (-0.3, 6.3, -1.3, 3.7))
    fig.tight_layout()
    _save(fig, "ch10-temp-crayon")


if __name__ == "__main__":
    fillet_gauge()
    weld_gauge_checks()
    vernier()
    micrometer()
    temp_crayon()
    print("ok")
