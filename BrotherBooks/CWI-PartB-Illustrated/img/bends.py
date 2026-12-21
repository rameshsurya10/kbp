"""Chapter 9 — bend specimens and mechanical tests (PS-1 Sections 7 and 8).

Run:  python3 img/bends.py   ->  images/diagrams/ch09-*.png + ch09-bends-answers.json

Drills show the convex surface of a bent specimen, to scale, with a 1/16 in. rule below it.
Opening lengths come from DRILLS; the PS-1 7.2 verdict is computed from the same data.
"""
from fractions import Fraction as F

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Polygon, Rectangle, Wedge

from drill_kit import LABEL_SIZE, draw_rule, frac, tag, write_answers
from style import LINE, METAL_HATCH, WELD_FILL, callout, clean, dim, metal, save, weld

# ---------------------------------------------------------------- PS-1 Section 7 limits
MIN_COUNT = F(1, 32)      # 7.3
SINGLE_MAX = F(1, 8)      # 7.2(a)
TOTAL_MAX = F(3, 8)       # 7.2(b)
CORNER_MAX = F(1, 4)      # 7.2(c)

DRILL_SIZE = (6.5, 2.6)
TEACH_W = 6.8
SPEC_LEN = 5.5            # in. of specimen shown
SPEC_W = 1.5              # in. specimen width
WELD_X0, WELD_X1 = 2.35, 3.15   # weld face band on the convex surface
HAZ = 0.18
TINY = F(1, 64)


def Op(x, y, ln, orient="h", kind="open"):
    """Opening: centre (x, y) in in., length ln, 'h' along / 'v' across, kind open|corner|slag."""
    return {"x": x, "y": y, "len": F(ln), "o": orient, "kind": kind}


DRILLS = [
    {"id": "01", "open": [Op(2.5, 0.9, TINY), Op(3, 0.4, TINY)],
     "note": "Only two 1/64 in. pinpoints: below 1/32 in., not counted (7.3)."},
    {"id": "02", "open": [Op(2.7, 0.8, "1/16")], "note": "Same as Exhibit B-2 specimen B-1."},
    {"id": "03", "open": [Op(2.8, 1.0, "1/8", "v")],
     "note": "Exactly 1/8 in.: 'longer than 1/8 in.' is needed to reject under 7.2(a)."},
    {"id": "04", "open": [Op(2.6, 0.7, "5/32")]},
    {"id": "05", "open": [Op(2.5, 1.1, "1/16"), Op(2.95, 0.45, "3/32")],
     "note": "Same pattern as Exhibit B-2 specimen B-4."},
    {"id": "06", "open": [Op(2.45, 1.15, "1/8"), Op(2.8, 0.7, "1/8", "v"), Op(3.05, 0.3, "1/8")],
     "note": "Total exactly 3/8 in.: 7.2(b) rejects only MORE than 3/8 in."},
    {"id": "07", "open": [Op(2.45, 1.2, "1/8"), Op(2.85, 0.95, "1/8"), Op(2.7, 0.45, "3/32", "v"),
                          Op(3.05, 0.25, "1/16")]},
    {"id": "08", "open": [Op(2.45, 1.0, "3/32"), Op(3, 0.5, "3/32", "v"), Op(2.6, 0.3, TINY),
                          Op(2.75, 1.25, TINY), Op(2.9, 0.85, TINY), Op(3.1, 1.1, TINY),
                          Op(2.25, 0.6, TINY)],
     "note": "Trap: five 1/64 in. pinpoints are not counted (7.3)."},
    {"id": "09", "open": [Op(2.45, 1.2, "1/8"), Op(2.95, 1.0, "1/8"), Op(2.65, 0.6, "3/32"),
                          Op(3, 0.35, "1/32"), Op(2.4, 0.3, "1/32")],
     "note": "Tests that 1/32 in. openings DO count toward the 3/8 in. total."},
    {"id": "10", "open": [Op(2.8, SPEC_W, "3/16", "v", "corner")],
     "note": "Corner crack judged by 7.2(c) only (no slag at its origin)."},
    {"id": "11", "open": [Op(2.6, 0, "5/16", "v", "corner")]},
    {"id": "12", "open": [Op(2.9, SPEC_W, "1/4", "v", "corner")],
     "note": "Exactly 1/4 in.: 7.2(c) rejects only a corner crack LONGER than 1/4 in."},
    {"id": "13", "open": [Op(2.7, SPEC_W, "3/16", "v", "slag")],
     "note": "Trap: the corner crack starts at a slag inclusion, so 7.2(c) sends it to "
             "7.2(a); 3/16 in. is over 1/8 in. Without the slag it would pass."},
    {"id": "14", "open": [Op(2.5, 0, "3/16", "v", "corner"), Op(2.8, 1.05, "3/32"),
                          Op(3.05, 0.65, "1/16", "v")],
     "note": "The plain corner crack is judged by 7.2(c) and is not added to the 7.2(b) total."},
]


# ---------------------------------------------------------------- evaluation
def evaluate(openings):
    counted, corners, ignored = [], [], 0
    for o in openings:
        if o["len"] < MIN_COUNT:
            ignored += 1
        elif o["kind"] == "corner":
            corners.append(o["len"])
        else:
            counted.append(o["len"])
    reasons = []
    big = [x for x in counted if x > SINGLE_MAX]
    if big:
        reasons.append(f"7.2(a): {frac(big[0])} in. single opening is longer than 1/8 in.")
    small_total = sum((x for x in counted if x <= SINGLE_MAX), F(0))
    if small_total > TOTAL_MAX:
        reasons.append(f"7.2(b): 1/32-1/8 in. openings total {frac(small_total)} in., "
                       "over 3/8 in.")
    long_corner = [c for c in corners if c > CORNER_MAX]
    if long_corner:
        reasons.append(f"7.2(c): corner crack {frac(long_corner[0])} in. is longer than 1/4 in.")
    return counted, corners, ignored, small_total, reasons


# ---------------------------------------------------------------- drawing
def _specimen(ax):
    ax.add_patch(Rectangle((0, 0), SPEC_LEN, SPEC_W, fc="white", ec="black", lw=LINE))
    ax.add_patch(Rectangle((WELD_X0 - HAZ, 0), WELD_X1 - WELD_X0 + 2 * HAZ, SPEC_W,
                           fc="#e4e4e4", ec="none"))
    ax.add_patch(Rectangle((WELD_X0, 0), WELD_X1 - WELD_X0, SPEC_W, fc=WELD_FILL,
                           ec="black", lw=0.8))
    ax.add_patch(Rectangle((0, 0), SPEC_LEN, SPEC_W, fc="none", ec="black", lw=LINE))
    # stretch marks hint the surface is the outside of the bend
    for x in np.arange(0.25, SPEC_LEN, 0.25):
        if not WELD_X0 - HAZ <= x <= WELD_X1 + HAZ:
            ax.plot([x, x], [0.04, SPEC_W - 0.04], color="#dddddd", lw=0.5, zorder=0.5)


def _opening(ax, o):
    x, y, ln = o["x"], o["y"], float(o["len"])
    if o["kind"] in ("corner", "slag"):
        top = y >= SPEC_W / 2
        y0, y1 = (SPEC_W, SPEC_W - ln) if top else (0, ln)
        xs = x + np.array([0, 0.012, -0.012, 0.01, 0])
        ax.plot(xs, np.linspace(y0, y1, 5), color="black", lw=2.2, zorder=5)
        if o["kind"] == "slag":
            ax.add_patch(Polygon([(x - 0.05, y1), (x + 0.04, y1 - 0.03), (x + 0.06, y1 + 0.03),
                                  (x - 0.02, y1 + 0.05)], closed=True, fc="black",
                                 ec="black", zorder=6))
        return x, y1
    if o["len"] < MIN_COUNT:
        ax.add_patch(Circle((x, y), 0.016, fc="black", ec="black", zorder=5))
        return x, y
    w = 0.04
    if o["o"] == "h":
        ax.add_patch(Rectangle((x - ln / 2, y - w / 2), ln, w, fc="black", ec="black", lw=0.3,
                               zorder=5))
    else:
        ax.add_patch(Rectangle((x - w / 2, y - ln / 2), w, ln, fc="black", ec="black", lw=0.3,
                               zorder=5))
    return x, y


def _label_text(o):
    base = frac(o["len"])
    if o["kind"] == "corner":
        return f"corner crack\n{base}"
    if o["kind"] == "slag":
        return f"corner crack {base}\n(slag at its end)"
    return base


def drill(dr):
    fig, ax = plt.subplots(figsize=DRILL_SIZE)
    _specimen(ax)
    draw_rule(ax, 0, SPEC_LEN, -0.06, 0.42, F(1, 16))
    labeled = [o for o in dr["open"] if o["len"] >= MIN_COUNT]
    labeled.sort(key=lambda o: o["x"])
    if len(labeled) > 1:
        slots = np.linspace(0.6, SPEC_LEN - 0.6, len(labeled))
    else:
        slots = [o["x"] + 0.9 for o in labeled]
    for o in dr["open"]:
        _opening(ax, o)
    for o, lx in zip(labeled, slots):
        ex, ey = o["x"], o["y"]
        if o["kind"] in ("corner", "slag"):
            ey = SPEC_W if o["y"] >= SPEC_W / 2 else 0
        ly = 1.66
        ax.plot([ex, lx], [ey + (0.02 if ey >= SPEC_W else 0.03), ly - 0.05], color="black",
                lw=0.6, zorder=4)
        ax.text(lx, ly, _label_text(o), ha="center", va="bottom", fontsize=LABEL_SIZE,
                linespacing=1.0)
    note = "Convex surface\nafter bending\n(top view)\n\nspecimen\n1-1/2 in. wide\n\nlengths in in."
    if any(o["len"] < MIN_COUNT for o in dr["open"]):
        note += "\npinpoint = 1/64"
    ax.text(SPEC_LEN + 0.12, SPEC_W / 2 + 0.25, note, ha="left", va="center",
            fontsize=LABEL_SIZE - 0.5, linespacing=1.0)
    ax.set_xlim(-0.1, SPEC_LEN + 1.35)
    ax.set_ylim(-0.55, 2.1)
    ax.set_aspect("equal")
    ax.axis("off")
    tag(ax, f"D9-{dr['id']}")
    name = f"ch09-bd-{dr['id']}"
    save(fig, name)

    counted, corners, ignored, small_total, reasons = evaluate(dr["open"])
    parts = []
    slag = [o["len"] for o in dr["open"] if o["kind"] == "slag"]
    if slag:
        parts.append(f"corner crack {frac(slag[0])} in. starting at slag (judged as an open "
                     "discontinuity under 7.2(a)/(b))")
    plain = [o["len"] for o in dr["open"] if o["kind"] == "open" and o["len"] >= MIN_COUNT]
    if plain:
        parts.append("open discontinuities " + ", ".join(f"{frac(c)} in." for c in plain))
    if corners:
        parts.append("corner crack(s) " + ", ".join(f"{frac(c)} in." for c in corners))
    if ignored:
        parts.append(f"{ignored} pinpoint(s) under 1/32 in. ignored")
    reading = "; ".join(parts) if parts else "no openings"
    reading += f"; 7.2(b) total of 1/32-1/8 in. openings = {frac(small_total)} in."
    if reasons:
        ps1 = "REJECT - PS-1 " + "; ".join(reasons)
    else:
        ps1 = ("ACCEPT - PS-1 7.2: no single opening over 1/8 in., 1/32-1/8 in. total "
               f"{frac(small_total)} in. <= 3/8 in.")
        if corners:
            ps1 += f", corner crack {frac(max(corners))} in. <= 1/4 in."
    return f"{name}.png", {"shows": "top view of the convex surface of a bent specimen with "
                                    "a 1/16 in. rule (lengths labeled)", "reading": reading, "ps1": ps1,
                           "notes": dr.get("note", "")}


# ---------------------------------------------------------------- teaching figures
def _u_specimen(ax, cx, cy, r_in, t, weld_side):
    """U-bent specimen around centre (cx, cy); weld_side 'out' or 'in' marks the V face."""
    r_out = r_in + t
    ax.add_patch(Wedge((cx, cy), r_out, 180, 360, width=t, fc="white", ec="black", lw=LINE,
                       hatch=METAL_HATCH))
    for sx in (-1, 1):
        x0 = cx + sx * r_in if sx > 0 else cx - r_out
        ax.add_patch(Rectangle((x0, cy), t, 1.1, fc="white", ec="black", lw=LINE,
                               hatch=METAL_HATCH))
    # weld zone at the bottom of the U (a wedge segment, V opening toward weld_side)
    ang = 14
    ax.add_patch(Wedge((cx, cy), r_out, 270 - ang, 270 + ang, width=t, fc=WELD_FILL,
                       ec="black", lw=0.9))
    ax.add_patch(Arc((cx, cy), 2 * r_out, 2 * r_out, theta1=200, theta2=340, lw=3.2,
                     color="black"))
    return r_out


def bend_types():
    fig, axs = plt.subplots(1, 3, figsize=(TEACH_W, 3.9))
    cases = [("FACE BEND", "weld FACE is on the\nconvex (stretched) side"),
             ("ROOT BEND", "weld ROOT is on the\nconvex (stretched) side"),
             ("SIDE BEND", "a cut SIDE (full\nthickness) is stretched")]
    for i, (ax, (title, txt)) in enumerate(zip(axs, cases)):
        r_out = _u_specimen(ax, 0, 0, 0.55, 0.3, "out")
        ax.text(0, 1.55, title, ha="center", va="bottom", fontsize=LABEL_SIZE + 1,
                fontweight="bold")
        ax.text(0, -r_out - 0.25, "thick line = tension surface", ha="center", va="top",
                fontsize=LABEL_SIZE - 0.5)
        ax.text(0, -r_out - 0.62, txt, ha="center", va="top", fontsize=LABEL_SIZE)
        # inset: specimen cross-section before bending, tension surface bold
        y0 = -2.65
        if i < 2:
            metal(ax, [(-0.9, y0), (0.9, y0), (0.9, y0 + 0.45), (-0.9, y0 + 0.45)])
            weld(ax, [(-0.28, y0 + 0.45), (0.28, y0 + 0.45), (0.04, y0), (-0.04, y0)])
            yb = y0 + 0.45 if i == 0 else y0
            ax.plot([-0.9, 0.9], [yb, yb], color="black", lw=3.2)
            ax.text(0, y0 - 0.12, "section before bending\n(face up, root down)", ha="center",
                    va="top", fontsize=LABEL_SIZE - 1)
        else:
            metal(ax, [(-0.9, y0 - 0.2), (0.9, y0 - 0.2), (0.9, y0 + 0.65), (-0.9, y0 + 0.65)])
            weld(ax, [(-0.32, y0 + 0.65), (0.32, y0 + 0.65), (0.05, y0 - 0.2), (-0.05, y0 - 0.2)])
            ax.add_patch(Rectangle((-0.9, y0 - 0.2), 1.8, 0.85, fc="none", ec="black", lw=3.2))
            ax.text(0, y0 - 0.32, "this whole cut face\nbecomes the convex surface",
                    ha="center", va="top", fontsize=LABEL_SIZE - 1)
        ax.set_xlim(-1.25, 1.25)
        ax.set_ylim(-3.6, 1.9)
        clean(ax)
    fig.tight_layout()
    save(fig, "ch09-bend-types")


def guided_bend_jig():
    fig, ax = plt.subplots(figsize=(TEACH_W, 4.4))
    r_in, t = 0.75, 0.375
    r_out = r_in + t
    gap = 0.03
    # die: block with a U cavity
    die_r = r_out + gap
    die = [(-2.6, -2.4), (2.6, -2.4), (2.6, 0.4), (die_r, 0.4)]
    th = np.linspace(0, -np.pi, 40)
    die += [(die_r * np.cos(a), die_r * np.sin(a)) for a in th]
    die += [(-die_r, 0.4), (-2.6, 0.4)]
    ax.add_patch(Polygon(die, closed=True, fc="#d9d9d9", ec="black", lw=LINE))
    # specimen wrapped round the plunger
    _u_specimen(ax, 0, 0, r_in, t, "out")
    # plunger
    pl = [(-r_in + 0.02, 2.4), (r_in - 0.02, 2.4), (r_in - 0.02, 0)]
    pl += [((r_in - 0.02) * np.cos(a), (r_in - 0.02) * np.sin(a)) for a in th]
    pl += [(-r_in + 0.02, 0)]
    ax.add_patch(Polygon(pl, closed=True, fc="white", ec="black", lw=LINE))
    ax.annotate("", xy=(0, 1.3), xytext=(0, 2.25),
                arrowprops={"arrowstyle": "-|>", "lw": 2, "color": "black"})
    ax.text(0.12, 1.85, "load", ha="left", va="center", fontsize=LABEL_SIZE)
    callout(ax, "plunger (radius\nset by the spec)", (-0.5, 0.6), (-2.1, 1.75))
    callout(ax, "die", (1.8, -1.4), (3.4, -1.4))
    callout(ax, "specimen", (r_in + t / 2, 0.9), (2.4, 1.6))
    callout(ax, "weld centered on\nthe plunger", (0, -r_out + 0.15), (-2.9, -1.0))
    callout(ax, "convex surface:\nexamine this side", (0.6, -r_out + 0.12), (3.9, 0.9))
    ax.text(0, -2.75, "Schematic only: plunger radius, die opening and specimen size come "
            "from the governing specification.", ha="center", va="top", fontsize=LABEL_SIZE)
    ax.set_xlim(-3.7, 4.9)
    ax.set_ylim(-3.15, 2.5)
    clean(ax)
    save(fig, "ch09-guided-bend-jig")


def bend_convex_surface():
    fig, ax = plt.subplots(figsize=(TEACH_W, 3.6))
    _specimen(ax)
    _opening(ax, Op(2.75, 1.0, "3/32"))
    _opening(ax, Op(2.5, 0.45, TINY))
    _opening(ax, Op(3.0, SPEC_W, "3/16", "v", "corner"))
    callout(ax, "weld metal", (2.55, 1.3), (1.5, 2.15))
    callout(ax, "heat-affected zone:\ninspect it too", (WELD_X0 - 0.09, 0.2), (0.3, -0.75))
    callout(ax, "open discontinuity:\nmeasure its longest\ndimension, any direction",
            (2.8, 1.0), (4.6, 2.25))
    callout(ax, "pinpoint under 1/32 in.:\nnot counted", (2.5, 0.45), (3.6, -0.75))
    callout(ax, "corner crack: starts\nat an edge", (3.0, SPEC_W - 0.1), (6.6, 1.2))
    ax.text(0, 2.95, "The convex (outside) surface of a bent specimen - what to examine "
            "(PS-1 7.1)", ha="left", va="top", fontsize=LABEL_SIZE + 0.5)
    ax.set_xlim(-0.2, 7.6)
    ax.set_ylim(-1.2, 3.0)
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "ch09-bend-convex-surface")


TENS_W = F(3, 4)        # Exhibit B-2, T-1
TENS_T = F(3, 8)
TENS_LOAD = 19400


def tension_specimen():
    fig, ax = plt.subplots(figsize=(TEACH_W, 4.4))
    # plan view of a reduced-section specimen
    L, grip_w, red_w = 6.0, 1.5, 0.75
    red0, red1 = 1.6, 4.4
    r = 0.35
    top = [(0, grip_w / 2), (red0 - r, grip_w / 2), (red0, red_w / 2), (red1, red_w / 2),
           (red1 + r, grip_w / 2)]
    top += [(L, grip_w / 2)]
    bot = [(x, -y) for x, y in reversed(top)]
    ax.add_patch(Polygon(top + bot, closed=True, fc="white", ec="black", lw=LINE,
                         hatch=METAL_HATCH))
    ax.add_patch(Rectangle((2.8, -red_w / 2), 0.4, red_w, fc=WELD_FILL, ec="black", lw=0.9))
    dim(ax, (3.6, -red_w / 2), (3.6, red_w / 2))
    ax.text(3.7, 0, f"W = {float(TENS_W):.3f} in.", ha="left", va="center",
            fontsize=LABEL_SIZE, bbox={"fc": "white", "ec": "none", "pad": 1})
    callout(ax, "weld across the\nreduced section", (3.0, red_w / 2), (2.2, 1.55))
    callout(ax, "grip end", (0.5, grip_w / 2), (0.5, 1.4))
    ax.annotate("", xy=(-0.15, 0), xytext=(-0.9, 0),
                arrowprops={"arrowstyle": "<|-", "lw": 1.6, "color": "black"})
    ax.annotate("", xy=(L + 0.15, 0), xytext=(L + 0.9, 0),
                arrowprops={"arrowstyle": "<|-", "lw": 1.6, "color": "black"})
    # thickness end view
    metal(ax, [(L + 1.3, -0.375), (L + 1.3 + float(TENS_T), -0.375),
               (L + 1.3 + float(TENS_T), 0.375), (L + 1.3, 0.375)])
    ax.text(L + 1.3 + float(TENS_T) / 2, -0.5, f"T = {float(TENS_T):.3f} in.\n(end view)",
            ha="center", va="top", fontsize=LABEL_SIZE)
    area = TENS_W * TENS_T
    uts = TENS_LOAD / area
    lines = [
        "Tensile strength = maximum load / (W x T)   (PS-1 8.2)",
        f"Area = {float(TENS_W):.3f} x {float(TENS_T):.3f} = {float(area):.5f} sq in.",
        f"{TENS_LOAD:,} lb / {float(area):.5f} sq in. = {float(uts):,.0f} psi  "
        "(Exhibit B-2, T-1)",
        "G1 minimum 58,000 psi (PS-1 8.1)  ->  acceptable",
    ]
    for i, s in enumerate(lines):
        ax.text(0, -1.3 - 0.42 * i, s, ha="left", va="top", fontsize=LABEL_SIZE + 0.5,
                fontweight="bold" if i in (0, 3) else "normal")
    ax.set_xlim(-1.0, L + 2.2)
    ax.set_ylim(-3.2, 1.9)
    clean(ax)
    save(fig, "ch09-tension-specimen")
    return float(uts)


def corner_crack():
    fig, axs = plt.subplots(1, 2, figsize=(TEACH_W, 3.3))
    cases = [("corner", "3/16", "Plain corner crack\n-> judge by 7.2(c): limit 1/4 in.\n"
              "3/16 in. -> acceptable"),
             ("slag", "3/16", "Corner crack from slag\n-> judge by 7.2(a) and (b)\n"
              "3/16 in. > 1/8 in. -> reject")]
    for ax, (kind, ln, txt) in zip(axs, cases):
        ax.add_patch(Rectangle((0, 0), 2.0, 1.0, fc="white", ec="black", lw=LINE))
        ax.add_patch(Rectangle((0.7, 0), 0.6, 1.0, fc=WELD_FILL, ec="black", lw=0.8))
        scale = 2.5
        ln_d = float(F(ln)) * scale
        xs = 1.0 + np.array([0, 0.02, -0.02, 0.015, 0])
        ax.plot(xs, np.linspace(1.0, 1.0 - ln_d, 5), color="black", lw=1.8)
        if kind == "slag":
            y1 = 1.0 - ln_d
            ax.add_patch(Polygon([(0.93, y1), (1.06, y1 - 0.05), (1.09, y1 + 0.04),
                                  (0.98, y1 + 0.06)], closed=True, fc="black"))
            callout(ax, "slag\ninclusion", (1.05, y1 - 0.03), (1.95, 0.3))
        callout(ax, "specimen edge", (0.3, 1.0), (0.35, 1.35))
        ax.text(1.0, -0.15, txt, ha="center", va="top", fontsize=LABEL_SIZE)
        ax.set_xlim(-0.15, 2.3)
        ax.set_ylim(-1.0, 1.6)
        clean(ax)
    fig.text(0.5, 0.0, "Convex surface, enlarged. PS-1 7.2(c).", ha="center", va="bottom",
             fontsize=LABEL_SIZE)
    save(fig, "ch09-corner-crack")


def main():
    answers = {}
    for dr in DRILLS:
        name, entry = drill(dr)
        answers[name] = entry
    bend_types()
    guided_bend_jig()
    bend_convex_surface()
    uts = tension_specimen()
    corner_crack()
    path = write_answers("ch09-bends-answers", answers)
    print(f"ok: {len(answers)} drills + 5 teaching figures (T-1 = {uts:,.1f} psi); -> {path}")


if __name__ == "__main__":
    main()
