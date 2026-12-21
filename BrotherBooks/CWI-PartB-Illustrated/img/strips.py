"""Chapter 8 — discontinuities vs. the spec (PS-1 Sections 2 and 6).

Run:  python3 img/strips.py   ->  images/diagrams/ch08-*.png + ch08-strips-answers.json

Every drill is built from the constants in DRILLS. Positions along the weld are in inches
from the weld start and are drawn to the scale of the rule in the picture. The PS-1 verdict
in the answers file is computed from the same constants, so it is true by construction.
"""
from fractions import Fraction as F

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse, Rectangle

from drill_kit import LABEL_SIZE, arrow, box, draw_rule, frac, tag, write_answers
from style import LINE, WELD_FILL, clean, save

# ---------------------------------------------------------------- PS-1 limits used here
SMALL_PORE = F(1, 32)            # 6.5(b): pores smaller than this are not counted
PORE_1IN = F(1, 4)               # 6.5(b): max sum in any 1 in.
PORE_12IN = F(1, 2)              # 6.5(b): max sum in any 12 in.
UC_FREE = F(1, 32)               # 6.4(a)
UC_LIMIT = F(1, 16)              # 6.4(b)/(c)
UC_ACCUM = F(1)                  # 6.4(b): accumulated length in any 12 in.

DRILL_SIZE = (7.0, 2.6)
TEACH_W = 6.8
PLATE_FILL = "#f4f4f4"
RIPPLE = "#c8c8c8"

# Bead/plate layout (y is a drawing unit, not inches)
Y_BEAD_LO, Y_BEAD_HI = 0.80, 1.60
Y_PLATE_TOP = 2.25
Y_LABEL = 2.75


# ---------------------------------------------------------------- drill definitions
def P(x, d):
    """Pore at x in. from weld start, diameter d in."""
    return (F(x), F(d))


TINY = F(1, 64)

DRILLS = [
    # 1-in. rule, short fillet welds (rule graduated in 1/16 in.)
    {"id": "01", "kind": "pores", "weld": "fillet", "length": 4,
     "pores": [P("0.625", "1/16"), P("1.375", "3/32"), P("1.875", "1/16"),
               P("3.25", "1/16")]},
    {"id": "02", "kind": "pores", "weld": "fillet", "length": 4,
     "pores": [P("1.125", "3/32"), P("1.5", "3/32"), P("1.875", "1/16"),
               P("3.5", "1/32")],
     "note": "Densest 1 in. holds exactly 1/4 in.; the lone 1/32 in. pore is more than "
             "1 in. away from the cluster."},
    {"id": "03", "kind": "pores", "weld": "fillet", "length": 4,
     "pores": [P("0.75", "1/16"), P("2.125", "1/8"), P("2.5", "3/32"), P("2.875", "1/16")]},
    {"id": "04", "kind": "pores", "weld": "fillet", "length": 4,
     "pores": [P("1.0", "3/32"), P("1.5", "1/8"), P("1.125", TINY), P("1.25", TINY),
               P("1.375", TINY), P("1.75", TINY), P("1.875", TINY), P("3.0", TINY)],
     "note": "Trap: the 1/64 in. pores are not counted (PS-1 6.5(b)); counting the five "
             "near the cluster would give 19/64 in. in 1 in. and a wrong reject."},
    {"id": "05", "kind": "pores", "weld": "fillet", "length": 4,
     "pores": [P("0.5", "1/16"), P("2.75", "1/8"), P("3.25", "5/32")],
     "note": "Sliding-window case: the 0-1, 1-2, 2-3 and 3-4 in. blocks each hold 1/4 in. "
             "or less, but a 1 in. window from 2.5 to 3.5 in. holds 9/32 in."},
    {"id": "06", "kind": "pores", "weld": "fillet", "length": 4,
     "pores": [P("1.25", "3/16"), P("1.625", "1/32"), P("1.875", "1/32"),
               P("2.125", "1/32")],
     "note": "Tests that pores of exactly 1/32 in. ARE counted ('1/32 in. or larger')."},
    # 12-in. rule, longer fillet welds (rule graduated in 1/4 in. or 1/2 in.)
    {"id": "07", "kind": "pores", "weld": "fillet", "length": 14,
     "pores": [P(0.5, "1/8"), P(4, "3/32"), P(7, "1/8"), P(10, "3/32"), P(13.5, "1/8")],
     "note": "Trap: the whole 14 in. weld holds 9/16 in., but no 12 in. window can reach "
             "both end pores (13 in. apart), so the worst 12 in. holds 7/16 in."},
    {"id": "08", "kind": "pores", "weld": "fillet", "length": 12,
     "pores": [P(1, "1/8"), P(3.5, "1/8"), P(6, "3/32"), P(8.5, "3/32"), P(11, "1/16")],
     "note": "Exactly at the 1/2 in. in 12 in. limit -> acceptable."},
    {"id": "09", "kind": "pores", "weld": "fillet", "length": 12,
     "pores": [P(1, "1/8"), P(3.5, "1/8"), P(6, "1/8"), P(8.5, "3/32"), P(11, "1/16")]},
    {"id": "10", "kind": "pores", "weld": "fillet", "length": 24,
     "pores": [P(2, "1/16"), P(7, "1/8"), P(9, "1/8"), P(11, "1/8"), P(13, "1/8"),
               P(15, "3/32"), P(22, "1/16")],
     "note": "Sliding-window case: 0-12 in. holds 7/16 in. and 12-24 in. holds 9/32 in., "
             "but the window from 6 to 18 in. holds 19/32 in."},
    {"id": "11", "kind": "pores", "weld": "fillet", "length": 14,
     "pores": [P(1.5, "1/8"), P(4, "1/8"), P(7, "1/8"), P(10, "3/32"),
               P(2.5, TINY), P(3, TINY), P(5, TINY), P(5.5, TINY), P(6, TINY),
               P(8, TINY), P(8.5, TINY), P(9, TINY), P(11, TINY), P(12, TINY)],
     "note": "Trap: ten 1/64 in. pores are ignored. Counted sum 15/32 in. Counting them "
             "would give 5/8 in. and a wrong reject."},
    # Undercut (PS-1 6.4), fillet welds 12 in. long
    {"id": "12", "kind": "undercut", "weld": "fillet", "length": 12,
     "uc": [(F(1), F(3), F(1, 32)), (F(5), F(1, 2), F(3, 64)), (F(9), F(1, 4), F(3, 64))],
     "note": "The 3 in. run at 1/32 in. deep is allowed at any length (6.4(a))."},
    {"id": "13", "kind": "undercut", "weld": "fillet", "length": 12,
     "uc": [(F(1), F(1, 2), F(3, 64)), (F(4), F(1, 2), F(1, 16)), (F(8), F(1, 4), F(3, 64))]},
    {"id": "14", "kind": "undercut", "weld": "fillet", "length": 12,
     "uc": [(F(2), F(1, 2), F(1, 32)), (F(6), F(1, 4), F(5, 64))],
     "note": "Short but too deep: any undercut over 1/16 in. deep rejects (6.4(c))."},
    {"id": "15", "kind": "undercut", "weld": "fillet", "length": 12,
     "uc": [(F(2), F(1, 2), F(1, 16)), (F(7), F(1, 2), F(1, 16))],
     "note": "At the limit: 1/16 in. deep falls in 6.4(b); accumulated 1 in. = limit."},
    # Single-discontinuity cases
    {"id": "16", "kind": "groove_pore", "weld": "groove", "length": 6,
     "pores": [P("3.5", "1/16")]},
    {"id": "17", "kind": "crack", "weld": "fillet", "length": 6, "crack_x": F("2.75"),
     "crack_len": F(1, 4)},
    {"id": "18", "kind": "crater", "weld": "fillet", "length": 6},
]


# ---------------------------------------------------------------- evaluation
def _windows(pores, span, mode):
    """Largest counted-pore sum in any window of length span (three window conventions)."""
    counted = [(x, d) for x, d in pores if d >= SMALL_PORE]
    if not counted:
        return F(0)
    best = F(0)
    for x0, d0 in counted:
        if mode == "center":
            lo, hi = x0, x0 + span
            s = sum((d for x, d in counted if lo <= x <= hi), F(0))
        elif mode == "contained":
            lo, hi = x0 - d0 / 2, x0 - d0 / 2 + span
            s = sum((d for x, d in counted if x - d / 2 >= lo and x + d / 2 <= hi), F(0))
        else:  # touching: any part of the pore inside the window
            lo, hi = x0 - d0 / 2, x0 - d0 / 2 + span
            s = sum((d for x, d in counted if x + d / 2 >= lo and x - d / 2 <= hi), F(0))
        best = max(best, s)
    return best


def _blocks(pores, length, span):
    """Sums in fixed blocks 0-span, span-2span ... (the WRONG way, for the notes)."""
    counted = [(x, d) for x, d in pores if d >= SMALL_PORE]
    out = []
    start = F(0)
    while start < length:
        out.append(sum((d for x, d in counted if start <= x < start + span), F(0)))
        start += span
    return out


def eval_pores(dr):
    pores = dr["pores"]
    res = {}
    for span, limit, key in ((F(1), PORE_1IN, "1"), (F(12), PORE_12IN, "12")):
        sums = {m: _windows(pores, span, m) for m in ("center", "contained", "touching")}
        verdicts = {s > limit for s in sums.values()}
        assert len(verdicts) == 1, f"D8-{dr['id']}: window convention changes verdict {sums}"
        res[key] = (sums["center"], sums["center"] > limit)
    return res


def eval_undercut(dr):
    deep = [u for u in dr["uc"] if u[2] > UC_LIMIT]
    mid = [u for u in dr["uc"] if UC_FREE < u[2] <= UC_LIMIT]
    # weld is 12 in. long, so the whole weld is the 12 in. window
    accum = sum((u[1] for u in mid), F(0))
    return deep, accum


# ---------------------------------------------------------------- drawing
def _strip(ax, length, weld_kind):
    """Plan view of a weld with plates either side."""
    ax.add_patch(Rectangle((0, Y_BEAD_HI), length, Y_PLATE_TOP - Y_BEAD_HI, fc=PLATE_FILL,
                           ec="black", lw=0.9, hatch="////" if weld_kind == "groove" else None))
    ax.add_patch(Rectangle((0, 0.15), length, Y_BEAD_LO - 0.15, fc=PLATE_FILL, ec="black",
                           lw=0.9, hatch="////" if weld_kind == "groove" else None))
    ax.add_patch(Rectangle((0, Y_BEAD_LO), length, Y_BEAD_HI - Y_BEAD_LO, fc=WELD_FILL,
                           ec="black", lw=LINE))
    step = 0.25 if length <= 6 else 0.5
    mid = (Y_BEAD_LO + Y_BEAD_HI) / 2
    half = (Y_BEAD_HI - Y_BEAD_LO) / 2 - 0.05
    yy = np.linspace(-half, half, 15)
    for x in np.arange(step, length, step):
        xs = x - 0.45 * step * (1 - (yy / half) ** 2)
        ax.plot(xs, mid + yy, color=RIPPLE, lw=0.6, zorder=1.5)


def _spread(xs, gap):
    """Greedy label x positions with min gap, re-centered on the features they label."""
    out = []
    for x in xs:
        out.append(max(x, out[-1] + gap) if out else x)
    shift = (sum(out) - sum(xs)) / len(xs)
    return [o - shift for o in out]


def _setup(length, figsize=DRILL_SIZE):
    fig, ax = plt.subplots(figsize=figsize)
    pad = 0.04 * length
    ax.set_xlim(-pad, length + pad * 2.2)
    ax.set_ylim(-0.72, 3.72)
    ax.axis("off")
    k = figsize[0] / (length + pad * 3.2)  # printed inches per weld inch
    return fig, ax, k


def _rule(ax, length):
    minor = F(1, 16) if length <= 6 else (F(1, 4) if length <= 14 else F(1, 2))
    draw_rule(ax, 0, length, 0.12, 0.62, minor, label_every=1 if length <= 14 else 2)
    return minor


def _pores(ax, pores, k, length):
    exag = 1.0 if length <= 6 else 4.0
    mid = (Y_BEAD_LO + Y_BEAD_HI) / 2
    counted, tiny = [], []
    for x, d in pores:
        size_pt = max(2.2, float(d) * k * exag * 72)
        ax.scatter([float(x)], [mid], s=size_pt ** 2, c="black", zorder=5, linewidths=0)
        (tiny if d < SMALL_PORE else counted).append((x, d))
    counted.sort()
    if counted:
        gap = 0.50 / k
        lxs = _spread([float(x) for x, _ in counted], gap)
        for (x, d), lx in zip(counted, lxs):
            ax.plot([float(x), lx], [mid + 0.12, Y_LABEL - 0.14], color="black", lw=0.6)
            ax.text(lx, Y_LABEL, frac(d), ha="center", va="bottom", fontsize=LABEL_SIZE + 0.5)
    note = "Pore diameters in inches"
    if tiny:
        note += "; each small dot = 1/64 in. pore"
    if exag > 1:
        note += "; pores enlarged for clarity"
    ax.text(0, 3.7, note, ha="left", va="top", fontsize=LABEL_SIZE)


def _undercut(ax, ucs, k):
    lxs = _spread([float(x + ln / 2) for x, ln, _ in ucs], 1.9 / k)
    for (x, ln, depth), lx in zip(ucs, lxs):
        ax.add_patch(Rectangle((float(x), Y_BEAD_HI - 0.13), float(ln), 0.13, fc="black",
                               ec="black", lw=0.5, zorder=4))
        cx = float(x + ln / 2)
        ax.plot([cx, lx], [Y_BEAD_HI + 0.02, Y_LABEL - 0.14], color="black", lw=0.6)
        ax.text(lx, Y_LABEL, f"{frac(depth)} deep\n{frac(ln)} long", ha="center",
                va="bottom", fontsize=LABEL_SIZE, linespacing=1.0)
    ax.text(0, 3.7, "Undercut at the upper toe (black); depth by gauge, inches",
            ha="left", va="top", fontsize=LABEL_SIZE)


def _crack(ax, x, ln):
    mid = (Y_BEAD_LO + Y_BEAD_HI) / 2
    ys = np.linspace(mid - float(ln) * 1.6, mid + float(ln) * 1.6, 7)
    xs = float(x) + np.array([0, 0.03, -0.02, 0.03, -0.03, 0.02, 0])
    ax.plot(xs, ys, color="black", lw=1.3, zorder=5)
    ax.plot([float(x), float(x) + 0.6], [ys[-1] + 0.05, Y_LABEL - 0.1], color="black",
            lw=0.6)
    ax.text(float(x) + 0.6, Y_LABEL, f"transverse crack, {frac(ln)} in. long", ha="left",
            va="bottom", fontsize=LABEL_SIZE + 0.5)


def _crater(ax, length):
    mid = (Y_BEAD_LO + Y_BEAD_HI) / 2
    end = float(length)
    ax.add_patch(Ellipse((end - 0.32, mid), 0.5, (Y_BEAD_HI - Y_BEAD_LO) * 0.78, fc="white",
                         ec="black", lw=1.0, zorder=4))
    ax.add_patch(Ellipse((end - 0.30, mid), 0.30, (Y_BEAD_HI - Y_BEAD_LO) * 0.45,
                         fc="#dcdcdc", ec="#555555", lw=0.6, zorder=4))
    ax.plot([end - 0.32, end - 1.4], [Y_BEAD_HI - 0.05, Y_LABEL - 0.1], color="black",
            lw=0.6)
    ax.text(end - 1.4, Y_LABEL, "weld stop: depression below the bead surface",
            ha="right", va="bottom", fontsize=LABEL_SIZE + 0.5)


def _verdict(dr):
    """Return (shows, reading, ps1, notes) for the answers file."""
    kind = dr["kind"]
    if kind == "pores":
        r = eval_pores(dr)
        counted = sorted(d for _, d in dr["pores"] if d >= SMALL_PORE)
        n_tiny = sum(1 for _, d in dr["pores"] if d < SMALL_PORE)
        s1, bad1 = r["1"]
        s12, bad12 = r["12"]
        total = sum(counted, F(0))
        pos = ", ".join(f"{frac(d)} at {float(x):g}" for x, d in sorted(dr["pores"])
                        if d >= SMALL_PORE)
        reading = (f"counted pores (diameter at in. from start): {pos}; "
                   f"{n_tiny} pore(s) under 1/32 in. ignored; total counted {frac(total)} in.; "
                   f"max in any 1 in. = {frac(s1)} in.; max in any 12 in. = {frac(s12)} in.")
        if bad1 or bad12:
            why = []
            if bad1:
                why.append(f"{frac(s1)} in. in a 1 in. window exceeds 1/4 in.")
            if bad12:
                why.append(f"{frac(s12)} in. in a 12 in. window exceeds 1/2 in.")
            ps1 = "REJECT - PS-1 6.5(b): " + "; ".join(why)
        else:
            ps1 = (f"ACCEPT - PS-1 6.5(b): {frac(s1)} in. <= 1/4 in. in any 1 in. and "
                   f"{frac(s12)} in. <= 1/2 in. in any 12 in.")
        blocks = _blocks(dr["pores"], dr["length"], F(1))
        notes = dr.get("note", "")
        if dr["length"] <= 6:
            notes = (notes + " Fixed 1 in. blocks: "
                     + ", ".join(frac(b) for b in blocks) + ".").strip()
        shows = (f"plan view of a {dr['length']} in. fillet weld with surface pores, "
                 f"rule along the weld")
        return shows, reading, ps1, notes
    if kind == "undercut":
        deep, accum = eval_undercut(dr)
        segs = "; ".join(f"{frac(ln)} in. long x {frac(dp)} in. deep starting at {float(x):g} in."
                         for x, ln, dp in dr["uc"])
        reading = f"undercut segments: {segs}; accumulated 6.4(b) length = {frac(accum)} in."
        if deep:
            ps1 = (f"REJECT - PS-1 6.4(c): undercut {frac(deep[0][2])} in. deep is over "
                   f"1/16 in.")
        elif accum > UC_ACCUM:
            ps1 = (f"REJECT - PS-1 6.4(b): {frac(accum)} in. of undercut over 1/32 in. deep "
                   "in 12 in. exceeds 1 in.")
        else:
            ps1 = (f"ACCEPT - PS-1 6.4: no undercut over 1/16 in.; 6.4(b) accumulated "
                   f"{frac(accum)} in. <= 1 in. in 12 in.; 1/32 in. deep or less allowed at "
                   "any length (6.4(a))")
        return ("plan view of a 12 in. fillet weld with undercut segments at the toe",
                reading, ps1, dr.get("note", ""))
    if kind == "groove_pore":
        x, d = dr["pores"][0]
        return ("plan view of a 6 in. groove (butt) weld with one surface pore",
                f"one pore, {frac(d)} in. diameter, at {float(x):g} in.",
                "REJECT - PS-1 6.5(a): no visible porosity in groove welds",
                "Size does not matter; the same pore in a fillet weld would be acceptable.")
    if kind == "crack":
        return ("plan view of a 6 in. fillet weld with a short transverse crack",
                f"crack {frac(dr['crack_len'])} in. long at {float(dr['crack_x']):g} in.",
                "REJECT - PS-1 6.1: no crack of any size",
                "No measurement changes the answer; length is given only to show that "
                "small cracks still reject.")
    return ("plan view of a 6 in. fillet weld ending in an unfilled crater",
            "crater at the weld stop is below the bead surface (not filled to full section)",
            "REJECT - PS-1 6.3: craters shall be filled to the full cross-section",
            "No crack is drawn in the crater; if one were present 6.1 would also apply.")


def drill(dr):
    length = dr["length"]
    fig, ax, k = _setup(length)
    _strip(ax, length, dr["weld"])
    _rule(ax, length)
    kind = dr["kind"]
    if kind in ("pores", "groove_pore"):
        _pores(ax, dr["pores"], k, length)
    elif kind == "undercut":
        _undercut(ax, dr["uc"], k)
    elif kind == "crack":
        _crack(ax, dr["crack_x"], dr["crack_len"])
    else:
        _crater(ax, length)
    label = "Groove weld (butt joint)" if dr["weld"] == "groove" else "Fillet weld"
    ax.text(length + 0.03 * length, (Y_BEAD_LO + Y_BEAD_HI) / 2, label.replace(" (", "\n("),
            ha="left", va="center", fontsize=LABEL_SIZE, rotation=90)
    tag(ax, f"D8-{dr['id']}")
    name = f"ch08-st-{dr['id']}"
    save(fig, name)
    shows, reading, ps1, notes = _verdict(dr)
    return f"{name}.png", {"shows": shows, "reading": reading, "ps1": ps1, "notes": notes}


# ---------------------------------------------------------------- teaching figures
def sliding_window():
    length = 24
    pores = [(5, F(1, 8)), (8, F(1, 8)), (10.5, F(1, 8)), (13, F(1, 8)), (15.5, F(1, 8))]
    fig, ax, k = _setup(length, figsize=(TEACH_W, 4.2))
    ax.set_ylim(-0.75, 6.3)
    _strip(ax, length, "fillet")
    _rule(ax, length)
    _pores(ax, pores, k, length)
    rows = [(0, 12, 4.45, "fixed 0-12 in.: 3/8 in.  (looks OK)"),
            (12, 24, 4.45, "fixed 12-24 in.: 1/4 in.  (looks OK)"),
            (4, 16, 5.5, "ANY 12 in., e.g. 4-16 in.: 5/8 in.  -> over 1/2 in.")]
    for a, b, y, txt in rows:
        ax.plot([a, a, b, b], [y - 0.2, y, y, y - 0.2], color="black", lw=1.3 if a == 4 else 0.9,
                ls="-" if a == 4 else "--")
        ax.text((a + b) / 2, y + 0.08, txt, ha="center", va="bottom", fontsize=LABEL_SIZE,
                fontweight="bold" if a == 4 else "normal")
    ax.text(0, 6.3, "Slide the window along the whole weld; the worst position decides "
            "(PS-1 2.5)", ha="left", va="top", fontsize=LABEL_SIZE + 0.5)
    save(fig, "ch08-sliding-window")


def pore_sizing():
    pores = [(0.5, F(3, 32)), (1.35, F(1, 64)), (2.2, F(1, 16)), (3.05, F(1, 32)),
             (3.9, F(1, 64)), (4.75, F(1, 8)), (5.6, F(1, 64))]
    fig, ax = plt.subplots(figsize=(TEACH_W, 3.9))
    s = 1.0
    ax.add_patch(Rectangle((0, 0), 6.1, 0.9, fc=WELD_FILL, ec="black", lw=LINE))
    total = F(0)
    for x, d in pores:
        r = float(d) / 2 * 4.0  # enlarged 4x
        ax.add_patch(Ellipse((x, 0.45), 2 * r, 2 * r, fc="black", ec="black"))
        counted = d >= SMALL_PORE
        ax.text(x, 1.15, frac(d), ha="center", va="bottom", fontsize=LABEL_SIZE + 0.5)
        ax.text(x, -0.25, "count" if counted else "ignore", ha="center", va="top",
                fontsize=LABEL_SIZE, fontweight="bold" if counted else "normal",
                fontstyle="normal" if counted else "italic")
        if counted:
            total += d
        else:
            ax.plot([x - 0.3, x + 0.3], [1.08, 1.42], color="black", lw=1.0)
    counted_txt = " + ".join(frac(d) for _, d in pores if d >= SMALL_PORE)
    ax.text(0, -0.75, f"Sum of counted diameters = {counted_txt} = {frac(total)} in.",
            ha="left", va="top", fontsize=LABEL_SIZE + 1, fontweight="bold")
    ax.text(0, -1.2, "Pores under 1/32 in. are not counted (PS-1 6.5(b)). Use the diameter, "
            "not the area.\nMeasure each pore with a magnifier and rule or a pore gauge.",
            ha="left", va="top", fontsize=LABEL_SIZE + 0.5)
    ax.text(0, 1.75, "Pore diameters in inches (drawn 4x size)", ha="left", va="bottom",
            fontsize=LABEL_SIZE)
    ax.set_xlim(-0.1, 6.3 * s)
    ax.set_ylim(-2.0, 2.05)
    clean(ax)
    save(fig, "ch08-pore-sizing")


def linear_vs_rounded():
    fig, axs = plt.subplots(1, 2, figsize=(TEACH_W, 3.2))
    cases = [(F(3, 16), F(1, 32), "LINEAR"), (F(3, 32), F(1, 16), "ROUNDED")]
    for ax, (ln, w, kind) in zip(axs, cases):
        sc = 8.0
        ax.add_patch(Ellipse((0, 0), float(ln) * sc, float(w) * sc, fc="black"))
        ax.annotate("", xy=(-float(ln) * sc / 2, -0.55), xytext=(float(ln) * sc / 2, -0.55),
                    arrowprops={"arrowstyle": "<|-|>", "lw": 0.9, "color": "black"})
        ax.text(0, -0.72, f"length L = {frac(ln)} in.", ha="center", va="top",
                fontsize=LABEL_SIZE + 0.5)
        ax.annotate("", xy=(float(ln) * sc / 2 + 0.25, -float(w) * sc / 2),
                    xytext=(float(ln) * sc / 2 + 0.25, float(w) * sc / 2),
                    arrowprops={"arrowstyle": "<|-|>", "lw": 0.9, "color": "black"})
        ax.text(float(ln) * sc / 2 + 0.35, 0, f"W = {frac(w)} in.", ha="left", va="center",
                fontsize=LABEL_SIZE + 0.5)
        ratio = ln / w
        sign = ">" if ratio > 3 else "<="
        ax.text(0, 1.05, kind, ha="center", va="bottom", fontsize=LABEL_SIZE + 2,
                fontweight="bold")
        ax.text(0, 0.72, f"L / W = {ratio:g}  ({sign} 3)", ha="center", va="bottom",
                fontsize=LABEL_SIZE + 0.5)
        ax.set_xlim(-1.3, 1.9)
        ax.set_ylim(-1.35, 1.6)
        clean(ax)
    fig.text(0.5, 0.01, "PS-1 2.3: a discontinuity is linear when its length is more than "
             "three times its width (drawn 8x size)", ha="center", va="bottom",
             fontsize=LABEL_SIZE + 0.5)
    save(fig, "ch08-linear-vs-rounded")


def decision_flow():
    fig, ax = plt.subplots(figsize=(TEACH_W, 4.6))
    w, h = 2.45, 0.78
    b1 = box(ax, (1.4, 4.2), "1. Identify\nwhat it is\n(pore, undercut, crack)", w, 1.0)
    b2 = box(ax, (4.3, 4.2), "2. Measure\n(size, depth, length,\nposition on the weld)", w, 1.0)
    b3 = box(ax, (7.2, 4.2), "3. Find the clause\n(e.g. PS-1 6.4, 6.5)", w, 1.0)
    b4 = box(ax, (7.2, 2.4), "4. Compare\nmeasured value\nwith the limit", w, 1.0)
    b5 = box(ax, (4.3, 2.4), "Within limit\n(\"not more than\"\nincludes equal)", w, 1.0)
    b6 = box(ax, (7.2, 0.6), "Over the limit\nor not permitted\nat all", w, h + 0.2)
    box(ax, (1.4, 2.4), "ACCEPT\n(check the next\nitem too)", w, 1.0, fill="#eeeeee", bold=True)
    box(ax, (4.3, 0.6), "REJECT\n(record clause +\nmeasured value)", w, h + 0.2,
        fill="#cfcfcf", bold=True)
    arrow(ax, (b1[0] + w / 2, 4.2), (b2[0] - w / 2, 4.2))
    arrow(ax, (b2[0] + w / 2, 4.2), (b3[0] - w / 2, 4.2))
    arrow(ax, (7.2, 3.7), (7.2, 2.9))
    arrow(ax, (b4[0] - w / 2, 2.4), (b5[0] + w / 2, 2.4))
    arrow(ax, (b5[0] - w / 2, 2.4), (1.4 + w / 2, 2.4))
    arrow(ax, (7.2, 1.9), (7.2, 1.1))
    arrow(ax, (b6[0] - w / 2, 0.6), (4.3 + w / 2, 0.6))
    ax.set_xlim(0, 8.6)
    ax.set_ylim(-0.1, 4.9)
    clean(ax)
    save(fig, "ch08-decision-flow")


def main():
    answers = {}
    for dr in DRILLS:
        name, entry = drill(dr)
        answers[name] = entry
    sliding_window()
    pore_sizing()
    linear_vs_rounded()
    decision_flow()
    path = write_answers("ch08-strips-answers", answers)
    print(f"ok: {len(answers)} drills + 4 teaching figures; answers -> {path}")


if __name__ == "__main__":
    main()
