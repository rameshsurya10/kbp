"""Chapter 6 — fillet weld replicas: teaching figures and measurement drills.

Run:  python3 img/fillets.py   ->  images/diagrams/ch06-*.png + ch06-fillets-answers.json

Every drill is drawn from the constants below, in real inches, with a graduated scale
drawn in the picture, so the reading is true by construction. The PS-1 verdict for each
drill is computed by the rule functions (ps1_*) from the same constants.
"""
import json
import math
from fractions import Fraction as F

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle

from style import LINE, OUT_DIR, WELD_FILL, callout, dim, metal, save

GAUGE = "#d4d4d4"
LABEL_BOX = {"fc": "white", "ec": "none", "pad": 0.4}
FS = 9                     # minimum print font size (pt) for drills
DRILL_SIZE = (6.5, 2.45)    # wide & short drill figures
SQ2 = math.sqrt(2)
ANSWERS = {}

# ----------------------------------------------------------------- PS-1 limits (app. A)
UC_FREE = F(1, 32)          # 6.4(a) acceptable at any length
UC_LIMITED = F(1, 16)       # 6.4(b) up to this depth: <= 1 in. in any 12 in.
UC_ACCUM_MAX = F(1)
UC_WINDOW = F(12)
US_ALLOW = F(1, 16)         # 6.6(a) undersize allowance
US_FRACTION = F(1, 10)      # 6.6(a) 10 % of weld length
US_END_ZONE = F(2)          # 6.6(b)
CONVEXITY_ROWS = [(F(3, 8), F(1, 16)), (F(3, 4), F(1, 8)), (None, F(3, 16))]  # 6.7
THROAT_FACTOR = 0.707

# ----------------------------------------------------------------- drill constants
# convexity: (face width W, convexity C), inches
CX = [(F(1, 4), F(1, 32)), (F(3, 8), F(1, 16)), (F(3, 8), F(3, 32)), (F(7, 16), F(3, 32)),
      (F(1, 2), F(5, 32)), (F(3, 4), F(1, 8)), (F(3, 4), F(5, 32)), (F(13, 16), F(5, 32)),
      (F(7, 8), F(3, 16)), (F(1), F(7, 32))]
# size, T view: (nominal, horizontal leg, vertical leg)
SZ_T = [(F(5, 16), F(5, 16), F(5, 16)), (F(3, 8), F(3, 8), F(1, 4)),
        (F(1, 4), F(1, 4), F(3, 8)), (F(5, 16), F(1, 4), F(5, 16)),
        (F(1, 2), F(9, 16), F(7, 16))]
# size, concave (flat-position view): (nominal, measured legs, actual throat)
SZ_CC = [(F(5, 16), F(7, 16), F(1, 4)), (F(3, 8), F(7, 16), F(7, 32)),
         (F(1, 2), F(9, 16), F(11, 32))]
# undercut, single cross-section depth
UC_SEC = [F(1, 16), F(1, 32), F(3, 32)]
# undercut strips: (weld length, [(start, end, depth), ...])
UC_STRIP = [
    (F(12), [(F(2), F(5, 2), F(1, 16)), (F(5), F(8), F(1, 32)), (F(10), F(41, 4), F(1, 16))]),
    (F(12), [(F(1), F(3, 2), F(1, 16)), (F(6), F(27, 4), F(1, 16)), (F(9), F(11), F(1, 32))]),
    (F(18), [(F(4), F(6), F(1, 32)), (F(21, 2), F(45, 4), F(1, 16)), (F(13), F(27, 2), F(1, 16))]),
    (F(24), [(F(2), F(3), F(1, 16)), (F(8), F(11), F(1, 32)), (F(16), F(17), F(1, 16))]),
    (F(12), [(F(3), F(5), F(1, 32)), (F(15, 2), F(31, 4), F(3, 32))]),
]
# undersize strips: (weld length, [(start, end, amount under nominal), ...])
US_STRIP = [
    (F(20), [(F(6), F(7), F(1, 16)), (F(12), F(25, 2), F(1, 16))]),
    (F(20), [(F(5), F(13, 2), F(1, 16)), (F(11), F(12), F(1, 16))]),
    (F(16), [(F(1), F(2), F(1, 16))]),
    (F(10), [(F(4), F(5), F(1, 16))]),
    (F(24), [(F(8), F(9), F(1, 16)), (F(43, 2), F(45, 2), F(1, 16))]),
    (F(18), [(F(7), F(15, 2), F(1, 8))]),
]


# ----------------------------------------------------------------- PS-1 rule functions
def frac(v):
    """Inch value as a shop fraction string: 0.4375 -> '7/16', 1.25 -> '1-1/4'."""
    v = F(v).limit_denominator(64)
    whole, rem = divmod(v.numerator, v.denominator)
    if rem == 0:
        return str(whole)
    part = f"{rem}/{v.denominator}"
    return f"{whole}-{part}" if whole else part


def ps1_convexity(w, c):
    for limit, cmax in CONVEXITY_ROWS:
        if limit is None or w <= limit:
            ok = c <= cmax
            row = f"W {'over 3/4' if limit is None else 'in row up to ' + frac(limit)}"
            return ok, f"{row} -> max C {frac(cmax)}; C {frac(c)} " + \
                ("<= limit: ACCEPT" if ok else "> limit: REJECT") + " (PS-1 6.7)"
    raise ValueError("unreachable")


def max_window(segments, length, window=UC_WINDOW):
    """Largest accumulated length of `segments` inside any `window` placed on the weld."""
    if length <= window:
        return sum(e - s for s, e in segments)
    starts = {F(0), length - window}
    for s, e in segments:
        starts.update({s, e - window})
    best = F(0)
    for a in starts:
        a = min(max(a, F(0)), length - window)
        tot = sum(max(F(0), min(e, a + window) - max(s, a)) for s, e in segments)
        best = max(best, tot)
    return best


def ps1_undercut(length, segs):
    deep = [s for s in segs if s[2] > UC_LIMITED]
    mid = [(s, e) for s, e, d in segs if UC_FREE < d <= UC_LIMITED]
    if deep:
        return False, f"undercut {frac(deep[0][2])} deep is over 1/16 in.: REJECT (PS-1 6.4(c))"
    worst = max_window(mid, length)
    first = sum(max(F(0), min(e, UC_WINDOW) - s) for s, e in mid)
    ok = worst <= UC_ACCUM_MAX
    return ok, (f"over-1/32-to-1/16 undercut: first 12 in. = {frac(first)} in.; worst 12 in. "
                f"window = {frac(worst)} in. vs 1 in. max -> "
                + ("ACCEPT" if ok else "REJECT") + " (PS-1 6.4(b)); 1/32 in. segments are "
                "acceptable at any length (6.4(a))")


def ps1_undersize(length, zones):
    if any(z[2] > US_ALLOW for z in zones):
        return False, "a zone is more than 1/16 in. under nominal: REJECT (PS-1 6.6(a))"
    total = sum(e - s for s, e, _ in zones)
    allow = length * US_FRACTION
    in_end = [z for z in zones if z[0] < US_END_ZONE or z[1] > length - US_END_ZONE]
    msgs = [f"total undersize {frac(total)} in. vs 10% x {frac(length)} = {float(allow):g} in."]
    ok = total <= allow
    if in_end:
        msgs.append("undersize lies within 2 in. of an end (6.6(b))")
        ok = False
    return ok, "; ".join(msgs) + (" -> ACCEPT" if ok else " -> REJECT") + " (PS-1 6.6)"


def record(name, shows, reading, ps1, notes=""):
    ANSWERS[f"{name}.png"] = {"shows": shows, "reading": reading, "ps1": ps1, "notes": notes}


# ----------------------------------------------------------------- drawing helpers
def off(ax, xlim, ylim, equal=True):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    if equal:
        ax.set_aspect("equal")
    ax.axis("off")


def tag(ax, text):
    ax.text(0.0, 1.0, text, transform=ax.transAxes, ha="left", va="top", fontsize=FS,
            bbox={"boxstyle": "square,pad=0.2", "fc": "white", "ec": "black", "lw": 0.6})


def drill_fig():
    fig, ax = plt.subplots(figsize=DRILL_SIZE)
    fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
    return fig, ax


def _tick_level(pos, minor, label_step):
    n = round(pos / minor)
    per_label = round(label_step / minor)
    if n % per_label == 0:
        return 2
    if per_label % 2 == 0 and n % (per_label // 2) == 0:
        return 1
    return 0


def ruler(ax, origin, length, minor, label_step, vertical=False, side=1, depth=0.12,
          fmt=frac, unit=""):
    """Graduated scale. `origin` = zero point on the measuring edge.

    side=+1: body lies on the +y (or +x) side of the edge, ticks run into the body.
    """
    x0, y0 = origin
    tick = (0.35 * depth, 0.5 * depth, 0.68 * depth)
    if vertical:
        ax.add_patch(Rectangle((x0, y0) if side > 0 else (x0 - depth, y0), depth,
                               float(length), fc="white", ec="black", lw=1.0, zorder=7))
    else:
        ax.add_patch(Rectangle((x0, y0) if side > 0 else (x0, y0 - depth), float(length),
                               depth, fc="white", ec="black", lw=1.0, zorder=7))
    n = round(length / minor)
    for i in range(n + 1):
        p = i * minor
        lv = _tick_level(p, minor, label_step)
        t = tick[lv] * side
        if vertical:
            ax.plot([x0, x0 + t], [y0 + p, y0 + p], color="black", lw=0.8, zorder=8)
        else:
            ax.plot([x0 + p, x0 + p], [y0, y0 + t], color="black", lw=0.8, zorder=8)
        if lv == 2:
            lab = fmt(p) + (unit if i == n else "")
            if vertical:
                ax.text(x0 + side * depth * 1.1, y0 + p, lab, zorder=9,
                        ha="left" if side > 0 else "right", va="center", fontsize=FS,
                        bbox=LABEL_BOX)
            else:
                ax.text(x0 + p, y0 + side * depth * 1.08, lab, zorder=9,
                        ha="center", va="bottom" if side > 0 else "top", fontsize=FS)


def proj(ax, a, b):
    """Dashed projection line onto a scale."""
    ax.plot([a[0], b[0]], [a[1], b[1]], ls=(0, (3, 2)), lw=0.8, color="black", zorder=6)


def rot(pts):
    """T-joint local coords -> flat-position view (face up, root down)."""
    return [((x - y) / SQ2, (x + y) / SQ2) for x, y in pts]


def face_curve(a, b, bulge, n=60):
    """Fillet face from toe (a,0) to toe (0,b); bulge >0 convex, <0 concave (max offset)."""
    t = np.linspace(0, 1, n)
    x, y = a * (1 - t), b * t
    nx, ny = b / math.hypot(a, b), a / math.hypot(a, b)   # outward normal of the chord
    off_ = bulge * np.sin(np.pi * t)
    return list(zip(x + off_ * nx, y + off_ * ny))


def tee_local(t, ext_x, ext_y):
    base = [(-t, -t), (ext_x, -t), (ext_x, 0), (-t, 0)]
    stem = [(-t, 0), (0, 0), (0, ext_y), (-t, ext_y)]
    return base, stem


def draw_tee(ax, t, ext_x, ext_y, rotate=False):
    base, stem = tee_local(t, ext_x, ext_y)
    if rotate:
        base, stem = rot(base), rot(stem)
    metal(ax, base)
    metal(ax, stem)


def draw_fillet(ax, a, b, bulge, rotate=False):
    pts = [(0, 0)] + face_curve(a, b, bulge)
    ax.add_patch(Polygon(rot(pts) if rotate else pts, closed=True, fc=WELD_FILL, ec="black",
                         lw=LINE, zorder=3))


def plan_bead(ax, x0, x1, hw, ripple=0.4, narrow=()):
    """Plan view of a weld bead along x with ripple marks; `narrow`=[(s,e,factor)]."""
    xs = np.linspace(x0, x1, 400)
    w = np.full_like(xs, hw)
    for s, e, k in narrow:
        m = (xs >= s) & (xs <= e)
        w[m] = hw * k
    top = list(zip(xs, w))
    bot = list(zip(xs[::-1], -w[::-1]))
    ax.add_patch(Polygon(top + bot, closed=True, fc=WELD_FILL, ec="black", lw=1.1, zorder=3))
    for x in np.arange(x0 + ripple, x1 - 0.05, ripple):
        i = min(np.searchsorted(xs, x), len(xs) - 1)
        yy = np.linspace(-w[i] * 0.85, w[i] * 0.85, 15)
        ax.plot(x - 0.6 * ripple * (yy / hw) ** 2, yy, color="#4a4a4a", lw=0.5, zorder=4)


def strip_axes(length):
    fig, ax = drill_fig()
    off(ax, (-0.9, float(length) + 0.9), (-1.85, 1.25), equal=False)
    ax.add_patch(Rectangle((-0.7, -0.75), float(length) + 1.4, 1.5, fc="white", ec="black",
                           lw=1.0, zorder=1))
    return fig, ax


def strip_ruler(ax, length):
    minor = F(1, 4) if length <= 18 else F(1, 2)
    step = F(1) if length <= 18 else F(2)
    ruler(ax, (0, -0.95), length, minor, step, side=-1, depth=0.55,
          fmt=lambda p: frac(p), unit=" in.")


# ================================================================= TEACHING FIGURES
def fig_anatomy():
    fig, ax = plt.subplots(figsize=(6.5, 4.6))
    L, cb = 1.4, 0.26
    draw_tee(ax, 0.45, 3.0, 2.7)
    draw_fillet(ax, L, L, cb)
    # chord & throats
    ax.plot([L, 0], [0, L], ls="--", lw=1.0, color="black", zorder=5)
    mid = (L / 2, L / 2)
    apex = (L / 2 + cb / SQ2, L / 2 + cb / SQ2)
    o = 0.07
    dim(ax, (o, -o), (mid[0] + o, mid[1] - o))           # theoretical throat
    dim(ax, (-o, o), (apex[0] - o, apex[1] + o))         # actual throat
    dim(ax, mid, apex)                                   # convexity
    callout(ax, "theoretical throat\n(= effective throat)", (0.45, 0.31), (2.75, 0.3),
            ha="left")
    callout(ax, "actual throat\n(root to face)", (0.33, 0.47), (-1.55, 1.5))
    callout(ax, "convexity C", (mid[0] + 0.1, mid[1] + 0.1), (2.75, 1.15), ha="left")
    # face width W along the chord, offset outward
    n = np.array([1, 1]) / SQ2 * 0.75
    t1, t2 = np.array([L, 0]) + n, np.array([0, L]) + n
    proj(ax, (L, 0), t1)
    proj(ax, (0, L), t2)
    dim(ax, tuple(t1), tuple(t2))
    ax.text(*(t1 + t2) / 2 + np.array([0.2, 0.2]), "face width W (toe to toe)",
            fontsize=9.5, ha="center", va="center", rotation=-45)
    # legs
    dim(ax, (0, -0.75), (L, -0.75))
    ax.text(L / 2, -0.95, "leg", ha="center", va="top", fontsize=9.5)
    dim(ax, (-0.75, 0), (-0.75, L))
    ax.text(-0.85, L / 2, "leg", ha="right", va="center", fontsize=9.5)
    callout(ax, "toe", (L, 0), (2.3, -0.9))
    callout(ax, "toe", (0, L), (0.5, 2.35))
    callout(ax, "face", face_curve(L, L, cb)[18], (2.6, 2.3))
    callout(ax, "root", (0.02, 0.02), (-1.3, -0.75))
    off(ax, (-1.9, 4.3), (-1.3, 2.8))
    save(fig, "ch06-fillet-anatomy")


def fig_convex_concave():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.7))
    L = 1.3
    for ax, bulge in zip(axs, (0.24, -0.24)):
        draw_tee(ax, 0.4, 2.6, 2.4)
        draw_fillet(ax, L, L, bulge)
        if bulge > 0:
            s = L
            note = "CONVEX: the largest right\ntriangle inside the weld\nuses the LEGS.\nSize = leg."
        else:
            s = (L / SQ2 + bulge) * SQ2           # triangle whose hypotenuse touches the face
            note = "CONCAVE: the face dips\ninside the legs, so the\ntriangle is smaller.\n" \
                   "Size = actual throat / 0.707."
        ax.add_patch(Polygon([(0, 0), (s, 0), (0, s)], closed=True, fill=False, ls="--",
                             lw=1.2, ec="black", zorder=5))
        dim(ax, (0, -0.65), (L, -0.65))
        ax.text(L / 2, -0.82, "leg", ha="center", va="top", fontsize=9)
        if bulge < 0:
            dim(ax, (0.02, 0.02), (s / 2, s / 2))
            callout(ax, "actual\nthroat", (s / 4, s / 4), (2.0, 1.35))
            dim(ax, (0, -1.25), (s, -1.25))
            ax.text(s + 0.1, -1.25, "size", fontsize=9, va="center")
        ax.text(1.1, -2.25, note, ha="center", va="center", fontsize=9)
        off(ax, (-0.6, 2.8), (-2.95, 2.5))
    fig.tight_layout()
    save(fig, "ch06-convex-vs-concave")


def fig_unequal():
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    a, b = 1.0, 1.7
    draw_tee(ax, 0.4, 3.0, 2.3)
    draw_fillet(ax, a, b, 0.08)
    ax.add_patch(Polygon([(0, 0), (a, 0), (0, a)], closed=True, fill=False, ls="--", lw=1.2,
                         ec="black", zorder=5))
    dim(ax, (0, -0.65), (a, -0.65))
    ax.text(a / 2, -0.82, "short leg", ha="center", va="top", fontsize=9.5)
    dim(ax, (-0.65, 0), (-0.65, b))
    ax.text(-0.75, b / 2, "long\nleg", ha="right", va="center", fontsize=9.5)
    callout(ax, "largest equal-leg\ntriangle that fits", (0.3, 0.45), (2.3, 1.4))
    ax.text(4.3, 0.6, "Unequal-leg fillet:\nthe SIZE is the\nSHORTER leg.\n\nThe extra length "
            "on\nthe long leg adds\nno credited size.", ha="left", va="center", fontsize=9.5)
    off(ax, (-1.4, 6.2), (-1.2, 2.4))
    save(fig, "ch06-unequal-legs")


def fig_convexity_measure():
    fig, (ax, tx) = plt.subplots(1, 2, figsize=(6.6, 3.2),
                                 gridspec_kw={"width_ratios": [1.15, 1]})
    W, C = 1.0, 0.18
    L = W / SQ2
    h = W / 2
    draw_tee(ax, 0.22, L + 0.35, L + 0.35, rotate=True)
    draw_fillet(ax, L, L, C, rotate=True)
    ax.plot([-W / 2 - 0.15, W / 2 + 0.15], [h, h], ls="--", lw=1.0, color="black", zorder=5)
    yw = h + C + 0.2
    proj(ax, (-W / 2, h), (-W / 2, yw + 0.04))
    proj(ax, (W / 2, h), (W / 2, yw + 0.04))
    dim(ax, (-W / 2, yw), (W / 2, yw))
    ax.text(0, yw + 0.04, "W", ha="center", va="bottom", fontsize=10)
    ax.plot([0, W / 2 + 0.3], [h + C, h + C], ls=(0, (3, 2)), lw=0.8, color="black")
    dim(ax, (W / 2 + 0.25, h), (W / 2 + 0.25, h + C))
    ax.text(W / 2 + 0.31, h + C / 2, "C", ha="left", va="center", fontsize=10, zorder=9,
            bbox=LABEL_BOX)
    off(ax, (-0.8, 0.95), (-0.04, yw + 0.17))
    txt = ("Face up (T-joint turned 45 deg).\n\n"
           "W = face width, toe to toe.\n"
           "C = convexity: height of the\n      face above the dashed\n"
           "      toe-to-toe line.\n\n"
           "PS-1 6.7       maximum C\n"
           "W 3/8 or less ......... 1/16\n"
           "W over 3/8 to 3/4 ... 1/8\n"
           "W over 3/4 ............ 3/16\n\n"
           "1. Measure W. 2. Pick the row.\n3. Measure C. 4. Compare.")
    tx.text(0.0, 0.5, txt, ha="left", va="center", fontsize=8.5, family="DejaVu Sans Mono",
            transform=tx.transAxes)
    tx.axis("off")
    fig.tight_layout()
    save(fig, "ch06-convexity-measure")


def fig_undercut():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.3), gridspec_kw={"width_ratios": [1, 1.25]})
    ax = axs[0]
    L = 1.2
    draw_tee(ax, 0.4, 2.6, 2.1)
    draw_fillet(ax, L, L, 0.15)
    ax.add_patch(Polygon([(L - 0.01, 0.001), (L + 0.26, 0.001), (L + 0.1, -0.16)],
                         closed=True, fc="white", ec="black", lw=1.2, zorder=4))
    callout(ax, "undercut at the toe", (L + 0.12, -0.06), (1.6, -0.95))
    ax.add_patch(Rectangle((L - 0.3, -0.35), 0.75, 0.5, fill=False, ls=":", lw=1.0, zorder=6))
    off(ax, (-0.5, 2.7), (-1.3, 2.2))
    ax = axs[1]                                   # enlarged detail
    metal(ax, [(-1.6, -1.2), (2.0, -1.2), (2.0, 0), (0.9, 0), (0.35, -0.55), (0.0, 0),
               (-1.6, 0)])
    ax.add_patch(Polygon([(-1.6, 0), (0.0, 0), (-0.25, 0.25), (-1.6, 0.95)], closed=True,
                         fc=WELD_FILL, ec="black", lw=LINE, zorder=3))
    ax.plot([-0.1, 1.1], [0, 0], ls="--", lw=1.0, color="black", zorder=5)
    dim(ax, (1.45, 0), (1.45, -0.55))
    proj(ax, (0.35, -0.55), (1.55, -0.55))
    ax.text(1.55, -0.27, "depth", fontsize=9, va="center", zorder=9,
            bbox={"fc": "white", "ec": "none", "pad": 0.5})
    ax.text(-1.0, 0.25, "weld", fontsize=9, ha="center")
    ax.text(0.3, 0.75, "Measure from the base-metal\nsurface (dashed) to the\nbottom of "
            "the groove.", fontsize=9, ha="center", va="center")
    ax.text(0.2, -1.55, "PS-1 6.4: to 1/32 any length; over 1/32 to 1/16\n<= 1 in. in any "
            "12 in.; over 1/16 reject", fontsize=8.5, ha="center", va="center")
    off(ax, (-1.7, 2.4), (-1.95, 1.25))
    fig.tight_layout()
    save(fig, "ch06-undercut")


def fig_overlap():
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    L = 1.2
    draw_tee(ax, 0.4, 3.4, 2.1)
    roll = [(L + 0.55, 0.0), (L + 0.5, 0.12), (L + 0.25, 0.22)]
    face = face_curve(L, L, 0.22)
    pts = [(0, 0), (L, 0)] + roll + face[8:]
    ax.add_patch(Polygon(pts, closed=True, fc=WELD_FILL, ec="black", lw=LINE, zorder=3))
    ax.plot([L, L + 0.55], [0.0, 0.0], color="black", lw=2.6, zorder=6)
    callout(ax, "weld metal rolled over the\nsurface but NOT fused to it", (L + 0.4, 0.02),
            (2.9, 0.95))
    callout(ax, "true toe", (L, 0), (2.0, -0.85))
    ax.text(4.35, -0.15, "OVERLAP\n\nPS-1 6.10:\nnot acceptable.\n\nIt makes a sharp\n"
            "notch that hides\nlack of fusion.", ha="left", va="center", fontsize=9.5)
    off(ax, (-0.6, 5.9), (-1.2, 2.2))
    save(fig, "ch06-overlap")


def fig_undersize_length():
    fig, ax = plt.subplots(figsize=(6.3, 3.2))
    length = 24                          # deliberately unlike drill us-01 (20 in.) so it gives nothing away
    zones = [(5, 6), (15, 15.75)]
    off(ax, (-0.9, length + 0.9), (-2.95, 1.9), equal=False)
    ax.add_patch(Rectangle((-0.7, -0.75), length + 1.4, 1.5, fc="white", ec="black", lw=1.0))
    for x0 in (0, length - 2):
        ax.add_patch(Rectangle((x0, -0.72), 2, 1.44, fill=False, hatch="xx", lw=0,
                               ec="#888888", zorder=2))
    plan_bead(ax, 0, length, 0.3, narrow=[(s, e, 0.62) for s, e in zones])
    for s, e in zones:
        ax.plot([s, s, e, e], [0.32, 0.45, 0.45, 0.32], color="black", lw=1.0)
        ax.text((s + e) / 2, 0.5, "1/16 under", ha="center", va="bottom", fontsize=8.5)
        proj(ax, (s, -0.3), (s, -0.95))
        proj(ax, (e, -0.3), (e, -0.95))
    ax.text(1, 0.95, "no undersize\nin end 2 in.", ha="center", va="bottom", fontsize=8.5)
    ax.text(length - 1, 0.95, "no undersize\nin end 2 in.", ha="center", va="bottom",
            fontsize=8.5)
    ruler(ax, (0, -0.95), F(length), F(1, 2), F(2), side=-1, depth=0.55, unit=" in.")
    ax.text(length / 2, -2.45, "24 in. weld: allowed undersize = 10% x 24 = 2.4 in. total.\n"
            "Here 1 + 3/4 = 1-3/4 in., none in the end zones -> ACCEPT",
            ha="center", va="center", fontsize=8.5)
    save(fig, "ch06-undersize-length")


def fig_replica():
    fig, ax = plt.subplots(figsize=(6.5, 4.4))
    k, ang = 0.55, math.radians(35)

    def P(x, y, z):
        return (x + k * y * math.cos(ang), z + k * y * math.sin(ang))

    def face(pts, fc="white", lw=1.2, z=2, **kw):
        ax.add_patch(Polygon([P(*p) for p in pts], closed=True, fc=fc, ec="black", lw=lw,
                             zorder=z, **kw))

    # bench
    face([(-1.5, -1.5, -0.4), (8.5, -1.5, -0.4), (8.5, 5.5, -0.4), (-1.5, 5.5, -0.4)],
         fc="#f2f2f2", lw=0.8, z=1)
    for i in range(1, 8):
        ax.plot(*zip(P(-1.5 + 1.25 * i, -1.5, -0.4), P(-1.5 + 1.25 * i - 0.6, 5.5, -0.4)),
                color="#bdbdbd", lw=0.6, zorder=1)
    X, t, ys, h, leg = 6.0, 0.4, 2.0, 2.4, 0.55
    # base plate
    face([(0, 0, 0), (X, 0, 0), (X, 4, 0), (0, 4, 0)], fc="#fafafa")
    face([(0, 0, -t), (X, 0, -t), (X, 0, 0), (0, 0, 0)], fc="#e6e6e6")
    face([(X, 0, -t), (X, 4, -t), (X, 4, 0), (X, 0, 0)], fc="#d0d0d0")
    # stem
    face([(0, ys, 0), (X, ys, 0), (X, ys, h), (0, ys, h)], fc="#f4f4f4")
    face([(0, ys, h), (X, ys, h), (X, ys + t, h), (0, ys + t, h)], fc="#e0e0e0")
    face([(X, ys, 0), (X, ys + t, 0), (X, ys + t, h), (X, ys, h)], fc="#cfcfcf")
    # fillet on the near side: sloped face + end triangle, with ripples
    face([(0, ys - leg, 0), (X, ys - leg, 0), (X, ys, leg), (0, ys, leg)], fc=WELD_FILL, z=3)
    face([(X, ys - leg, 0), (X, ys, 0), (X, ys, leg)], fc="#7d7d7d", z=3)
    for x in np.arange(0.3, X, 0.3):
        ax.plot(*zip(P(x, ys - leg, 0), P(x + 0.12, ys - leg / 2, leg / 2), P(x, ys, leg)),
                color="#4d4d4d", lw=0.5, zorder=4)
    # fillet gauge standing in the plane x = 2.2, notch over the weld
    gx = 2.2
    g = [(gx, ys - leg - 1.6, 0), (gx, ys - leg, 0), (gx, ys - leg, leg), (gx, ys, leg),
         (gx, ys, leg + 1.3), (gx, ys - leg - 1.6, leg + 1.3)]
    face(g, fc=GAUGE, z=5, alpha=0.92)
    ax.add_patch(Circle(P(gx, ys - leg - 1.15, leg + 0.95), 0.12, fc="white", ec="black",
                        lw=0.8, zorder=6))
    ax.text(*P(gx, ys - leg - 0.75, 0.45), "5/16", fontsize=8, ha="center", va="center",
            zorder=7)
    ax.text(*P(X - 0.6, 0.0, -t / 2), "R-07", fontsize=8, ha="center", va="center", zorder=7)
    callout(ax, "fillet weld gauge\n(leg blade)", P(gx, ys - leg - 1.2, leg + 1.1), (0.0, 3.6))
    callout(ax, "plastic weld replica\n(T-joint, fillet weld)", P(4.6, ys - leg / 2, leg / 2),
            (6.6, 3.5))
    callout(ax, "replica ID", P(X - 0.6, 0, -t / 2), (7.4, -1.1))
    callout(ax, "bench", P(1.0, -1.2, -0.4), (-0.6, -1.5))
    off(ax, (-1.8, 9.6), (-1.9, 4.3))
    save(fig, "ch06-replica-photo-style")


# ================================================================= DRILLS
def drill_convexity(i, w, c):
    name = f"ch06-cx-{i:02d}"
    fig, ax = drill_fig()
    W, C = float(w), float(c)
    L = W / SQ2
    h = W / 2
    draw_tee(ax, 0.22, L + 0.3, L + 0.3, rotate=True)
    draw_fillet(ax, L, L, C, rotate=True)
    xr = W / 2 + 0.28                                  # C scale position
    ax.plot([-W / 2, xr], [h, h], ls="--", lw=0.9, color="black", zorder=6)
    proj(ax, (0, h + C), (xr, h + C))
    ruler(ax, (xr, h), F(1, 4), F(1, 32), F(1, 16), vertical=True, side=1, depth=0.11)
    yr = h + 0.25 + 0.06                               # W ruler above the face
    span = math.ceil((W + 0.13) * 8) / 8
    proj(ax, (-W / 2, h), (-W / 2, yr))
    proj(ax, (W / 2, h), (W / 2, yr))
    ruler(ax, (-W / 2, yr), F(span).limit_denominator(16), F(1, 16),
          F(1, 8) if span <= 0.625 else F(1, 4), side=1, depth=0.12)
    tag(ax, name[5:].upper())
    off(ax, (-W / 2 - 0.35, xr + 0.42), (-0.06, yr + 0.22))
    save(fig, name)
    ok, why = ps1_convexity(w, c)
    record(name, "convex fillet, face up; W scale (1/16 in.) above, C scale (1/32 in.) right",
           f"W = {frac(w)} in.; C = {frac(c)} in.", why,
           "C is read where the dashed line from the face crown meets the right-hand scale "
           "(zero = dashed toe-to-toe line).")
    return ok


def drill_size_t(i, nom, a, b):
    name = f"ch06-sz-{i:02d}"
    fig, ax = drill_fig()
    t = 0.15
    draw_tee(ax, t, float(max(a, b)) + 0.3, float(max(a, b)) + 0.15)
    draw_fillet(ax, float(a), float(b), 1 / 48)
    yr = -t - 0.06
    proj(ax, (0, 0), (0, yr))
    proj(ax, (float(a), 0), (float(a), yr))
    ruler(ax, (0, yr), F(5, 8) if max(a, b) <= F(1, 2) else F(3, 4), F(1, 16), F(1, 4),
          side=-1, depth=0.12)
    xr = -t - 0.06
    proj(ax, (0, 0), (xr, 0))
    proj(ax, (0, float(b)), (xr, float(b)))
    ruler(ax, (xr, 0), F(5, 8) if max(a, b) <= F(1, 2) else F(3, 4), F(1, 16), F(1, 4),
          vertical=True, side=-1, depth=0.12)
    top = float(max(a, b)) + 0.15
    ax.text(float(max(a, b)) + 0.55, top / 2, f"Nominal {frac(nom)}", fontsize=10,
            ha="left", va="center", bbox={"fc": "white", "ec": "black", "lw": 0.8})
    tag(ax, name[5:].upper())
    off(ax, (xr - 0.8, float(max(a, b)) + 1.6), (yr - 0.27, max(top, 0.75) + 0.05))
    save(fig, name)
    size = min(a, b)
    under = nom - size
    if under <= 0:
        ok, why = True, f"size = shorter leg {frac(size)} >= nominal {frac(nom)}: ACCEPT " \
                        "(oversize leg acceptable, PS-1 6.6(c))"
    elif under <= US_ALLOW:
        ok, why = None, f"size = shorter leg {frac(size)}, 1/16 under nominal: acceptable " \
                        "ONLY for <= 10% of weld length and not within 2 in. of an end " \
                        "(PS-1 6.6(a)/(b))"
    else:
        ok, why = False, f"size = shorter leg {frac(size)}, {frac(under)} under nominal " \
                         f"{frac(nom)}: more than 1/16 under -> REJECT (PS-1 6.6(a))"
    record(name, "fillet section (T view) with horizontal & vertical leg scales, 1/16 in.",
           f"horizontal leg = {frac(a)} in.; vertical leg = {frac(b)} in.; size = {frac(size)}"
           " in.", why, "Nominal label is the question input, not the answer.")
    return ok


def drill_size_concave(i, nom, legs, thr):
    name = f"ch06-sz-{i:02d}"
    fig, ax = drill_fig()
    L = float(legs)
    dip = L / SQ2 - float(thr)
    assert dip > 0, name
    draw_tee(ax, 0.2, L + 0.25, L + 0.25, rotate=True)
    draw_fillet(ax, L, L, -dip, rotate=True)
    xr = L / SQ2 + 0.25
    proj(ax, (0, 0), (xr, 0))
    proj(ax, (0, float(thr)), (xr, float(thr)))
    ax.plot([0, 0], [0, float(thr)], lw=0.8, color="black", ls=":", zorder=6)
    ruler(ax, (xr, 0), F(7, 16) if thr <= F(3, 8) else F(1, 2), F(1, 32), F(1, 16),
          vertical=True, side=1, depth=0.1)
    ax.text(xr + 0.42, L / SQ2 * 0.55, f"Nominal {frac(nom)}\nlegs measured {frac(legs)}",
            fontsize=10, ha="left", va="center", bbox={"fc": "white", "ec": "black",
                                                       "lw": 0.8})
    tag(ax, name[5:].upper())
    off(ax, (-L / SQ2 - 0.32, xr + 1.75), (-0.06, L / SQ2 + 0.2))
    save(fig, name)
    need = THROAT_FACTOR * float(nom)
    ok = float(thr) >= need
    why = (f"concave: actual throat {frac(thr)} = {float(thr):.3f} in. vs required 0.707 x "
           f"{frac(nom)} = {need:.4f} in. -> " + ("ACCEPT" if ok else "REJECT") +
           " (PS-1 6.7 concave rule); legs do not decide a concave fillet")
    record(name, "concave fillet, face up; throat scale (1/32 in.) from the root, zero at root",
           f"actual throat = {frac(thr)} in. ({float(thr):.3f})", why,
           "Throat is the dotted vertical from the root to the lowest point of the dished face.")
    return ok


def _section_base(ax):
    metal(ax, [(-1.0, -0.42), (0.9, -0.42), (0.9, 0), (-1.0, 0)])


def drill_undercut_section(i, d):
    name = f"ch06-uc-{i:02d}"
    fig, ax = drill_fig()
    D = float(d)
    g1, gb = 0.11, 0.045                                # groove width at surface, bottom x
    metal(ax, [(-0.32, -0.17), (0.6, -0.17), (0.6, 0), (g1, 0), (gb, -D), (0.0, 0),
               (-0.32, 0)])
    ax.add_patch(Polygon([(-0.32, 0), (0.0, 0), (-0.035, 0.045), (-0.32, 0.105)],
                         closed=True, fc=WELD_FILL, ec="black", lw=LINE, zorder=3))
    xr = 0.24
    ax.plot([g1, xr], [0, 0], ls="--", lw=0.9, color="black", zorder=6)
    proj(ax, (gb, -D), (xr, -D))
    ruler(ax, (xr, -F(1, 8)), F(1, 8), F(1, 32), F(1, 32), vertical=True, side=1,
          depth=0.04, fmt=lambda p: "0" if p == F(1, 8) else frac(abs(F(1, 8) - p)))
    ax.text(xr + 0.02, 0.035, "depth below surface, in.", fontsize=FS, ha="left",
            va="bottom")
    ax.text(-0.2, 0.03, "weld", fontsize=FS, ha="center")
    ax.text(-0.15, -0.1, "base metal", fontsize=FS, ha="center", zorder=9,
            bbox={"fc": "white", "ec": "none", "pad": 0.5})
    tag(ax, name[5:].upper())
    off(ax, (-0.34, 0.62), (-0.18, 0.13))
    save(fig, name)
    if d <= UC_FREE:
        ok, why = True, "<= 1/32 in.: acceptable at any length (PS-1 6.4(a))"
    elif d <= UC_LIMITED:
        ok, why = None, "over 1/32 to 1/16 in.: acceptable only if accumulated length " \
                        "<= 1 in. in any 12 in. (PS-1 6.4(b))"
    else:
        ok, why = False, "over 1/16 in.: REJECT at any length (PS-1 6.4(c))"
    record(name, "enlarged section at a weld toe with an undercut groove; depth scale 1/32 in.",
           f"undercut depth = {frac(d)} in.", why,
           "Scale zero is level with the base-metal surface (dashed); read downward.")
    return ok


def _strip_marks(ax, items, label_fn, y_lab=0.42):
    for s, e, v in items:
        proj(ax, (float(s), -0.3), (float(s), -0.95))
        proj(ax, (float(e), -0.3), (float(e), -0.95))
        ax.plot([float(s), float(s), float(e), float(e)], [0.34, y_lab, y_lab, 0.34],
                color="black", lw=0.9, zorder=5)
        ax.text((float(s) + float(e)) / 2, y_lab + 0.03, label_fn(v), ha="center",
                va="bottom", fontsize=FS, zorder=9)


def drill_undercut_strip(i, length, segs):
    name = f"ch06-uc-{i:02d}"
    fig, ax = strip_axes(length)
    plan_bead(ax, 0, float(length), 0.3)
    for s, e, _ in segs:
        ax.plot([float(s), float(e)], [0.315, 0.315], color="black", lw=3.2,
                solid_capstyle="butt", zorder=6)
    _strip_marks(ax, segs, lambda d: f"{frac(d)} deep")
    strip_ruler(ax, length)
    ax.text(float(length) + 0.85, 0.85, "plan view: undercut along the upper toe (heavy line)",
            ha="right", va="bottom", fontsize=FS)
    tag(ax, name[5:].upper())
    save(fig, name)
    ok, why = ps1_undercut(length, segs)
    rd = "; ".join(f"{frac(s)} to {frac(e)} in. ({frac(e - s)} long, {frac(d)} deep)"
                   for s, e, d in segs)
    record(name, f"plan view of a {frac(length)} in. fillet with undercut segments; inch scale",
           f"weld length {frac(length)} in.; segments: {rd}", why,
           "Depth labels are question inputs; lengths are read from the scale via the dashed "
           "lines.")
    return ok


def drill_undersize_strip(i, length, zones):
    name = f"ch06-us-{i:02d}"
    fig, ax = strip_axes(length)
    plan_bead(ax, 0, float(length), 0.3,
              narrow=[(float(s), float(e), 0.62 if u <= US_ALLOW else 0.45)
                      for s, e, u in zones])
    _strip_marks(ax, zones, lambda u: f"{frac(u)} under")
    strip_ruler(ax, length)
    ax.text(float(length) + 0.85, 0.85, "plan view: undersize zones bracketed",
            ha="right", va="bottom", fontsize=FS)
    tag(ax, name[5:].upper())
    save(fig, name)
    ok, why = ps1_undersize(length, zones)
    rd = "; ".join(f"{frac(s)} to {frac(e)} in. ({frac(e - s)} long, {frac(u)} under)"
                   for s, e, u in zones)
    record(name, f"plan view of a {frac(length)} in. fillet with undersize zones; inch scale",
           f"weld length {frac(length)} in.; zones: {rd}", why,
           "Amount-under labels are question inputs; lengths and positions come from the "
           "scale.")
    return ok


def drill_id_overlap(name):
    fig, ax = drill_fig()
    L = 0.55
    draw_tee(ax, 0.2, 1.6, 0.85)
    face = face_curve(L, L, 0.1)
    nose = [(L + 0.24, 0.0), (L + 0.28, 0.03), (L + 0.26, 0.065), (L + 0.17, 0.09),
            (L + 0.05, 0.085)]
    ax.add_patch(Polygon([(0, 0)] + nose + face[6:], closed=True, fc=WELD_FILL,
                         ec="black", lw=LINE, zorder=3))
    ax.plot([L, L + 0.24], [0, 0], color="black", lw=2.2, zorder=6)
    tag(ax, name[5:].upper())
    off(ax, (-0.45, 2.3), (-0.3, 0.9))
    save(fig, name)


def drill_id_plan(name, kind):
    from matplotlib.patches import Ellipse
    fig, ax = drill_fig()
    off(ax, (-0.4, 9.4), (-1.3, 1.45), equal=False)
    ax.add_patch(Rectangle((-0.3, -1.1), 9.6, 2.2, fc="white", ec="black", lw=1.0))
    hw, cx = 0.42, 7.3
    sx = 1.42                                   # x stretch so ellipses print round
    plan_bead(ax, 0.3, cx, hw)
    ax.add_patch(Ellipse((cx, 0), 2 * hw * sx, 2 * hw, fc=WELD_FILL, ec="black", lw=1.1,
                         zorder=2.9))
    ax.add_patch(Rectangle((cx - 0.4, -hw + 0.01), 0.43, 2 * hw - 0.02, fc=WELD_FILL,
                           ec="none", zorder=4.5))
    if kind in ("crater", "crater_crack"):
        for r, fc in ((0.33, "#7a7a7a"), (0.23, "#5e5e5e"), (0.12, "#444444")):
            ax.add_patch(Ellipse((cx, 0), 2 * r * sx, 2 * r, fc=fc, ec="black", lw=0.7,
                                 zorder=5))
    if kind == "crater_crack":
        rng = np.random.default_rng(7)
        for a in np.linspace(0.3, 2 * np.pi + 0.3, 6, endpoint=False):
            r = np.linspace(0.0, 0.4, 7)
            jit = rng.normal(0, 0.12, 7)
            xs, ys = cx + r * np.cos(a + jit) * sx * 0.9, r * np.sin(a + jit)
            ax.plot(xs, ys, color="white", lw=2.4, zorder=6)
            ax.plot(xs, ys, color="black", lw=1.1, zorder=7)
    if kind == "long_crack":
        xs = np.linspace(1.5, 5.6, 60)
        ys = 0.06 * np.sin(xs * 9.0) * np.cos(xs * 3.1)
        ax.plot(xs, ys, color="white", lw=2.4, zorder=6)
        ax.plot(xs, ys, color="black", lw=1.1, zorder=7)
    ax.text(9.3, 1.13, "plan view, weld stop at right", ha="right", va="bottom", fontsize=FS)
    tag(ax, name[5:].upper())
    save(fig, name)


def drills_id():
    drill_id_overlap("ch06-id-01")
    record("ch06-id-01", "fillet section, weld metal extends past the lower toe onto the "
           "base surface without fusion (heavy line)", "overlap",
           "REJECT (PS-1 6.10, overlap not acceptable)", "")
    drill_id_plan("ch06-id-02", "crater")
    record("ch06-id-02", "plan view of a bead ending in an unfilled dished depression",
           "unfilled crater (no crack shown)", "REJECT (PS-1 6.3, craters filled to full "
           "cross-section)", "Distinguish from ID-03, which adds a star crack.")
    drill_id_plan("ch06-id-03", "crater_crack")
    record("ch06-id-03", "plan view of a bead stop: unfilled crater with radiating cracks",
           "crater (star) crack in an unfilled crater", "REJECT (PS-1 6.1 any crack; also 6.3)",
           "")
    drill_id_plan("ch06-id-04", "long_crack")
    record("ch06-id-04", "plan view: jagged line along the bead centerline, filled stop",
           "longitudinal (centerline) crack", "REJECT (PS-1 6.1, no crack of any size)", "")
    for k in ("ch06-id-01", "ch06-id-02", "ch06-id-03", "ch06-id-04"):
        ANSWERS[f"{k}.png"]["notes"] = (ANSWERS[f"{k}.png"]["notes"] + " Identification "
                                        "drill: no scale needed.").strip()


# ================================================================= main
EXPECTED = {
    "cx": [True, True, False, True, False, True, False, True, True, False],
    "sz": [True, False, True, None, None, True, False, False],
    "uc": [None, True, False, True, False, False, True, False],
    "us": [True, False, False, True, False, False],
}


def main():
    for f in (fig_anatomy, fig_convex_concave, fig_unequal, fig_convexity_measure,
              fig_undercut, fig_overlap, fig_undersize_length, fig_replica):
        f()
    got = {
        "cx": [drill_convexity(i + 1, w, c) for i, (w, c) in enumerate(CX)],
        "sz": [drill_size_t(i + 1, *v) for i, v in enumerate(SZ_T)]
        + [drill_size_concave(i + 1 + len(SZ_T), *v) for i, v in enumerate(SZ_CC)],
        "uc": [drill_undercut_section(i + 1, d) for i, d in enumerate(UC_SEC)]
        + [drill_undercut_strip(i + 1 + len(UC_SEC), *v) for i, v in enumerate(UC_STRIP)],
        "us": [drill_undersize_strip(i + 1, *v) for i, v in enumerate(US_STRIP)],
    }
    drills_id()
    for fam, exp in EXPECTED.items():
        assert got[fam] == exp, f"{fam}: verdicts {got[fam]} != designed {exp}"
    # the sliding-window case must pass on the first 12 in. but fail in some window
    length, segs = UC_STRIP[2]
    mid = [(s, e) for s, e, d in segs if UC_FREE < d <= UC_LIMITED]
    assert sum(max(F(0), min(e, UC_WINDOW) - s) for s, e in mid) <= UC_ACCUM_MAX
    assert max_window(mid, length) > UC_ACCUM_MAX
    out = OUT_DIR / "ch06-fillets-answers.json"
    out.write_text(json.dumps(dict(sorted(ANSWERS.items())), indent=2) + "\n")
    print(f"ok: {len(ANSWERS)} drills, answers -> {out}")


if __name__ == "__main__":
    main()
