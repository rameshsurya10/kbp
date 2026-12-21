"""Chapter 2 diagrams: welding and cutting process schematics.

Arc-process figures are longitudinal sections along the weld: the torch/electrode travels
left -> right, solidified weld lies behind it (left), the molten pool sits under the arc.
"""
import math
import random

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

from style import LINE, TITLE_SIZE, WELD_FILL, callout, clean, metal, save

POOL = "#6f6f6f"          # molten pool (darker than solid weld)
SLAG = "#d2d2d2"          # slag / flux tone (stippled)
PART = "#bdbdbd"          # torch hardware
X0, X1 = -4.5, 4.5        # plate extent
PT = 1.0                  # plate top
ARC_TOP = 1.75            # electrode tip height


def _poly(ax, pts, fc, hatch=None, lw=LINE, z=4, ec="black"):
    ax.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, lw=lw, hatch=hatch,
                         zorder=z))


def _rect(ax, x, y, w, h, fc, hatch=None, z=5, lw=LINE):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor="black", lw=lw, hatch=hatch,
                           zorder=z))


def _travel(ax, y=4.9):
    ax.annotate("", xy=(3.6, y), xytext=(1.8, y),
                arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 1.4})
    ax.text(2.7, y + 0.25, "Travel direction", ha="center", fontsize=9)


def _base(ax, slag=False):
    """Plate, solidified weld behind the arc, molten pool under it."""
    metal(ax, [(X0, 0), (X1, 0), (X1, PT), (X0, PT)])
    weld = [(X0, PT - 0.45), (-0.7, PT - 0.45), (-0.7, PT + 0.32), (X0, PT + 0.32)]
    _poly(ax, weld, WELD_FILL)
    pool = [(-0.8, PT + 0.3)] + [(-0.15 + 0.65 * math.cos(math.radians(a)),
                                  PT + 0.12 + 0.62 * math.sin(math.radians(a)))
                                 for a in range(180, 361, 15)] + [(0.5, PT + 0.12), (0.2, PT + 0.18)]
    _poly(ax, pool, POOL, z=5)
    if slag:
        _poly(ax, [(X0, PT + 0.32), (-0.95, PT + 0.32), (-0.85, PT + 0.5), (X0, PT + 0.5)],
              SLAG, hatch="....", z=5)


def _arc(ax, x=0.0, top=ARC_TOP, bottom=PT + 0.2, w=0.55):
    _poly(ax, [(x - 0.06, top), (x + 0.06, top), (x + w / 2, bottom), (x - w / 2, bottom)],
          "#f2f2f2", lw=0.9, z=6)
    rnd = random.Random(1)
    for k in range(5):
        xs = [x + (k - 2) * 0.07 + rnd.uniform(-0.05, 0.05) for _ in range(5)]
        ys = [top - (top - bottom) * i / 4 for i in range(5)]
        ax.plot(xs, ys, color="black", lw=0.5, zorder=7)


def _gas(ax, xs, top, bottom=PT + 0.35):
    for x in xs:
        s = 1 if x > 0 else -1
        ax.annotate("", xy=(x + s * 0.35, bottom), xytext=(x, top),
                    arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 0.8,
                                "ls": (0, (3, 2))}, zorder=3)


def _nozzle(ax, inner=0.45, wall=0.18, bottom=2.3, top=4.4):
    for s in (-1, 1):
        x = s * inner if s > 0 else -inner - wall
        _rect(ax, x, bottom, wall, top - bottom, PART)


def _finish(ax, name, ylim=(-0.4, 5.4)):
    ax.set_xlim(X0 - 0.3, X1 + 3.2)
    ax.set_ylim(*ylim)
    clean(ax)
    return save(ax.figure, name)


def smaw():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    _base(ax, slag=True)
    _rect(ax, -0.25, ARC_TOP - 0.08, 0.5, 4.4 - ARC_TOP + 0.08, SLAG, hatch="....")
    _rect(ax, -0.08, ARC_TOP + 0.05, 0.16, 4.4 - ARC_TOP - 0.05, "white", z=6)
    _arc(ax)
    for dx, dy in ((-0.7, 1.9), (0.7, 1.9), (-0.95, 1.5), (0.95, 1.5), (-0.5, 2.3), (0.5, 2.3)):
        ax.add_patch(Circle((dx, dy), 0.08, fill=False, lw=0.8, ls=(0, (2, 2)), zorder=3))
    callout(ax, "Core wire", (0.05, 3.6), (2.4, 4.1))
    callout(ax, "Flux coating", (0.22, 3.0), (2.4, 3.4))
    callout(ax, "Gas shield from the\nburning coating", (0.75, 1.95), (2.9, 2.6))
    callout(ax, "Arc", (0.12, 1.45), (2.4, 1.6))
    callout(ax, "Molten weld pool", (0.1, 0.85), (2.0, -0.35))
    callout(ax, "Slag", (-2.5, 1.43), (-3.2, 2.5))
    callout(ax, "Solidified weld metal", (-2.0, 0.9), (-1.6, -0.25))
    callout(ax, "Base metal", (4.2, 0.5), (5.9, 0.5))
    _travel(ax)
    return _finish(ax, "ch02-smaw")


def gmaw():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    _base(ax)
    _nozzle(ax)
    _rect(ax, -0.2, 2.55, 0.4, 1.85, "white", hatch="////")
    _rect(ax, -0.04, ARC_TOP, 0.08, 4.8 - ARC_TOP, "black", z=7)
    _gas(ax, (-0.3, 0.3), 2.5)
    _arc(ax)
    callout(ax, "Wire electrode\n(fed continuously)", (0.04, 4.6), (2.4, 4.0))
    callout(ax, "Contact tube", (0.2, 3.3), (2.4, 3.3))
    callout(ax, "Gas nozzle", (0.63, 2.8), (2.4, 2.7))
    callout(ax, "Shielding gas", (0.55, 1.8), (2.6, 2.05))
    callout(ax, "Arc", (0.12, 1.45), (2.4, 1.5))
    callout(ax, "Molten weld pool", (0.1, 0.85), (2.0, -0.35))
    callout(ax, "Weld metal (no slag)", (-2.2, 1.2), (-3.0, 2.4))
    callout(ax, "Base metal", (4.2, 0.5), (5.9, 0.5))
    return _finish(ax, "ch02-gmaw")


def fcaw():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    _base(ax, slag=True)
    _nozzle(ax)
    _rect(ax, -0.2, 2.55, 0.4, 1.85, "white", hatch="////")
    _rect(ax, -0.07, ARC_TOP, 0.14, 4.8 - ARC_TOP, "black", z=7)
    _rect(ax, -0.03, ARC_TOP + 0.05, 0.06, 4.75 - ARC_TOP, SLAG, z=8, lw=0)
    _gas(ax, (-0.3, 0.3), 2.5)
    _arc(ax)
    ax.add_patch(Circle((-3.0, 3.8), 0.45, facecolor="black", zorder=6))
    ax.add_patch(Circle((-3.0, 3.8), 0.3, facecolor=SLAG, hatch="....", edgecolor="black", zorder=7))
    ax.text(-3.0, 3.1, "Wire cross-section:\nmetal sheath, flux core", ha="center", va="top",
            fontsize=8.5)
    callout(ax, "Tubular wire with\na flux core", (0.07, 4.6), (2.4, 4.0))
    callout(ax, "Contact tube", (0.2, 3.3), (2.4, 3.3))
    callout(ax, "Gas nozzle\n(gas-shielded type only)", (0.63, 2.8), (2.6, 2.6))
    callout(ax, "Arc", (0.12, 1.45), (2.4, 1.5))
    callout(ax, "Molten weld pool", (0.1, 0.85), (2.0, -0.35))
    callout(ax, "Slag", (-2.0, 1.43), (-1.3, 2.4))
    callout(ax, "Weld metal", (-2.6, 0.9), (-3.4, -0.25))
    return _finish(ax, "ch02-fcaw")


def gtaw():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    _base(ax)
    for s in (-1, 1):
        _poly(ax, [(s * 0.42, 2.2), (s * 0.62, 2.2), (s * 0.78, 4.4), (s * 0.55, 4.4)], PART, z=5)
    _poly(ax, [(-0.1, 4.6), (0.1, 4.6), (0.1, ARC_TOP + 0.15), (0, ARC_TOP), (-0.1, ARC_TOP + 0.15)],
          "#8a8a8a", hatch="||||", z=7)
    _gas(ax, (-0.3, 0.3), 2.2)
    _arc(ax, w=0.45)
    ax.add_patch(Polygon([(2.6, 3.0), (2.72, 3.08), (0.62, PT + 0.28), (0.5, PT + 0.2)], closed=True,
                         facecolor="white", edgecolor="black", lw=LINE, zorder=6))
    callout(ax, "Tungsten electrode\n(non-consumable)", (0.05, 3.9), (-2.6, 4.4))
    callout(ax, "Gas cup", (-0.6, 2.9), (-2.6, 3.1))
    callout(ax, "Shielding gas", (-0.55, 1.8), (-2.7, 2.2))
    callout(ax, "Filler rod, added at the\nleading edge of the pool", (2.0, 2.55), (3.5, 3.6))
    callout(ax, "Arc", (0.1, 1.45), (2.4, 1.6))
    callout(ax, "Molten weld pool", (0.1, 0.85), (2.0, -0.35))
    callout(ax, "Weld metal", (-2.6, 0.9), (-3.4, -0.25))
    return _finish(ax, "ch02-gtaw")


def saw():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    _base(ax, slag=True)
    rnd = random.Random(5)
    flux = [(-0.95, PT + 0.5), (-0.5, PT + 1.05), (0.9, PT + 1.05), (2.6, PT + 0.15), (2.6, PT),
            (0.5, PT), (0.5, PT + 0.12), (-0.8, PT + 0.3)]
    _poly(ax, flux, "white", z=6, lw=0.8)
    for _ in range(170):
        x, y = rnd.uniform(-0.9, 2.5), rnd.uniform(PT + 0.02, PT + 1.0)
        if y < PT + 1.05 - max(0, x - 0.9) * 0.53 and not (x < 0.5 and y < PT + 0.3):
            ax.add_patch(Circle((x, y), 0.035, facecolor="black", zorder=7))
    _rect(ax, -0.2, 2.25, 0.4, 2.15, "white", hatch="////")
    _rect(ax, -0.04, PT + 0.55, 0.08, 4.8 - PT - 0.55, "black", z=8)
    ax.add_patch(Polygon([(1.3, 4.0), (1.7, 4.0), (1.4, 2.25), (1.0, 2.25)], closed=True,
                         facecolor="white", edgecolor="black", lw=LINE, zorder=6))
    callout(ax, "Wire electrode", (0.04, 4.6), (-2.6, 4.4))
    callout(ax, "Contact tube", (-0.2, 3.3), (-2.6, 3.4))
    callout(ax, "Flux feed tube", (1.5, 3.4), (3.2, 3.9))
    callout(ax, "Granular flux covers\nthe arc (arc not visible)", (1.4, 1.7), (3.4, 2.7))
    callout(ax, "Fused flux (slag)", (-2.0, 1.43), (-2.6, 2.4))
    callout(ax, "Weld metal", (-2.6, 0.9), (-3.4, -0.25))
    callout(ax, "Molten weld pool", (0.1, 0.85), (2.0, -0.35))
    _travel(ax)
    return _finish(ax, "ch02-saw")


def _kerf_plate(ax):
    metal(ax, [(-3.5, 0), (-0.18, 0), (-0.18, 1.2), (-3.5, 1.2)])
    metal(ax, [(0.18, 0), (3.5, 0), (3.5, 1.2), (0.18, 1.2)])
    for x, y in ((-0.1, -0.25), (0.12, -0.45), (-0.05, -0.7)):
        ax.add_patch(Circle((x, y), 0.08, facecolor="#555555", zorder=5))


def ofc():
    fig, ax = plt.subplots(figsize=(8, 5.2))
    _kerf_plate(ax)
    _poly(ax, [(-0.9, 4.6), (0.9, 4.6), (0.55, 2.2), (-0.55, 2.2)], PART, z=5)
    for x in (-0.35, 0.35):
        _rect(ax, x - 0.05, 2.2, 0.1, 2.4, "white", z=6, lw=0.8)
        _poly(ax, [(x - 0.07, 2.2), (x + 0.07, 2.2), (x, 1.45)], "#e6e6e6", z=4, lw=0.8)
    _rect(ax, -0.08, 2.2, 0.16, 2.4, "white", z=6, lw=0.8)
    ax.annotate("", xy=(0, -0.2), xytext=(0, 2.15),
                arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 2.2},
                zorder=8)
    callout(ax, "Cutting tip", (0.7, 3.6), (2.3, 4.2))
    callout(ax, "Preheat flames", (0.38, 1.7), (2.3, 2.7))
    callout(ax, "Cutting oxygen jet\n(burns the hot steel)", (0.03, 1.8), (-2.4, 3.2))
    callout(ax, "Kerf", (0.12, 0.6), (2.2, 1.7))
    callout(ax, "Molten oxide (dross)\nblown out the bottom", (0.12, -0.45), (2.2, -0.6))
    ax.set_xlim(-3.8, 4.4)
    ax.set_ylim(-1.1, 4.9)
    clean(ax)
    return save(fig, "ch02-ofc")


def pac():
    fig, ax = plt.subplots(figsize=(8, 5.2))
    _kerf_plate(ax)
    for s in (-1, 1):
        _poly(ax, [(s * 0.09, 2.2), (s * 0.7, 2.2), (s * 0.7, 4.6), (s * 0.45, 4.6),
                   (s * 0.45, 2.55), (s * 0.09, 2.45)], PART, z=5)
    _rect(ax, -0.14, 2.9, 0.28, 1.9, "#8a8a8a", hatch="||||", z=6)
    _poly(ax, [(-0.06, 2.2), (0.06, 2.2), (0.11, -0.15), (-0.11, -0.15)], "#f2f2f2", z=4, lw=0.9)
    for x in (-0.3, 0.3):
        ax.annotate("", xy=(x * 0.4, 2.6), xytext=(x, 4.2),
                    arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 0.8,
                                "ls": (0, (3, 2))}, zorder=7)
    callout(ax, "Electrode", (0.1, 3.4), (2.3, 4.2))
    callout(ax, "Plasma gas", (0.25, 3.9), (-2.4, 4.3))
    callout(ax, "Constricting nozzle\n(small orifice)", (0.35, 2.35), (2.3, 3.0))
    callout(ax, "Constricted plasma arc\n(very hot, high velocity)", (0.06, 1.7), (-2.4, 2.5))
    callout(ax, "Kerf", (0.12, 0.6), (2.2, 1.6))
    callout(ax, "Dross", (0.12, -0.45), (2.2, -0.6))
    ax.set_xlim(-3.8, 4.4)
    ax.set_ylim(-1.1, 4.9)
    clean(ax)
    return save(fig, "ch02-pac")


def circuit():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.9), gridspec_kw={"width_ratios": [1.3, 1]})
    a1.add_patch(FancyBboxPatch((0, 2.2), 2.2, 1.6, boxstyle="round,pad=0.05", facecolor=PART,
                                edgecolor="black", lw=LINE))
    a1.text(1.1, 3.0, "Power\nsource", ha="center", va="center", fontsize=10, fontweight="bold")
    metal(a1, [(3.5, 0), (8.5, 0), (8.5, 0.6), (3.5, 0.6)])
    a1.plot([2.2, 5.6, 5.6], [3.4, 3.4, 2.75], color="black", lw=1.6)
    _rect(a1, 5.35, 2.3, 0.5, 0.45, PART)
    a1.plot([5.6, 5.9], [2.3, 0.95], color="black", lw=2.5)
    a1.plot([5.9, 5.95, 5.88, 5.96], [0.95, 0.8, 0.72, 0.6], color="black", lw=0.8)
    a1.plot([2.2, 2.6, 2.6, 7.8, 7.8], [2.6, 2.6, -0.5, -0.5, 0.0], color="black", lw=1.6)
    _rect(a1, 7.6, 0.0, 0.4, 0.25, PART)
    callout(a1, "Electrode lead", (4.0, 3.4), (4.0, 4.3))
    callout(a1, "Electrode holder", (5.85, 2.5), (7.4, 3.3))
    callout(a1, "Electrode", (5.75, 1.6), (7.4, 2.2))
    callout(a1, "Arc", (5.92, 0.75), (7.4, 1.3))
    callout(a1, "Work lead and clamp", (7.8, 0.12), (9.3, -0.6))
    a1.text(3.35, 0.3, "Workpiece", ha="right", va="center", fontsize=9)
    a1.set_xlim(-0.3, 10.6)
    a1.set_ylim(-1.0, 4.7)
    clean(a1)
    a1.set_title("The welding circuit", fontsize=TITLE_SIZE, fontweight="bold", y=-0.12)
    rows = (("DCEP", "Electrode POSITIVE (+)", "also called reverse polarity"),
            ("DCEN", "Electrode NEGATIVE (-)", "also called straight polarity"),
            ("AC", "Polarity switches back and forth", "many times each second"))
    for k, (a, b, c) in enumerate(rows):
        y = 3.6 - k * 1.5
        _rect(a2, 0, y - 0.45, 1.6, 0.9, PART, z=3)
        a2.text(0.8, y, a, ha="center", va="center", fontsize=11, fontweight="bold")
        a2.text(1.9, y + 0.17, b, va="center", fontsize=10)
        a2.text(1.9, y - 0.22, c, va="center", fontsize=9, style="italic")
    a2.set_xlim(-0.2, 7.5)
    a2.set_ylim(-0.4, 4.5)
    clean(a2)
    a2.set_title("Current and polarity", fontsize=TITLE_SIZE, fontweight="bold", y=-0.12)
    fig.tight_layout()
    return save(fig, "ch02-welding-circuit")


def transfer_modes():
    fig, axes = plt.subplots(1, 4, figsize=(12, 3.6))
    titles = ["Short-circuiting:\nwire touches the pool", "Globular: large drops,\nbigger than the wire",
              "Spray: a stream of\nfine droplets", "Pulsed spray: one drop\nper current pulse"]
    for k, (ax, t) in enumerate(zip(axes, titles)):
        metal(ax, [(-1.6, 0), (1.6, 0), (1.6, 0.5), (-1.6, 0.5)])
        _poly(ax, [(-0.8, 0.5), (0.8, 0.5)] + [(0.8 * math.cos(math.radians(a)),
                                                 0.5 + 0.25 * math.sin(math.radians(a)))
                                                for a in range(0, 181, 15)], POOL, z=5)
        _rect(ax, -0.35, 3.0, 0.7, 0.9, "white", hatch="////")
        tip = {0: 0.72, 1: 1.75, 2: 1.85, 3: 1.85}[k]
        _rect(ax, -0.06, tip, 0.12, 3.0 - tip, "black", z=6)
        if k == 1:
            ax.add_patch(Circle((0.05, tip - 0.25), 0.25, facecolor="black", zorder=6))
            ax.add_patch(Circle((-0.05, 1.0), 0.2, facecolor="black", zorder=6))
        if k == 2:
            for i in range(6):
                ax.add_patch(Circle((0, tip - 0.12 - i * 0.18), 0.045, facecolor="black", zorder=6))
        if k == 3:
            ax.add_patch(Circle((0, 1.2), 0.08, facecolor="black", zorder=6))
            xs = [0.7, 0.9, 0.9, 1.05, 1.05, 1.25, 1.25, 1.4, 1.4, 1.55]
            ys = [2.2, 2.2, 2.7, 2.7, 2.2, 2.2, 2.7, 2.7, 2.2, 2.2]
            ax.plot(xs, ys, color="black", lw=1)
            ax.text(1.12, 2.85, "current", ha="center", fontsize=8)
        ax.set_xlim(-1.7, 1.7)
        ax.set_ylim(-0.2, 4.0)
        ax.set_title(t, fontsize=10, fontweight="bold", y=-0.3)
        clean(ax)
    fig.tight_layout()
    return save(fig, "ch02-gmaw-transfer-modes")


FIGURES = [smaw, gmaw, fcaw, gtaw, saw, ofc, pac, circuit, transfer_modes]

if __name__ == "__main__":
    for f in FIGURES:
        f()
    print(f"{len(FIGURES)} process figures written")
