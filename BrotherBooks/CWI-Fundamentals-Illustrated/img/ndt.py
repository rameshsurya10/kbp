"""Chapter 8 diagrams: NDT methods (PT, MT, UT, RT, ET) + simulated radiographs.

Method figures are labeled teaching diagrams. The simulated radiographs are drawn twice:
unlabeled singles for picture questions (ch08-rt-<slug>.png, answers in
ch08-radiographs-answers.json) and one labeled chart (ch08-rt-chart*.png).
Radiograph convention: darker = less material in the beam path (voids, cracks, missing metal);
lighter = more material or denser material (reinforcement, tungsten).
"""
import json
import math
import random

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Polygon, Rectangle

from style import LINE, OUT_DIR, TITLE_SIZE, WELD_FILL, callout, clean, dim, metal, save

DARK = "#3a3a3a"        # penetrant / indication tone
FLUX = {"lw": 0.9, "color": "black"}


def _txt(ax, x, y, s, **kw):
    ax.text(x, y, s, ha=kw.pop("ha", "center"), va=kw.pop("va", "center"), **kw)


# ---- PT -------------------------------------------------------------------------------
def _pt_plate(ax, x0):
    """Plate section with an open surface crack at x0+2."""
    cx = x0 + 2.0
    metal(ax, [(x0, 0), (x0 + 4, 0), (x0 + 4, 1.4), (cx + 0.07, 1.4), (cx, 0.55),
               (cx - 0.07, 1.4), (x0, 1.4)])
    return cx


def pt_steps():
    titles = ["1. Pre-clean the surface", "2. Apply penetrant (dwell)", "3. Remove excess penetrant",
              "4. Apply developer", "5. Inspect: bleed-out", "6. Post-clean"]
    fig, axes = plt.subplots(2, 3, figsize=(11, 4.6))
    for k, (ax, title) in enumerate(zip(axes.flatten(), titles)):
        cx = _pt_plate(ax, 0)
        crack = [(cx + 0.07, 1.4), (cx, 0.55), (cx - 0.07, 1.4)]
        if k in (1, 2, 3, 4):
            ax.add_patch(Polygon(crack, closed=True, facecolor=DARK, edgecolor=DARK, zorder=3))
        if k == 1:
            ax.add_patch(Rectangle((0, 1.4), 4, 0.12, facecolor=DARK, edgecolor="none", zorder=3))
        if k in (3, 4):
            ax.add_patch(Rectangle((0, 1.4), 4, 0.16, facecolor="white", edgecolor="black",
                                   lw=0.8, hatch="....", zorder=4))
        if k == 4:
            ax.add_patch(Ellipse((cx, 1.5), 0.75, 0.2, facecolor=DARK, edgecolor="none", zorder=5))
            callout(ax, "Indication", (cx + 0.2, 1.55), (cx + 1.3, 2.2))
        if k == 0:
            callout(ax, "Surface crack", (cx, 1.1), (cx + 1.3, 2.2))
        ax.set_xlim(-0.2, 4.2)
        ax.set_ylim(-0.3, 2.6)
        ax.set_title(title, fontsize=TITLE_SIZE, fontweight="bold", y=-0.2)
        clean(ax)
    fig.tight_layout()
    return save(fig, "ch08-pt-steps")


# ---- MT -------------------------------------------------------------------------------
def mt_leakage():
    fig, ax = plt.subplots(figsize=(8, 3.4))
    metal(ax, [(0, 0), (10, 0), (10, 2), (5.08, 2), (5.0, 1.1), (4.92, 2), (0, 2)])
    for y in (0.4, 0.8, 1.2, 1.6):
        xs = np.linspace(0.3, 9.7, 200)
        bump = np.where(np.abs(xs - 5) < 1.2,
                        (1.0 if y > 1.0 else 0.25) * (y - 0.2) * np.cos((xs - 5) / 1.2 * math.pi / 2) ** 2,
                        0)
        ax.plot(xs, y + bump, **FLUX, zorder=3)
        ax.annotate("", xy=(9.7, y), xytext=(9.3, y),
                    arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 0.9})
    rnd = random.Random(3)
    for _ in range(40):
        ax.add_patch(Circle((5 + rnd.gauss(0, 0.22), 2.06 + abs(rnd.gauss(0, 0.05))), 0.035,
                            color="black", zorder=5))
    callout(ax, "Magnetic flux in the part", (1.5, 1.2), (1.6, 3.2))
    callout(ax, "Leakage field at the crack", (5.9, 2.6), (7.6, 3.4))
    callout(ax, "Particles collect here", (5.15, 2.1), (8.2, 2.75))
    callout(ax, "Crack", (5.0, 1.4), (7.0, -0.6))
    ax.set_xlim(-0.2, 10.4)
    ax.set_ylim(-0.9, 3.7)
    clean(ax)
    return save(fig, "ch08-mt-leakage")


def mt_yoke():
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.add_patch(Rectangle((0, 0), 10, 6, facecolor="white", edgecolor="black", lw=LINE))
    for x in (3.0, 7.0):
        ax.add_patch(Rectangle((x - 0.35, 2.65), 0.7, 0.7, facecolor=WELD_FILL, edgecolor="black",
                               lw=LINE, zorder=4))
    for h in (0.6, 1.3, 2.1):
        for s in (1, -1):
            ts = np.linspace(0, math.pi, 80)
            ax.plot(5 - 2 * np.cos(ts), 3 + s * h * np.sin(ts), ls=(0, (4, 3)), **FLUX)
    ax.plot([5, 5], [3, 3], **FLUX)
    ax.plot([3.35, 6.65], [3, 3], ls=(0, (4, 3)), **FLUX)
    # crack across the flux -> indication; crack along the flux -> none
    ax.plot([4.8, 5.0, 4.9, 5.1], [4.1, 4.5, 4.8, 5.2], color="black", lw=2.2, zorder=5)
    ax.plot([4.3, 4.7, 5.0, 5.5], [1.55, 1.48, 1.55, 1.5], color="black", lw=2.2, zorder=5)
    _txt(ax, 2.55, 3.0, "Yoke leg", fontsize=9, ha="right")
    _txt(ax, 7.45, 3.0, "Yoke leg", fontsize=9, ha="left")
    callout(ax, "Crack ACROSS the field:\nstrong indication", (5.0, 4.6), (8.3, 5.1))
    callout(ax, "Crack ALONG the field:\nlittle or no indication", (5.2, 1.5), (8.3, 0.9))
    callout(ax, "Magnetic field\n(between the legs)", (5.0, 3.6), (1.3, 5.1))
    ax.set_xlim(-0.2, 10.2)
    ax.set_ylim(-0.2, 6.2)
    clean(ax)
    return save(fig, "ch08-mt-yoke")


def mt_magnetization():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.4))
    # longitudinal: bar inside a coil
    a1.add_patch(Rectangle((0, 1.6), 8, 0.8, facecolor="white", edgecolor="black", lw=LINE,
                           hatch="////"))
    for x in np.arange(2.6, 5.6, 0.45):
        a1.add_patch(Ellipse((x, 2.0), 0.35, 2.0, fill=False, lw=1.3, zorder=4))
    for y in (1.1, 2.9):
        a1.annotate("", xy=(7.6, y), xytext=(0.4, y),
                    arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 1})
    a1.set_title("Longitudinal (coil) magnetization:\nfield runs ALONG the part",
                 fontsize=TITLE_SIZE, fontweight="bold", y=-0.32)
    _txt(a1, 4.0, 3.5, "Coil", fontsize=9)
    # circular: current through the bar
    a2.add_patch(Rectangle((0, 1.6), 8, 0.8, facecolor="white", edgecolor="black", lw=LINE,
                           hatch="////"))
    a2.annotate("", xy=(8.9, 2.0), xytext=(-0.9, 2.0),
                arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 2.2})
    _txt(a2, -0.6, 2.45, "Current", fontsize=9)
    for x in (2.2, 4.0, 5.8):
        a2.add_patch(Ellipse((x, 2.0), 0.6, 2.2, fill=False, lw=1, ls=(0, (4, 3)), zorder=4))
        a2.annotate("", xy=(x + 0.05, 3.1), xytext=(x - 0.12, 3.09),
                    arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 1})
    _txt(a2, 4.0, 3.5, "Circular field around the part", fontsize=9)
    a2.set_title("Circular (head shot) magnetization:\nfield wraps AROUND the part",
                 fontsize=TITLE_SIZE, fontweight="bold", y=-0.32)
    for ax in (a1, a2):
        ax.set_xlim(-1.2, 9.2)
        ax.set_ylim(0.6, 3.8)
        clean(ax)
    fig.tight_layout()
    return save(fig, "ch08-mt-magnetization")


# ---- UT -------------------------------------------------------------------------------
def ut_straight_beam():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.8), gridspec_kw={"width_ratios": [1, 1.25]})
    metal(a1, [(0, 0), (6, 0), (6, 3), (0, 3)])
    a1.add_patch(Rectangle((2.3, 3.0), 1.4, 0.7, facecolor=WELD_FILL, edgecolor="black", lw=LINE,
                           zorder=4))
    for x in (2.5, 3.5):
        a1.plot([x, x], [3, 0], ls=(0, (4, 3)), **FLUX, zorder=3)
    a1.add_patch(Ellipse((3.1, 1.6), 0.9, 0.22, facecolor="white", edgecolor="black", lw=1.2,
                         zorder=5))
    callout(a1, "Transducer\n(on couplant)", (3.6, 3.4), (5.3, 4.3))
    callout(a1, "Sound beam", (2.5, 2.3), (0.9, 4.1))
    callout(a1, "Flaw (reflector)", (2.75, 1.6), (0.9, -0.7))
    callout(a1, "Back wall", (4.6, 0.02), (5.3, -0.7))
    a1.set_xlim(-0.3, 6.6)
    a1.set_ylim(-1.1, 4.8)
    clean(a1)
    # A-scan
    a2.add_patch(Rectangle((0, 0), 10, 5, facecolor="white", edgecolor="black", lw=LINE))
    for x in range(1, 10):
        a2.plot([x, x], [0, 5], color="#bbbbbb", lw=0.5)
    for y in range(1, 5):
        a2.plot([0, 10], [y, y], color="#bbbbbb", lw=0.5)
    xs = [0.2, 0.4, 0.5, 0.6, 0.9, 4.2, 4.35, 4.5, 4.65, 7.6, 7.75, 7.9, 8.05, 9.8]
    ys = [0.3, 4.6, 0.3, 4.2, 0.3, 0.3, 2.3, 0.3, 0.3, 0.3, 3.6, 0.3, 0.3, 0.3]
    a2.plot(xs, ys, color="black", lw=1.4)
    callout(a2, "Initial pulse", (0.55, 4.3), (2.4, 5.6))
    callout(a2, "Flaw echo", (4.35, 2.3), (5.6, 5.6))
    callout(a2, "Back-wall echo", (7.75, 3.6), (8.6, 5.6))
    a2.annotate("", xy=(10, -0.5), xytext=(0, -0.5),
                arrowprops={"arrowstyle": "-|>", "color": "black", "fc": "black", "lw": 0.9})
    _txt(a2, 5, -0.9, "Time (sound path distance)", fontsize=9)
    _txt(a2, -0.5, 2.5, "Signal height", fontsize=9, rotation=90)
    a2.set_xlim(-1, 10.4)
    a2.set_ylim(-1.3, 6.1)
    clean(a2)
    a2.set_title("A-scan display", fontsize=TITLE_SIZE, fontweight="bold", y=-0.14)
    a1.set_title("Straight-beam (pulse-echo) setup", fontsize=TITLE_SIZE, fontweight="bold",
                 y=-0.14)
    fig.tight_layout()
    return save(fig, "ch08-ut-straight-beam")


def ut_angle_beam():
    t, ang = 2.0, 60
    tan = math.tan(math.radians(ang))
    x0 = 1.5
    x1, x2 = x0 + t * tan, x0 + 2 * t * tan
    fig, ax = plt.subplots(figsize=(10, 3.9))
    metal(ax, [(-1, 0), (x2 + 2.5, 0), (x2 + 2.5, t), (-1, t)])
    ax.add_patch(Polygon([(-0.6, t), (x0 + 0.1, t), (x0 + 0.1, t + 0.5), (0.3, t + 0.5)],
                         closed=True, facecolor=WELD_FILL, edgecolor="black", lw=LINE, zorder=4))
    ax.plot([x0, x1, x2], [t, 0, t], color="black", lw=2.0, zorder=5)
    ax.plot([x0, x0], [t, t - 1.2], ls=(0, (3, 3)), **FLUX)
    ax.annotate(f"{ang}°", xy=(x0 + 0.25, t - 0.55), fontsize=10, bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
    _txt(ax, (x0 + x1) / 2 - 0.55, t / 2 - 0.15, "Leg 1", fontsize=10, fontweight="bold", bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
    _txt(ax, (x1 + x2) / 2 + 0.55, t / 2 - 0.15, "Leg 2", fontsize=10, fontweight="bold", bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
    callout(ax, "Angle-beam\ntransducer on a wedge", (0.4, t + 0.45), (-0.2, t + 1.6))
    callout(ax, "Exit point", (x0, t), (x0 + 1.6, t + 1.3))
    dim(ax, (x0, t + 0.75), (x2, t + 0.75))
    _txt(ax, (x0 + x2) / 2, t + 0.98, "Skip distance", fontsize=10)
    dim(ax, (x2 + 2.8, 0), (x2 + 2.8, t))
    _txt(ax, x2 + 3.1, t / 2, "Thickness", fontsize=10, rotation=90)
    ax.set_xlim(-1.3, x2 + 3.4)
    ax.set_ylim(-0.5, t + 2.2)
    clean(ax)
    return save(fig, "ch08-ut-angle-beam")


# ---- RT -------------------------------------------------------------------------------
def rt_setup():
    fig, ax = plt.subplots(figsize=(7, 5.2))
    sx, sy = 4.0, 7.0
    ax.add_patch(Circle((sx, sy), 0.18, color="black", zorder=5))
    for x in (0.6, 7.4):
        ax.plot([sx, x], [sy, 1.0], ls=(0, (4, 3)), **FLUX)
    metal(ax, [(0.6, 1.2), (7.4, 1.2), (7.4, 2.0), (0.6, 2.0)])
    ax.add_patch(Ellipse((4.0, 2.0), 2.4, 0.5, facecolor=WELD_FILL, edgecolor="black", lw=LINE,
                         zorder=4))
    ax.add_patch(Rectangle((5.6, 2.0), 0.9, 0.12, facecolor="black", zorder=5))
    ax.add_patch(Rectangle((0.4, 0.75), 7.2, 0.3, facecolor="white", edgecolor="black", lw=LINE))
    ax.add_patch(Rectangle((0.6, 0.85), 6.8, 0.1, facecolor="black"))
    callout(ax, "Radiation source", (sx + 0.2, sy), (6.3, 7.4))
    callout(ax, "IQI on the source side", (6.05, 2.12), (7.0, 3.7))
    callout(ax, "Weld", (4.0, 2.2), (2.0, 3.7))
    callout(ax, "Film in a light-tight cassette", (2.0, 0.85), (3.4, -0.1))
    dim(ax, (0.0, sy), (0.0, 2.0))
    _txt(ax, -0.3, 4.5, "Source-to-object distance", fontsize=9, rotation=90)
    ax.set_xlim(-0.8, 8.4)
    ax.set_ylim(-0.6, 7.8)
    clean(ax)
    return save(fig, "ch08-rt-setup")


def rt_unsharpness():
    fig, ax = plt.subplots(figsize=(7.5, 5.2))
    f0, f1, sy = 3.4, 4.6, 7.0
    oy, fy = 3.0, 1.0
    edge = 5.0
    ax.add_patch(Rectangle((f0, sy), f1 - f0, 0.25, facecolor="black"))
    ax.add_patch(Rectangle((edge, oy), 3.0, 0.5, facecolor="white", edgecolor="black", lw=LINE,
                           hatch="////"))
    ax.plot([0.5, 8.5], [fy, fy], color="black", lw=2.5)
    for sx in (f0, f1):
        k = (fy - sy) / (oy - sy)
        ax.plot([sx, sx + (edge - sx) * k], [sy, fy], **FLUX)
    xa = f1 + (edge - f1) * (fy - sy) / (oy - sy)
    xb = f0 + (edge - f0) * (fy - sy) / (oy - sy)
    dim(ax, (xa, fy - 0.35), (xb, fy - 0.35))
    _txt(ax, (xa + xb) / 2, fy - 0.75, "Ug (penumbra)", fontsize=10, fontweight="bold")
    dim(ax, (f0, sy + 0.55), (f1, sy + 0.55))
    _txt(ax, (f0 + f1) / 2, sy + 0.85, "F = source size", fontsize=10)
    dim(ax, (8.8, sy), (8.8, oy + 0.5))
    _txt(ax, 9.15, (sy + oy) / 2, "D = source-to-object", fontsize=9, rotation=90)
    dim(ax, (8.8, oy), (8.8, fy))
    _txt(ax, 9.15, (oy + fy) / 2, "d = object-to-film", fontsize=9, rotation=90)
    callout(ax, "Object edge", (edge, oy + 0.25), (2.4, 4.4))
    _txt(ax, 2.0, fy + 0.3, "Film", fontsize=10)
    _txt(ax, 2.2, 6.2, "Ug = F × d / D", fontsize=12, fontweight="bold")
    ax.set_xlim(0.2, 9.6)
    ax.set_ylim(-0.1, 8.2)
    clean(ax)
    return save(fig, "ch08-rt-unsharpness")


def iqi_types():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.2))
    a1.add_patch(FancyBboxPatch((0, 0), 6, 2.2, boxstyle="round,pad=0.02", facecolor=WELD_FILL,
                                edgecolor="black", lw=LINE))
    for x, r, lab in ((1.4, 0.15, "1T"), (3.0, 0.3, "2T"), (4.7, 0.6, "4T")):
        a1.add_patch(Circle((x, 1.1), r, facecolor="white", edgecolor="black", lw=1))
        _txt(a1, x, 0.25 if r < 0.5 else 0.2, lab, fontsize=9, fontweight="bold")
    _txt(a1, 0.5, 1.9, "20", fontsize=9, fontweight="bold")
    a1.set_title("Hole-type IQI (plaque): hole sizes are\nmultiples of the plaque thickness T",
                 fontsize=TITLE_SIZE, fontweight="bold", y=-0.42)
    a1.set_xlim(-0.3, 6.3)
    a1.set_ylim(-0.3, 2.5)
    clean(a1)
    a2.add_patch(Rectangle((0, 0), 6, 2.2, facecolor="white", edgecolor="black", lw=LINE))
    for k, w in enumerate((0.04, 0.05, 0.065, 0.08, 0.1, 0.125)):
        x = 0.9 + k * 0.85
        a2.add_patch(Rectangle((x - w / 2, 0.3), w, 1.6, facecolor="black"))
    a2.set_title("Wire-type IQI: a set of wires of\nincreasing diameter in a plastic holder",
                 fontsize=TITLE_SIZE, fontweight="bold", y=-0.42)
    a2.set_xlim(-0.3, 6.3)
    a2.set_ylim(-0.3, 2.5)
    clean(a2)
    fig.tight_layout()
    return save(fig, "ch08-iqi-types")


# ---- ET -------------------------------------------------------------------------------
def et_probe():
    fig, ax = plt.subplots(figsize=(7.5, 4))
    metal(ax, [(0, 0), (8, 0), (8, 1.2), (4.55, 1.2), (4.5, 0.6), (4.45, 1.2), (0, 1.2)])
    for x in np.arange(3.2, 4.85, 0.32):
        ax.add_patch(Ellipse((x, 2.4), 0.28, 1.0, fill=False, lw=1.4, zorder=4))
    ax.plot([3.05, 3.05, 2.6], [2.4, 3.3, 3.3], color="black", lw=1)
    ax.plot([4.95, 4.95, 5.4], [2.4, 3.3, 3.3], color="black", lw=1)
    for w, h in ((1.4, 0.35), (2.4, 0.6)):
        ax.add_patch(Ellipse((4.0, 0.9), w, h, fill=False, ls=(0, (4, 3)), lw=1.1, zorder=5))
    for w, h in ((1.4, 1.6), (2.6, 2.4)):
        ax.add_patch(Ellipse((4.0, 2.4), w, h, fill=False, lw=0.8, color="#555555", zorder=3))
    callout(ax, "Coil carrying AC", (4.6, 2.9), (6.6, 3.6))
    callout(ax, "Coil's magnetic field", (5.25, 2.6), (7.0, 2.4))
    callout(ax, "Eddy currents induced\nin the part", (5.1, 0.85), (6.8, -0.5))
    callout(ax, "Crack disturbs the\neddy-current flow", (4.5, 0.8), (1.6, -0.5))
    ax.set_xlim(-0.2, 8.6)
    ax.set_ylim(-1.0, 4.0)
    clean(ax)
    return save(fig, "ch08-et-probe")


# ---- simulated radiographs -----------------------------------------------------------
RW, RH = 10.0, 3.0        # film extent
WC, WH = 1.5, 0.55        # weld centre y, weld half-width
BASE, WELD = 0.36, 0.62   # film brightness (0 black .. 1 white)
VOID, BRIGHT = 0.12, 0.97


def _film(ax, profile=None):
    """Background film image: base metal + lighter weld band (+ optional extra profile)."""
    ny, nx = 300, 1000
    y = np.linspace(0, RH, ny)[:, None]
    x = np.linspace(0, RW, nx)[None, :]
    band = 1 / (1 + np.exp((np.abs(y - WC) - WH) / 0.05))
    img = BASE + (WELD - BASE) * band + 0 * x
    if profile is not None:
        img = profile(img, x, y)
    rng = np.random.default_rng(1)
    img = np.clip(img + rng.normal(0, 0.018, img.shape), 0, 1)
    ax.imshow(img, cmap="gray", vmin=0, vmax=1, extent=(0, RW, 0, RH), origin="lower",
              interpolation="bilinear", zorder=1)
    ax.add_patch(Rectangle((0, 0), RW, RH, fill=False, edgecolor="black", lw=LINE, zorder=6))


def _spot(ax, x, y, w, h, tone=VOID, ang=0):
    ax.add_patch(Ellipse((x, y), w, h, angle=ang, facecolor=str(tone), edgecolor="none", zorder=3))


def _line(ax, pts, tone=VOID, lw=1.6):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=str(tone), lw=lw, zorder=3, solid_capstyle="round")


def _wiggle(x0, x1, y, amp, seed, n=40, axis="x"):
    rnd = random.Random(seed)
    pts = []
    for i in range(n + 1):
        t = x0 + (x1 - x0) * i / n
        o = y + amp * (rnd.random() - 0.5)
        pts.append((t, o) if axis == "x" else (o, t))
    return pts


def r_sound(ax):
    _film(ax)


def r_porosity(ax):
    _film(ax)
    rnd = random.Random(2)
    for _ in range(12):
        s = rnd.uniform(0.07, 0.14)
        _spot(ax, rnd.uniform(0.8, 9.2), WC + rnd.uniform(-0.35, 0.35), s, s, 0.1)


def r_cluster(ax):
    _film(ax)
    rnd = random.Random(4)
    for _ in range(16):
        s = rnd.uniform(0.05, 0.1)
        _spot(ax, 4.6 + rnd.gauss(0, 0.22), WC + rnd.gauss(0, 0.12), s, s, 0.1)


def r_slag(ax):
    _film(ax)
    for x, y, w, h, a in ((2.6, 1.3, 0.7, 0.12, 8), (5.4, 1.62, 0.45, 0.14, -15),
                          (7.6, 1.42, 0.9, 0.1, 3)):
        _spot(ax, x, y, w, h, 0.18, a)


def r_wagon_tracks(ax):
    _film(ax)
    _line(ax, _wiggle(1.0, 8.6, WC - 0.28, 0.04, 5), 0.2, 1.8)
    _line(ax, _wiggle(1.6, 9.0, WC + 0.28, 0.04, 6), 0.2, 1.8)


def r_ijp(ax):
    _film(ax)
    ax.add_patch(Rectangle((1.2, WC - 0.04), 7.2, 0.08, facecolor="0.08", edgecolor="none", zorder=3))


def r_if(ax):
    _film(ax)
    _line(ax, _wiggle(2.0, 7.6, WC + 0.42, 0.06, 7), 0.15, 2.2)


def r_long_crack(ax):
    _film(ax)
    _line(ax, _wiggle(2.4, 7.4, WC, 0.12, 8, n=60), 0.12, 1.0)


def r_trans_crack(ax):
    _film(ax)
    _line(ax, _wiggle(WC - 0.6, WC + 0.6, 5.0, 0.1, 9, n=16, axis="y"), 0.12, 1.0)


def r_tungsten(ax):
    _film(ax)
    for x, y, s in ((3.4, 1.55, 0.12), (6.2, 1.38, 0.08)):
        ax.add_patch(Polygon([(x - s, y), (x - s / 2, y + s), (x + s, y + s / 2), (x + s / 2, y - s),
                              (x - s / 3, y - s * 0.8)], closed=True, facecolor=str(BRIGHT),
                             edgecolor="none", zorder=3))


def r_burn_through(ax):
    _film(ax)
    _spot(ax, 5.0, WC, 0.9, 0.55, 0.62, 0)
    _spot(ax, 5.0, WC, 0.6, 0.35, 0.08, 0)


def r_root_concavity(ax):
    def prof(img, x, y):
        dip = np.exp(-((y - WC) / 0.12) ** 2) * np.clip(1 - ((x - 5) / 3.2) ** 2, 0, None) ** 0.5
        return img - 0.26 * dip
    _film(ax, prof)


def r_excess_pen(ax):
    _film(ax)
    for x in (2.2, 3.1, 4.6, 5.3, 6.9):
        _spot(ax, x, WC, 0.45, 0.2, 0.9, 0)


def r_undercut(ax):
    _film(ax)
    _line(ax, _wiggle(1.4, 8.8, WC + WH - 0.03, 0.05, 10), 0.18, 2.4)


RT_ITEMS = [
    ("sound", "Acceptable weld (reference)", r_sound),
    ("porosity", "Porosity", r_porosity),
    ("cluster-porosity", "Cluster porosity", r_cluster),
    ("slag", "Slag inclusions", r_slag),
    ("wagon-tracks", "Elongated slag lines (wagon tracks)", r_wagon_tracks),
    ("incomplete-joint-penetration", "Incomplete joint penetration", r_ijp),
    ("incomplete-fusion", "Incomplete fusion", r_if),
    ("longitudinal-crack", "Longitudinal crack", r_long_crack),
    ("transverse-crack", "Transverse crack", r_trans_crack),
    ("tungsten-inclusion", "Tungsten inclusion", r_tungsten),
    ("burn-through", "Burn-through", r_burn_through),
    ("root-concavity", "Root concavity", r_root_concavity),
    ("excessive-penetration", "Excessive penetration", r_excess_pen),
    ("undercut", "External undercut", r_undercut),
]
RT_KEY = ("On a radiograph: darker = less metal in the beam path (voids, cracks, missing metal); "
          "lighter = more or denser metal (reinforcement, tungsten)")


def _rt_draw(ax, fn):
    fn(ax)
    ax.set_xlim(-0.05, RW + 0.05)
    ax.set_ylim(-0.05, RH + 0.05)
    clean(ax)


def radiographs():
    for slug, _, fn in RT_ITEMS:
        fig, ax = plt.subplots(figsize=(5.0, 1.6))
        _rt_draw(ax, fn)
        save(fig, f"ch08-rt-{slug}")
    key = {f"ch08-rt-{s}.png": {"answer": a, "view": "radiograph"} for s, a, _ in RT_ITEMS}
    (OUT_DIR / "ch08-radiographs-answers.json").write_text(json.dumps(key, indent=2))
    for part, items in (("1", RT_ITEMS[:8]), ("2", RT_ITEMS[8:])):
        rows = math.ceil(len(items) / 2)
        fig, axes = plt.subplots(rows, 2, figsize=(11, 2.0 * rows + 0.4))
        axes = axes.flatten()
        for ax, (_, label, fn) in zip(axes, items):
            _rt_draw(ax, fn)
            ax.set_title(label, fontsize=TITLE_SIZE, fontweight="bold")
        for ax in axes[len(items):]:
            ax.axis("off")
        fig.text(0.5, 0.005, RT_KEY, ha="center", fontsize=8.5)
        fig.tight_layout(rect=(0, 0.04, 1, 1))
        save(fig, f"ch08-rt-chart-{part}")


FIGURES = [pt_steps, mt_leakage, mt_yoke, mt_magnetization, ut_straight_beam, ut_angle_beam,
           rt_setup, rt_unsharpness, iqi_types, et_probe]

if __name__ == "__main__":
    for f in FIGURES:
        f()
    radiographs()
    print(f"{len(FIGURES)} method figures + {len(RT_ITEMS)} radiographs + 2 charts written")
