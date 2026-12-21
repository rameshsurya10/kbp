"""Chapter 4 diagrams: welding symbols (own drawings of the standard symbol conventions).

Conventions drawn (US welding-symbol practice):
- Symbol BELOW the reference line = arrow side; ABOVE = other side.
- Fillet, bevel and J symbols: the perpendicular leg is always on the LEFT.
- Weld-all-around circle and field-weld flag sit at the arrow/reference-line junction;
  the flag points toward the tail.
- Fillet size left of the symbol; length-pitch right. Groove: depth (S) and weld size (E)
  left, root opening inside the symbol, groove angle outside it.
- Bevel / J: a break in the arrow line points to the member that gets prepared.
"""
import json
import math

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Wedge

from style import LINE, OUT_DIR, TITLE_SIZE, callout, clean, metal, save, weld

H = 0.6          # symbol height
LW = 1.6         # symbol line width
TXT = 11


def _line(ax, pts, lw=LW):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color="black", lw=lw, solid_capstyle="round")


def _arc(ax, cx, cy, r, a0, a1, n=40, lw=LW):
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
            cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    _line(ax, pts, lw)
    return pts


# ---------- basic weld symbols: drawn at centre x=c, side s=-1 (arrow) / +1 (other) ----------
def sym_fillet(ax, c, s):
    _line(ax, [(c - H / 2, 0), (c - H / 2, s * H), (c + H / 2, 0)])
    return c - H / 2, c + H / 2


def sym_square(ax, c, s):
    for x in (c - 0.12, c + 0.12):
        _line(ax, [(x, 0), (x, s * H)])
    return c - 0.12, c + 0.12


def sym_v(ax, c, s):
    _line(ax, [(c - 0.5, s * H), (c, 0), (c + 0.5, s * H)])
    return c - 0.5, c + 0.5


def sym_bevel(ax, c, s):
    _line(ax, [(c - 0.15, s * H), (c - 0.15, 0), (c + 0.3, s * H)])
    return c - 0.15, c + 0.3


def sym_u(ax, c, s, r=0.26):
    stem = 0.12
    _line(ax, [(c, 0), (c, s * stem)])
    cy = s * (stem + r)
    if s < 0:
        _arc(ax, c, cy, r, 0, 180)
    else:
        _arc(ax, c, cy, r, 180, 360)
    for x in (c - r, c + r):
        _line(ax, [(x, cy), (x, s * (H + 0.05))])
    return c - r, c + r


def sym_j(ax, c, s, r=0.3):
    stem = 0.12
    left = c - 0.15
    _line(ax, [(left, 0), (left, s * (H + 0.05))])
    cy = s * (stem + r)
    if s < 0:
        _arc(ax, left, cy, r, 0, 90)
    else:
        _arc(ax, left, cy, r, 270, 360)
    _line(ax, [(left + r, cy), (left + r, s * (H + 0.05))])
    return left, left + r


def _flare(ax, x_end, bulge_right, s):
    """Arc from the reference line to height H, bulging left or right."""
    dx, half = 0.32, H / 2
    cx = x_end - dx if bulge_right else x_end + dx
    r = math.hypot(dx, half)
    a = math.degrees(math.atan2(half, dx))
    cy = s * half
    if bulge_right:
        _arc(ax, cx, cy, r, -a, a)
    else:
        _arc(ax, cx, cy, r, 180 - a, 180 + a)


def sym_flare_v(ax, c, s):
    _flare(ax, c - 0.22, True, s)
    _flare(ax, c + 0.22, False, s)
    return c - 0.3, c + 0.3


def sym_flare_bevel(ax, c, s):
    _line(ax, [(c - 0.2, 0), (c - 0.2, s * H)])
    _flare(ax, c + 0.2, False, s)
    return c - 0.2, c + 0.2


def sym_plug(ax, c, s):
    w, h = 0.55, 0.38
    _line(ax, [(c - w / 2, 0), (c - w / 2, s * h), (c + w / 2, s * h), (c + w / 2, 0)])
    return c - w / 2, c + w / 2


def sym_spot(ax, c, s):
    ax.add_patch(Circle((c, s * 0.27), 0.25, fill=False, lw=LW))
    return c - 0.25, c + 0.25


def sym_seam(ax, c, s):
    y = s * 0.27
    ax.add_patch(Circle((c, y), 0.25, fill=False, lw=LW))
    for dy in (-0.07, 0.07):
        _line(ax, [(c - 0.42, y + dy), (c + 0.42, y + dy)])
    return c - 0.42, c + 0.42


def sym_back(ax, c, s, filled=False):
    """Back/backing weld (open) or melt-through (filled) half-circle."""
    r = 0.22
    t0, t1 = (180, 360) if s < 0 else (0, 180)
    ax.add_patch(Wedge((c, 0), r, t0, t1, facecolor="black" if filled else "none",
                       edgecolor="black", lw=LW))
    return c - r, c + r


def sym_surfacing(ax, c, s=-1):
    r = 0.2
    for cx in (c - r, c + r):
        _arc(ax, cx, 0, r, 180, 360) if s < 0 else _arc(ax, cx, 0, r, 0, 180)
    return c - 2 * r, c + 2 * r


SYMBOLS = {
    "fillet": sym_fillet, "square": sym_square, "v": sym_v, "bevel": sym_bevel,
    "u": sym_u, "j": sym_j, "flare_v": sym_flare_v, "flare_bevel": sym_flare_bevel,
    "plug": sym_plug, "spot": sym_spot, "seam": sym_seam,
}


# ---------- reference line, arrow, tail, supplementary marks ----------
def ref_line(ax, x0=0.0, x1=4.0, arrow_end="left", tip=(-1.3, -1.3), tail=None,
             all_around=False, field=False, arrow_break=False):
    """Draw reference line with arrow at one end and tail at the other. Returns junction x."""
    _line(ax, [(x0, 0), (x1, 0)], lw=LINE)
    jx, tx = (x0, x1) if arrow_end == "left" else (x1, x0)
    if arrow_break:
        bend = (jx + (tip[0] - jx) * 0.15, tip[1] * 0.6)
        _line(ax, [(jx, 0), bend], lw=LINE)
        start = bend
    else:
        start = (jx, 0)
    ax.annotate("", xy=tip, xytext=start,
                arrowprops={"arrowstyle": "-|>,head_length=0.8,head_width=0.35",
                            "lw": LINE, "color": "black", "fc": "black",
                            "shrinkA": 0, "shrinkB": 0})
    if tail is not None:
        d = 1 if tx > jx else -1
        _line(ax, [(tx + d * 0.45, 0.35), (tx, 0), (tx + d * 0.45, -0.35)], lw=LINE)
        if tail:
            ax.text(tx + d * 0.6, 0, tail, ha="left" if d > 0 else "right", va="center",
                    fontsize=TXT)
    if all_around:
        ax.add_patch(Circle((jx, 0), 0.2, fill=False, lw=LINE))
    if field:
        _line(ax, [(jx, 0), (jx, 0.85)], lw=LINE)
        d = 1 if tx > jx else -1
        ax.add_patch(Polygon([(jx, 0.85), (jx + d * 0.5, 0.71), (jx, 0.57)],
                             closed=True, facecolor="black", edgecolor="black"))
    return jx


def contour(ax, left, right, s, kind):
    y = s * (H + 0.18)
    if kind == "flat":
        _line(ax, [(left, y), (right, y)])
    else:
        c, w = (left + right) / 2, (right - left) / 2
        r = (w ** 2 + 0.12 ** 2) / (2 * 0.12)
        bulge_away = kind == "convex"
        up = (s > 0) == bulge_away
        cy = y - (r - 0.12) if up else y + (r - 0.12)
        a = math.degrees(math.asin(w / r))
        if up:
            _arc(ax, c, cy, r, 90 - a, 90 + a)
        else:
            _arc(ax, c, cy, r, 270 - a, 270 + a)


def label(ax, x, y, text, ha="center", size=TXT, weight="normal"):
    ax.text(x, y, text, ha=ha, va="center", fontsize=size, fontweight=weight)


# ---------- figures ----------
def fig_anatomy():
    fig, ax = plt.subplots(figsize=(10, 5.2))
    jx = ref_line(ax, 0, 5, "left", tip=(-1.6, -1.8), tail="Process / spec", all_around=True,
                  field=True)
    lo, hi = sym_fillet(ax, 2.0, -1)
    label(ax, lo - 0.15, -H / 2, "1/4", ha="right")
    label(ax, hi + 0.2, -H / 2, "2-6", ha="left")
    lo2, hi2 = sym_fillet(ax, 2.0, 1)
    label(ax, lo2 - 0.15, H / 2, "1/4", ha="right")
    label(ax, hi2 + 0.2, H / 2, "2-6", ha="left")
    callout(ax, "Reference line", (3.8, 0.02), (4.4, 1.8))
    callout(ax, "Arrow", (-0.9, -1.03), (-2.6, -0.3))
    callout(ax, "Tail", (5.25, 0.2), (6.6, 1.3))
    callout(ax, "Field-weld flag", (0.15, 0.75), (-1.6, 2.0))
    callout(ax, "Weld-all-around circle", (-0.2, 0.05), (-2.9, 0.9))
    callout(ax, "Weld symbol\n(other side)", (1.8, 0.35), (1.0, 2.2))
    callout(ax, "Weld symbol\n(arrow side)", (1.8, -0.35), (2.2, -2.2))
    callout(ax, "Size", (1.25, -0.3), (0.3, -1.9))
    callout(ax, "Length-pitch", (2.85, -0.3), (4.4, -1.6))
    ax.text(0.3, -0.22, "", fontsize=8)
    ax.set_xlim(-4.2, 8.4)
    ax.set_ylim(-2.7, 2.7)
    clean(ax)
    return save(fig, "ch04-symbol-anatomy")


def _tee(ax, ox, oy, welds):
    """Small T-joint cross-section; welds: set of 'left'/'right' fillet corners."""
    metal(ax, [(ox - 1.6, oy), (ox + 1.6, oy), (ox + 1.6, oy + 0.45), (ox - 1.6, oy + 0.45)])
    metal(ax, [(ox - 0.22, oy + 0.45), (ox + 0.22, oy + 0.45), (ox + 0.22, oy + 2.4),
               (ox - 0.22, oy + 2.4)])
    leg = 0.45
    if "left" in welds:
        weld(ax, [(ox - 0.22, oy + 0.45), (ox - 0.22 - leg, oy + 0.45), (ox - 0.22, oy + 0.45 + leg)])
    if "right" in welds:
        weld(ax, [(ox + 0.22, oy + 0.45), (ox + 0.22 + leg, oy + 0.45), (ox + 0.22, oy + 0.45 + leg)])
    return (ox - 0.24, oy + 0.6)


def fig_arrow_other():
    cases = [("Arrow side", {"left"}, [-1]), ("Other side", {"right"}, [1]),
             ("Both sides", {"left", "right"}, [-1, 1])]
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.2))
    for ax, (title, welds, sides) in zip(axes, cases):
        corner = _tee(ax, 2.2, -2.2, welds)
        ax.add_patch(Polygon([(0, 0)], closed=True))  # keep limits sane
        ref_line(ax, -3.6, -0.6, "right", tip=(corner[0] - 0.05, corner[1] + 0.05), tail="")
        for s in sides:
            lo, _ = sym_fillet(ax, -2.1, s)
            label(ax, lo - 0.12, s * H / 2, "1/4", ha="right")
        ax.set_title(title, fontsize=TITLE_SIZE + 1, fontweight="bold", y=-0.16)
        ax.set_xlim(-4.6, 4.0)
        ax.set_ylim(-2.4, 1.0)
        clean(ax)
    fig.text(0.5, 0.06, "The arrow points to the LEFT corner of the stem. "
             "Below the line = arrow side; above = other side.", ha="center", fontsize=10)
    return save(fig, "ch04-arrow-vs-other-side")


def fig_basic_chart():
    items = [("Fillet", "fillet"), ("Square groove", "square"), ("V-groove", "v"),
             ("Bevel groove", "bevel"), ("U-groove", "u"), ("J-groove", "j"),
             ("Flare-V groove", "flare_v"), ("Flare-bevel groove", "flare_bevel"),
             ("Plug or slot", "plug"), ("Spot", "spot"), ("Seam", "seam"),
             ("Surfacing", "surfacing")]
    fig, axes = plt.subplots(3, 4, figsize=(12, 6.6))
    for ax, (name, key) in zip(axes.flat, items):
        _line(ax, [(-1, 0), (1, 0)], lw=LINE)
        if key == "surfacing":
            sym_surfacing(ax, 0, -1)
        else:
            SYMBOLS[key](ax, 0, -1)
        ax.set_title(name, fontsize=TITLE_SIZE, fontweight="bold", y=-0.05)
        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-1.0, 0.4)
        clean(ax)
    fig.suptitle("Basic weld symbols (shown on the arrow side, below the line)",
                 fontsize=TITLE_SIZE + 1)
    return save(fig, "ch04-basic-symbols-chart")


def fig_supplementary_chart():
    fig, axes = plt.subplots(2, 3, figsize=(12, 5.4))
    a = axes.flat

    def base(ax):
        _line(ax, [(-1.4, 0), (1.4, 0)], lw=LINE)

    ax = next(a)
    ref_line(ax, -0.2, 2.2, "left", tip=(-1.0, -0.9), all_around=True)
    sym_fillet(ax, 1.0, -1)
    ax.set_title("Weld all around", fontsize=TITLE_SIZE, fontweight="bold", y=-0.05)
    ax.set_xlim(-1.4, 2.6), ax.set_ylim(-1.2, 1.2)
    clean(ax)

    ax = next(a)
    ref_line(ax, -0.2, 2.2, "left", tip=(-1.0, -0.9), field=True)
    sym_fillet(ax, 1.0, -1)
    ax.set_title("Field weld", fontsize=TITLE_SIZE, fontweight="bold", y=-0.05)
    ax.set_xlim(-1.4, 2.6), ax.set_ylim(-1.2, 1.2)
    clean(ax)

    ax = next(a)
    base(ax)
    sym_v(ax, 0, -1)
    sym_back(ax, 0, 1, filled=True)
    ax.set_title("Melt-through (filled)", fontsize=TITLE_SIZE, fontweight="bold", y=-0.05)
    ax.set_xlim(-1.6, 1.6), ax.set_ylim(-1.2, 1.2)
    clean(ax)

    for kind in ("flat", "convex", "concave"):
        ax = next(a)
        base(ax)
        lo, hi = sym_fillet(ax, 0, -1)
        contour(ax, lo, hi, -1, kind)
        ax.set_title(f"{kind.capitalize()} contour", fontsize=TITLE_SIZE, fontweight="bold",
                     y=-0.05)
        ax.set_xlim(-1.6, 1.6), ax.set_ylim(-1.4, 1.0)
        clean(ax)
    fig.suptitle("Supplementary symbols", fontsize=TITLE_SIZE + 1)
    return save(fig, "ch04-supplementary-symbols")


def fig_intermittent():
    fig, axes = plt.subplots(1, 2, figsize=(12, 3.4))
    for ax, (title, offset) in zip(axes, [("Chain intermittent (symbols aligned)", 0.0),
                                         ("Staggered intermittent (symbols offset)", 0.7)]):
        ref_line(ax, 0, 5, "left", tip=(-1.2, -1.2), tail="")
        lo, hi = sym_fillet(ax, 1.8, -1)
        label(ax, lo - 0.12, -H / 2, "1/4", ha="right")
        label(ax, hi + 0.15, -H / 2, "2-6", ha="left")
        lo, hi = sym_fillet(ax, 1.8 + offset, 1)
        label(ax, lo - 0.12, H / 2, "1/4", ha="right")
        label(ax, hi + 0.15, H / 2, "2-6", ha="left")
        ax.set_title(title, fontsize=TITLE_SIZE, fontweight="bold", y=-0.15)
        ax.set_xlim(-1.6, 6.0), ax.set_ylim(-1.5, 1.2)
        clean(ax)
    return save(fig, "ch04-intermittent-fillets")


def fig_groove_dims():
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ref_line(ax, 0, 5, "left", tip=(-1.4, -1.5), tail="")
    lo, hi = sym_v(ax, 2.4, -1)
    label(ax, lo - 0.15, -H / 2, "1/2 (5/8)", ha="right")
    label(ax, 2.4, -0.43, "1/8", size=9)
    label(ax, 2.4, -H - 0.3, "60°")
    callout(ax, "Depth of groove (S)\nand weld size (E)", (1.25, -0.3), (0.0, -2.0))
    callout(ax, "Root opening\n(inside the symbol)", (2.55, -0.43), (4.6, 1.0))
    callout(ax, "Groove angle\n(outside the symbol)", (2.7, -H - 0.3), (4.8, -1.9))
    ax.set_xlim(-2.0, 6.6), ax.set_ylim(-2.6, 1.6)
    clean(ax)
    return save(fig, "ch04-groove-dimensions")


def fig_arrow_break():
    fig, ax = plt.subplots(figsize=(10, 4.8))
    ox, oy = 2.6, -2.6
    metal(ax, [(ox - 3, oy), (ox - 0.1, oy), (ox - 0.1, oy + 0.5),
               (ox - 0.1 - 0.9, oy + 1.4), (ox - 3, oy + 1.4)])  # bevelled member (left)
    metal(ax, [(ox + 0.1, oy), (ox + 3, oy), (ox + 3, oy + 1.4), (ox + 0.1, oy + 1.4)])
    ref_line(ax, -3.5, -0.5, "right", tip=(ox - 0.55, oy + 0.95), tail="", arrow_break=True)
    sym_bevel(ax, -2.0, -1)
    callout(ax, "Break (bend) in the arrow line points\nto the member that gets beveled",
            (-0.12, -0.99), (-4.4, -2.4))
    ax.set_xlim(-5.5, 6.0), ax.set_ylim(-3.0, 1.0)
    clean(ax)
    return save(fig, "ch04-arrow-break")


# ---------- picture-question drills (symbol only, numbered; answers saved to JSON) ----------
DRILLS = [
    {"sym": [("fillet", -1)], "dims": {-1: ("1/4", "")},
     "answer": "1/4-in fillet weld, arrow side, continuous"},
    {"sym": [("fillet", 1)], "dims": {1: ("5/16", "")},
     "answer": "5/16-in fillet weld, other side, continuous"},
    {"sym": [("fillet", -1), ("fillet", 1)], "dims": {-1: ("3/8", ""), 1: ("3/8", "")},
     "answer": "3/8-in fillet welds on both sides"},
    {"sym": [("fillet", -1)], "dims": {-1: ("1/4", "")}, "all_around": True,
     "answer": "1/4-in fillet weld, arrow side, all around the joint"},
    {"sym": [("fillet", -1)], "dims": {-1: ("1/4", "")}, "field": True,
     "answer": "1/4-in fillet weld, arrow side, made in the field"},
    {"sym": [("fillet", -1), ("fillet", 1)], "dims": {-1: ("1/4", "2-6"), 1: ("1/4", "2-6")},
     "answer": "1/4-in chain-intermittent fillets both sides, 2-in long segments on 6-in pitch"},
    {"sym": [("fillet", -1), ("fillet", 1)], "dims": {-1: ("5/16", "3-8"), 1: ("5/16", "3-8")},
     "stagger": True,
     "answer": "5/16-in staggered-intermittent fillets both sides, 3-in segments on 8-in pitch"},
    {"sym": [("v", -1)], "groove": {-1: ("", "1/8", "60°")},
     "answer": "V-groove weld, arrow side, 60° groove angle, 1/8-in root opening"},
    {"sym": [("v", -1), ("v", 1)], "groove": {-1: ("", "", "60°"), 1: ("", "", "60°")},
     "answer": "Double-V groove weld (V-groove both sides), 60° groove angles"},
    {"sym": [("bevel", 1)], "groove": {1: ("3/8", "", "45°")}, "arrow_break": True,
     "answer": "Bevel-groove weld, other side, 3/8-in groove depth, 45° bevel; "
               "the arrow-line break marks the member to bevel"},
    {"sym": [("v", -1), ("back", 1)], "groove": {-1: ("", "", "60°")},
     "answer": "V-groove weld on the arrow side with a back weld on the other side"},
    {"sym": [("v", -1), ("melt", 1)],
     "answer": "V-groove weld, arrow side, with complete melt-through visible on the other side"},
    {"sym": [("square", -1), ("square", 1)],
     "answer": "Square-groove weld, both sides"},
    {"sym": [("u", -1)], "answer": "U-groove weld, arrow side"},
    {"sym": [("j", 1)], "arrow_break": True,
     "answer": "J-groove weld, other side; the arrow-line break marks the member to prepare"},
    {"sym": [("flare_bevel", -1)], "answer": "Flare-bevel groove weld, arrow side"},
    {"sym": [("plug", -1)], "dims": {-1: ("1", "")}, "answer": "Plug weld, 1-in diameter, arrow side"},
    {"sym": [("spot", -1)], "count": "(5)",
     "answer": "Five spot welds, arrow side [VERIFY: placement of the (N) weld count]"},
    {"sym": [("fillet", -1)], "dims": {-1: ("1/4", "")}, "contour": (-1, "convex"),
     "answer": "1/4-in fillet weld, arrow side, with a convex finished contour"},
    {"sym": [("fillet", -1)], "dims": {-1: ("1/4", "")}, "tail": "GMAW",
     "answer": "1/4-in fillet weld, arrow side, made with gas metal arc welding (GMAW)"},
]


def drill(i, d):
    fig, ax = plt.subplots(figsize=(5.4, 2.8))
    tail = d.get("tail", "")
    ref_line(ax, 0, 4, "left", tip=(-1.2, -1.2), tail=tail, all_around=d.get("all_around"),
             field=d.get("field"), arrow_break=d.get("arrow_break"))
    c0 = 2.0
    for key, s in d["sym"]:
        c = c0 + (0.6 if d.get("stagger") and s > 0 else 0)
        if key == "back":
            lo, hi = sym_back(ax, c, s)
        elif key == "melt":
            lo, hi = sym_back(ax, c, s, filled=True)
        else:
            lo, hi = SYMBOLS[key](ax, c, s)
        left, right = d.get("dims", {}).get(s, ("", ""))
        if left:
            label(ax, lo - 0.12, s * H / 2, left, ha="right")
        if right:
            label(ax, hi + 0.15, s * H / 2, right, ha="left")
        g = d.get("groove", {}).get(s)
        if g:
            depth, root, angle = g
            if depth:
                label(ax, lo - 0.12, s * H / 2, depth, ha="right")
            if root:
                label(ax, c, s * 0.43, root, size=9)
            if angle:
                label(ax, c, s * (H + 0.3), angle)
        if d.get("count"):
            label(ax, c, s * (H + 0.25), d["count"])
        if d.get("contour") and d["contour"][0] == s:
            contour(ax, lo, hi, s, d["contour"][1])
    ax.text(-1.5, 1.25, f"Symbol {i}", fontsize=TXT, fontweight="bold")
    ax.set_xlim(-1.6, 5.8), ax.set_ylim(-1.5, 1.5)
    clean(ax)
    return save(fig, f"ch04-drill-{i:02d}")


def run_drills():
    key = []
    for i, d in enumerate(DRILLS, 1):
        drill(i, d)
        key.append({"symbol": i, "image": f"ch04-drill-{i:02d}.png", "answer": d["answer"]})
    (OUT_DIR / "ch04-drills-answers.json").write_text(json.dumps(key, indent=2))
    return len(key)


if __name__ == "__main__":
    for fn in (fig_anatomy, fig_arrow_other, fig_basic_chart, fig_supplementary_chart,
               fig_intermittent, fig_groove_dims, fig_arrow_break):
        print(fn())
    print("drills:", run_drills())
