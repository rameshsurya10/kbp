"""Chapter 5 — the inspection tool kit: teaching figures and gauge-reading drills.

Run from the book folder:  python3 img/gauges.py
  -> images/diagrams/ch05-*.png  and  images/diagrams/ch05-gauges-answers.json

Every drill is built from the constants in the DRILL TABLES section, and what is drawn
(blade position, pointer, vernier lines, rule edges) is computed from those numbers, so the
answer in the JSON is true by construction. Drill images never print their answer.
"""
import json
import math
from fractions import Fraction

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle, Wedge
from matplotlib.path import Path as MplPath

from style import LINE, OUT_DIR, WELD_FILL, callout, dim, metal, save

# ------------------------------------------------------------------ print / style constants
GAUGE = "#d4d4d4"            # gauge steel (light grey, distinct from WELD_FILL)
DARK = "#3c3c3c"
DRILL_FIG = (6.5, 2.6)       # css prints drills at <= 80% text width (~5.6 in) / 2.7 in tall
DRILL_FS = 11                # 11 pt x 0.865 print scale = 9.5 pt on paper
TEACH_FS = 9.5
TAG_FS = 11
SINGLE_FIG = (3.7, 2.6)      # one-blade fillet drills (near-square section)
ANSWERS_FILE = OUT_DIR / "ch05-gauges-answers.json"
ANSWERS = {}

# ------------------------------------------------------------------ PS-1 limits used for verdicts
PS1_UNDERCUT_FREE = Fraction(1, 32)     # 6.4(a)
PS1_UNDERCUT_MAX = Fraction(1, 16)      # 6.4(b)/(c)
PS1_UNDERCUT_LEN = Fraction(1)          # 6.4(b): 1 in. in any 12 in.
PS1_REINF_MAX = Fraction(1, 8)          # 6.8
PS1_HILO_MAX = Fraction(1, 16)          # 4.5
PS1_ROOT_TOL = Fraction(1, 16)          # 4.2 root opening +/- 1/16

# ================================================================== DRILL TABLES
# Fillet gauge drills. legs = (leg on base plate, leg on upright), inches.
# kind "convex" -> leg (notch) blade; "concave" -> throat (pointed) blade.
# throat: actual throat for concave welds (root to face). panels: several blades on one weld.
FG_DRILLS = [
    {"id": "01", "kind": "convex", "legs": (Fraction(5, 16),) * 2, "blades": [Fraction(5, 16)]},
    {"id": "02", "kind": "convex", "legs": (Fraction(1, 4),) * 2, "blades": [Fraction(5, 16)]},
    {"id": "03", "kind": "convex", "legs": (Fraction(5, 16), Fraction(3, 8)),
     "blades": [Fraction(3, 8)]},
    {"id": "04", "kind": "concave", "legs": (Fraction(5, 16),) * 2, "throat": 0.25 * 0.7071,
     "blades": [Fraction(1, 4)]},
    {"id": "05", "kind": "concave", "legs": (Fraction(7, 16),) * 2,
     "throat": 0.3125 * 0.7071, "blades": [Fraction(3, 8)]},
    {"id": "06", "kind": "convex", "legs": (Fraction(1, 2),) * 2, "blades": [Fraction(1, 2)]},
    {"id": "07", "kind": "convex", "legs": (Fraction(7, 16),) * 2, "blades": [Fraction(1, 2)]},
    {"id": "08", "kind": "convex", "legs": (Fraction(3, 8),) * 2,
     "blades": [Fraction(5, 16), Fraction(3, 8), Fraction(7, 16)]},
    {"id": "09", "kind": "concave", "legs": (Fraction(5, 16),) * 2, "throat": 0.25 * 0.7071,
     "blades": [Fraction(5, 16), Fraction(3, 16), Fraction(1, 4)]},
    {"id": "10", "kind": "convex", "legs": (Fraction(1, 4), Fraction(3, 16)),
     "blades": [Fraction(1, 4)]},
]
CONVEX_BULGE = 0.15          # face bulge as a fraction of the leg (convex welds)

# Bridge cam drills, read in 1/32 in. steps. undercut: depth below plate; reinf: crown height.
# length: accumulated undercut length stated in the picture (needed for PS-1 6.4(b)).
BC_DRILLS = [
    {"id": "01", "mode": "undercut", "n32": 1},
    {"id": "02", "mode": "reinf", "n32": 3},
    {"id": "03", "mode": "undercut", "n32": 2, "length": Fraction(3, 4)},
    {"id": "04", "mode": "reinf", "n32": 5},
    {"id": "05", "mode": "undercut", "n32": 3},
    {"id": "06", "mode": "reinf", "n32": 4},
    {"id": "07", "mode": "undercut", "n32": 2, "length": Fraction(3, 2)},
    {"id": "08", "mode": "reinf", "n32": 2},
    {"id": "09", "mode": "reinf", "n32": 6},
    {"id": "10", "mode": "reinf", "n32": 7},
]

# Hi-Lo drills, 1/32 in. steps. hilo: internal misalignment; root: root opening vs WPS.
HL_DRILLS = [
    {"id": "01", "mode": "hilo", "n32": 1},
    {"id": "02", "mode": "hilo", "n32": 3},
    {"id": "03", "mode": "root", "n32": 5, "wps": Fraction(1, 8)},
    {"id": "04", "mode": "hilo", "n32": 2},
    {"id": "05", "mode": "hilo", "n32": 4},
    {"id": "06", "mode": "root", "n32": 8, "wps": Fraction(1, 8)},
]

# Vernier caliper drills. inch: 0.001 in. vernier (25 div over 0.600 in.);
# mm: 0.05 mm vernier (20 div over 19 mm). win = (lines shown before, after the coincident one)
CAL_DRILLS = [
    {"id": "01", "unit": "in", "value": 0.388, "win": (3, 4)},
    {"id": "02", "unit": "mm", "value": 12.35, "win": (4, 3)},
    {"id": "03", "unit": "in", "value": 1.254, "win": (2, 5)},
    {"id": "04", "unit": "mm", "value": 27.80, "win": (3, 3)},
    {"id": "05", "unit": "in", "value": 2.071, "win": (5, 2)},
    {"id": "06", "unit": "mm", "value": 8.65, "win": (2, 4)},
    {"id": "07", "unit": "in", "value": 0.519, "win": (4, 3)},
    {"id": "08", "unit": "mm", "value": 41.15, "win": (3, 4)},
]

# Steel rule drills (1/16 in.). start: rule mark under the left end of the feature.
RULE_DRILLS = [
    {"id": "01", "feature": "face", "start": Fraction(0), "length": Fraction(3, 8)},
    {"id": "02", "feature": "face", "start": Fraction(1), "length": Fraction(13, 16)},
    {"id": "03", "feature": "crack", "start": Fraction(0), "length": Fraction(19, 16)},
    {"id": "04", "feature": "undercut", "start": Fraction(1), "length": Fraction(9, 8)},
    {"id": "05", "feature": "segment", "start": Fraction(0), "length": Fraction(23, 16)},
    {"id": "06", "feature": "face", "start": Fraction(2), "length": Fraction(5, 8)},
]
SEGMENT_SPEC = Fraction(3, 2)        # specified intermittent segment length for RULE 05


# ================================================================== helpers
def frac(x):
    """Inch fraction text: 0.4375 -> '7/16', 1.1875 -> '1-3/16'."""
    f = Fraction(x).limit_denominator(64)
    whole, rem = divmod(f, 1)
    if rem == 0:
        return str(whole)
    if whole == 0:
        return f"{rem.numerator}/{rem.denominator}"
    return f"{whole}-{rem.numerator}/{rem.denominator}"


def record(name, shows, reading, ps1="n/a", notes=""):
    ANSWERS[f"{name}.png"] = {"shows": shows, "reading": reading, "ps1": ps1, "notes": notes}


def finish(fig, name):
    for ax in fig.axes:
        for t in ax.texts:
            t.set_zorder(12)
    return save(fig, name)


def off(ax, lim, equal=True):
    ax.set_xlim(lim[0], lim[1])
    ax.set_ylim(lim[2], lim[3])
    if equal:
        ax.set_aspect("equal")
    ax.axis("off")


def tag(fig, text, where="br"):
    """Neutral traceability tag in a corner: br, bl, tl or tr."""
    right, top = where[1] == "r", where[0] == "t"
    fig.text(0.995 if right else 0.0, 0.995 if top else 0.0, text,
             ha="right" if right else "left", va="top" if top else "bottom",
             fontsize=TAG_FS, color=DARK)


def drill_fig():
    return plt.figure(figsize=DRILL_FIG)


# ================================================================== fillet gauge geometry
def fillet_face(a_h, a_v, bulge, n=80):
    """Face points from the base-plate toe (a_h, 0) to the upright toe (0, a_v)."""
    t = np.linspace(0, 1, n)
    length = math.hypot(a_h, a_v)
    nx, ny = a_v / length, a_h / length                 # outward normal of the chord
    s = bulge * np.sin(np.pi * t)
    return np.column_stack((a_h * (1 - t) + s * nx, a_v * t + s * ny))


def convex_blade(L, u, size):
    """Leg blade: square notch L x L, block of side `size`, shifted (u, u) off the plates."""
    return [(u, u + L), (u + L, u + L), (u + L, u), (u + size, u), (u + size, u + size),
            (u, u + size)]


def concave_blade(L, v, size):
    """Throat blade: feet on both plates, pointed tip at (L/2, L/2) i.e. nominal throat."""
    foot = 2.6 * L
    return [(v, v + foot), (v + L / 2, v + L / 2), (v + foot, v), (v + size, v),
            (v + size, v + size), (v, v + size)]


def seat_offset(weld_pts, make_blade, step):
    """Smallest outward shift at which the blade does not cut into the weld."""
    shift = 0.0
    for _ in range(20000):
        path = MplPath(make_blade(shift))
        if not path.contains_points(weld_pts, radius=-1e-9).any():
            return shift
        shift += step
    raise RuntimeError("blade never clears the weld")


def fillet_weld(spec):
    a_h, a_v = (float(x) for x in spec["legs"])
    if spec["kind"] == "convex":
        bulge = CONVEX_BULGE * min(a_h, a_v)
    else:                                   # concave: set face so root-to-face = throat
        bulge = spec["throat"] - a_h / math.sqrt(2)
    face = fillet_face(a_h, a_v, bulge)
    return np.vstack(([0.0, 0.0], face)), bulge


def fillet_panel(ax, spec, blade, scale, fs, label=None):
    """Draw a T-joint, the weld and one seated blade. Returns (shift, gap_facts)."""
    S = scale
    T = 0.4 * S
    metal(ax, [(-1.1 * S, -T), (3.3 * S, -T), (3.3 * S, 0), (-1.1 * S, 0)])
    metal(ax, [(-T, 0), (0, 0), (0, 3.3 * S), (-T, 3.3 * S)])
    pts, _ = fillet_weld(spec)
    ax.add_patch(Polygon(pts, closed=True, fc=WELD_FILL, ec="black", lw=LINE, zorder=3))
    L = float(blade)
    if spec["kind"] == "convex":
        size = 2.3 * L
        maker = lambda s: convex_blade(L, s, size)  # noqa: E731
    else:
        size = 3.2 * L
        maker = lambda s: concave_blade(L, s, size)  # noqa: E731
    shift = seat_offset(pts[1:], maker, step=S / 3000)
    if shift < S / 300:
        shift = 0.0
    poly = maker(shift)
    ax.add_patch(Polygon(poly, closed=True, fc=GAUGE, ec="black", lw=1.3, zorder=4))
    cx = shift + 0.62 * size
    ax.text(cx, shift + 0.72 * size, f'{frac(blade)}"', ha="center", va="center",
            fontsize=fs, fontweight="bold", zorder=12)
    if label:
        ax.text(-1.0 * S, 3.15 * S, label, ha="left", va="top", fontsize=fs + 1,
                fontweight="bold")
    off(ax, (-1.15 * S, 3.35 * S, -T - 0.05 * S, 3.35 * S))
    return shift


def fillet_verdict(spec, blade, shift):
    a_h, a_v = spec["legs"]
    if spec["kind"] == "convex":
        if shift > 0:
            return ("gauge cannot seat: it rides up on the weld (gap between gauge and both "
                    "plates) - weld larger than this blade")
        short = [f"{side} leg {frac(a)} (gap {frac(blade - a)} at that toe)"
                 for side, a in (("base", a_h), ("upright", a_v)) if a < blade]
        if not short:
            return "blade seats on both plates and both toes touch the notch - FITS"
        return "undersize: " + "; ".join(short)
    need = float(blade) / math.sqrt(2)
    if shift > 0:
        return ("tip hits the face before the feet seat (gap under both feet) - actual throat "
                f"{spec['throat']:.3f} in. exceeds this blade's {need:.3f} in.")
    if spec["throat"] < need - 1e-4:
        return (f"gap at the tip: actual throat {spec['throat']:.3f} in. < {need:.3f} in. "
                f"needed for {frac(blade)} in. - UNDERSIZE")
    return "feet seated and tip touches the face - FITS"


def fillet_drills():
    for spec in FG_DRILLS:
        name = f"ch05-fg-{spec['id']}"
        blades = spec["blades"]
        fig = plt.figure(figsize=SINGLE_FIG) if len(blades) == 1 else drill_fig()
        scale = float(max(max(blades), max(spec["legs"])))
        n = len(blades)
        letters = "ABC"
        results = []
        for i, blade in enumerate(blades):
            if n == 1:
                ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
            else:
                ax = fig.add_axes([i / n + 0.01, 0.0, 1 / n - 0.02, 1.0])
            shift = fillet_panel(ax, spec, blade, scale, DRILL_FS,
                                 letters[i] if n > 1 else None)
            results.append((blade, shift, fillet_verdict(spec, blade, shift)))
        tag(fig, f"5-FG-{spec['id']}", where="tr")
        finish(fig, name)
        a_h, a_v = spec["legs"]
        legs = (f"legs {frac(a_h)} in. (base) x {frac(a_v)} in. (upright)"
                if a_h != a_v else f"equal legs {frac(a_h)} in.")
        shows = f"{spec['kind']} fillet, {legs}"
        if spec["kind"] == "concave":
            shows += f", actual throat {spec['throat']:.3f} in."
        if n == 1:
            blade, shift, verdict = results[0]
            shows += f"; {spec['kind'] == 'convex' and 'leg' or 'throat'} blade {frac(blade)} in."
            reading = verdict
            if spec["kind"] == "convex":
                size = min(a_h, a_v)
                reading += f". Fillet size (smaller leg) = {frac(size)} in."
        else:
            shows += "; panels " + ", ".join(f"{letters[i]} = {frac(b)} in. blade"
                                             for i, (b, _, _) in enumerate(results))
            fit = [letters[i] for i, (_, s, v) in enumerate(results) if "FITS" in v]
            reading = f"blade that fits: {', '.join(fit)}. " + " | ".join(
                f"{letters[i]}: {v}" for i, (_, _, v) in enumerate(results))
        notes = "Blade size is stamped on the drawn blade. Drawing scale is enlarged, not 1:1."
        if spec["kind"] == "concave":
            notes += (" Throat blade tip sits at 0.707 x blade size from the root "
                      "(nominal throat).")
        ps1 = "n/a (size check against the blade; PS-1 6.6 needs the nominal size and length)"
        if spec["id"] in ("02", "07"):
            ps1 = ("if nominal = blade size: undersize by 1/16 in. - PS-1 6.6(a) allows this "
                   "only over <=10% of the length and never within 2 in. of an end")
        if spec["id"] == "03":
            ps1 = ("if nominal = 3/8 in.: base leg 1/16 in. under - same 6.6(a)/(b) "
                   "conditions apply")
        if spec["id"] == "05":
            ps1 = ("if nominal = 3/8 in.: PS-1 6.7 concave rule - actual throat 0.221 in. < "
                   "0.265 in. required -> REJECT")
        if spec["id"] in ("04", "09"):
            ps1 = "if nominal = 1/4 in.: actual throat = 0.177 in. = required -> ACCEPT (6.7)"
        record(name, shows, reading, ps1, notes)


# ================================================================== slider (bridge cam / Hi-Lo)
def slider_window(ax, n32, lo32, hi32, fs, pos_word=None, neg_word=None):
    """Enlarged scale window: sliding bar with index on the left, graduated body on the right.

    Units on y are 32nds of an inch. The index arrow sits exactly at n32. Words are written
    sideways at the right edge for the + (above zero) and - (below zero) parts of the scale.
    """
    ax.add_patch(Rectangle((0, lo32 - 0.9), 3.9, hi32 - lo32 + 1.8, fc="white", ec="black",
                           lw=1.2))
    ax.add_patch(Rectangle((0.15, lo32 - 0.9), 0.85, hi32 - lo32 + 1.8, fc=GAUGE, ec="black",
                           lw=1.0))
    for k in range(lo32, hi32 + 1):
        ln = 0.85 if k % 4 == 0 else (0.6 if k % 2 == 0 else 0.35)
        ax.plot([1.0, 1.0 + ln], [k, k], color="black", lw=1.0)
        if k % 2 == 0:
            ax.text(2.0, k, "0" if k == 0 else frac(Fraction(abs(k), 32)), ha="left",
                    va="center", fontsize=fs)
    ax.plot([0.15, 1.0], [n32, n32], color="black", lw=2.2)
    ax.add_patch(Polygon([(0.62, n32 + 0.32), (1.0, n32), (0.62, n32 - 0.32)], closed=True,
                         fc="black", ec="black"))
    if pos_word and hi32 > 0:
        ax.text(3.55, hi32 / 2, pos_word, rotation=90, ha="center", va="center", fontsize=fs)
    if neg_word and lo32 < 0:
        ax.text(3.55, lo32 / 2, neg_word, rotation=90, ha="center", va="center", fontsize=fs)
    off(ax, (-0.1, 4.0, lo32 - 1.0, hi32 + 1.0), equal=False)


def _bridge_body(ax, x0, x1, y, h=0.42, legs=0.3):
    """Generic bridge-cam body: bar with two feet whose soles sit at height y."""
    ax.add_patch(Polygon([(x0, y), (x0 + 0.25, y), (x0 + 0.25, y + legs), (x1 - 0.25, y + legs),
                          (x1 - 0.25, y), (x1, y), (x1, y + legs + h), (x0, y + legs + h)],
                         closed=True, fc=GAUGE, ec="black", lw=1.2, zorder=5))
    return y + legs + h


def _pointer(ax, x, tip_y, top_y, width=0.16):
    ax.add_patch(Polygon([(x - width / 2, top_y), (x - width / 2, tip_y + 0.12), (x, tip_y),
                          (x + width / 2, tip_y + 0.12), (x + width / 2, top_y)],
                         closed=True, fc="white", ec="black", lw=1.2, zorder=6))


EXAG = 0.17                  # section drawing units per 1/32 in. (vertical exaggeration)


def section_undercut(ax, n32, fs, labels=False):
    d = n32 * EXAG
    # base plate with a notch (undercut) at the toe of a weld lying to the left
    metal(ax, [(0, -1.2), (6.0, -1.2), (6.0, 0), (2.75, 0), (2.45, -d), (2.15, 0), (0, 0)])
    ax.add_patch(Polygon([(0, 0), (2.15, 0), (1.55, 0.5), (0, 0.62)], closed=True,
                         fc=WELD_FILL, ec="black", lw=LINE, zorder=2))
    # body sits on the plate beyond the notch; an arm reaches over the notch to the pointer
    top = _bridge_body(ax, 3.0, 5.8, 0, legs=0.75)
    ax.add_patch(Rectangle((2.2, top - 0.42), 0.8, 0.42, fc=GAUGE, ec="black", lw=1.2,
                           zorder=5))
    _pointer(ax, 2.45, -d, top + 0.7)
    if labels:
        ax.text(0.7, 0.25, "weld", ha="center", va="center", fontsize=fs)
        callout(ax, "undercut", (2.45, -d / 2), (1.0, 1.15))
        ax.text(4.4, top + 0.1, "body on the\nbase metal", ha="center", va="bottom",
                fontsize=fs)
    off(ax, (-0.1, 6.1, -1.3, top + 0.9 + (0.5 if labels else 0)))


def section_reinf(ax, n32, fs, labels=False):
    h = n32 * EXAG
    metal(ax, [(0, -1.2), (2.7, -1.2), (2.45, 0), (0, 0)])
    metal(ax, [(3.3, -1.2), (6.0, -1.2), (6.0, 0), (3.55, 0)])
    t = np.linspace(0, 1, 50)
    crown = [(3.75 - 1.5 * s, h * math.sin(math.pi * s)) for s in t]
    ax.add_patch(Polygon([(2.7, -1.2), (3.3, -1.2), (3.55, 0)] + crown + [(2.45, 0)],
                         closed=True, fc=WELD_FILL, ec="black", lw=LINE, zorder=2))
    ax.plot([2.25, 3.75], [0, 0], color="black", lw=0.8, ls=(0, (3, 2)), zorder=3)
    top = _bridge_body(ax, 0.6, 5.4, 0, legs=1.45)
    _pointer(ax, 3.0, h, top + 0.7)
    if labels:
        ax.text(3.0, -0.6, "weld", ha="center", va="center", fontsize=fs)
        ax.text(3.0, -1.35, "feet rest on the base metal", ha="center", va="top",
                fontsize=fs)
    off(ax, (-0.1, 6.1, -1.3 - (0.5 if labels else 0), top + 0.9))


def bridge_cam_drills():
    for spec in BC_DRILLS:
        name = f"ch05-bc-{spec['id']}"
        fig = drill_fig()
        n32 = spec["n32"]
        val = Fraction(n32, 32)
        ax = fig.add_axes([0.0, 0.12, 0.6, 0.82])
        if spec["mode"] == "undercut":
            section_undercut(ax, n32, DRILL_FS)
            win = fig.add_axes([0.66, 0.07, 0.3, 0.84])
            slider_window(win, -n32, -5, 3, DRILL_FS, pos_word="above",
                          neg_word="DEPTH")
            if "length" in spec:
                ax.text(3.0, -1.45, f"undercut length in this 12 in. of weld: "
                        f"{frac(spec['length'])} in.", ha="center", va="top", fontsize=DRILL_FS)
            what = "undercut depth"
        else:
            section_reinf(ax, n32, DRILL_FS)
            win = fig.add_axes([0.66, 0.07, 0.3, 0.84])
            slider_window(win, n32, -3, 8, DRILL_FS, pos_word="HEIGHT",
                          neg_word="below")
            what = "groove weld reinforcement height"
        fig.text(0.81, 0.995, "scale, enlarged (in.)", ha="center", va="top", fontsize=DRILL_FS)
        fig.text(0.81, 0.0, "0 = base-metal surface", ha="center", va="top", fontsize=DRILL_FS)
        tag(fig, f"5-BC-{spec['id']}", where="tl")
        finish(fig, name)
        reading = f"{what} = {frac(val)} in. ({n32}/32)"
        if spec["mode"] == "undercut":
            if val <= PS1_UNDERCUT_FREE:
                ps1 = "ACCEPT - 6.4(a): up to 1/32 in. deep is acceptable at any length"
            elif val <= PS1_UNDERCUT_MAX:
                if "length" in spec:
                    ok = spec["length"] <= PS1_UNDERCUT_LEN
                    ps1 = (f"{'ACCEPT' if ok else 'REJECT'} - 6.4(b): over 1/32 to 1/16 in. "
                           f"deep allowed only if accumulated length <= 1 in. in any 12 in.; "
                           f"stated length {frac(spec['length'])} in.")
                else:
                    ps1 = ("CONDITIONAL - 6.4(b): accept only if accumulated length <= 1 in. "
                           "in any 12 in. (exactly at the 1/16 in. depth limit)")
            else:
                ps1 = "REJECT - 6.4(c): undercut over 1/16 in. deep"
        else:
            ok = val <= PS1_REINF_MAX
            at = " (exactly at the limit)" if val == PS1_REINF_MAX else ""
            ps1 = (f"{'ACCEPT' if ok else 'REJECT'} - 6.8: reinforcement flush to 1/8 in. "
                   f"max{at}")
        record(name, f"bridge cam gauge, sliding pointer, measuring {what}", reading, ps1,
               "Scale graduated in 1/32 in., numbered every 1/16 in.; zero = base-metal "
               "surface (feet). Pointer index = value. Section is drawn exaggerated, read the "
               "scale window.")


# ================================================================== Hi-Lo gauge
def section_hilo(ax, n32, fs, labels=False):
    m = n32 * EXAG
    wall, rf = 1.5, 0.3
    # left wall: inside surface at y = 0. Right wall sits m lower (it stands proud into the bore)
    metal(ax, [(0, 0), (2.8, 0), (2.8, rf), (2.2, wall), (0, wall)])
    metal(ax, [(3.2, -m), (6.0, -m), (6.0, wall - m), (3.8, wall - m), (3.2, rf - m)])
    foot_y = -m
    # gauge in the bore: body pressed up against the right wall, finger up to the left wall
    ax.add_patch(Rectangle((3.4, foot_y - 0.75), 2.2, 0.75, fc=GAUGE, ec="black", lw=1.2,
                           zorder=5))
    ax.add_patch(Rectangle((2.0, foot_y - 0.75), 1.4, 0.32, fc=GAUGE, ec="black", lw=1.2,
                           zorder=5))
    ax.add_patch(Rectangle((2.1, foot_y - 0.43), 0.28, 0.43 + m, fc="white", ec="black",
                           lw=1.2, zorder=6))
    ax.text(3.0, wall + 0.12, "outside", ha="center", va="bottom", fontsize=fs)
    ax.text(5.9, foot_y - 0.9, "bore (inside)", ha="right", va="top", fontsize=fs)
    if labels:
        callout(ax, "finger", (2.24, -0.25), (0.8, -0.95))
        ax.text(4.5, foot_y - 0.38, "body", ha="center", va="center", fontsize=fs)
    off(ax, (-0.1, 6.1, foot_y - 1.55, wall + 0.55))


TAPER_W = 0.30               # drawing units of leaf width per 1/32 in. (enlarged)
TAPER_L = 0.30               # drawing units of leaf length per 1/32 in. of width
TAPER_MAX = 12               # leaf graduated to 12/32 = 3/8 in.


def section_root(ax, n32, fs, labels=False):
    """Root opening read with the tapered leaf: the leaf stops where its width = gap.

    The leaf is graduated in 1/32 in. of width; the graduation level with the root-face
    edge (marked with the black arrow) is the reading, shown enlarged in the scale window.
    """
    w = n32 * TAPER_W
    rf = 0.6                                 # root face height (drawing units)
    xl, xr = -w / 2, w / 2
    metal(ax, [(xl - 3.2, 0), (xl, 0), (xl, rf), (xl - 2.3, 3.4), (xl - 3.2, 3.4)])
    metal(ax, [(xr + 3.2, 0), (xr, 0), (xr, rf), (xr + 2.3, 3.4), (xr + 3.2, 3.4)])
    tip_y = rf - n32 * TAPER_L               # leaf width = w exactly at y = rf
    top_y = tip_y + TAPER_MAX * TAPER_L

    def half(y):
        return (y - tip_y) / TAPER_L * TAPER_W / 2

    ax.add_patch(Polygon([(0, tip_y), (half(top_y), top_y), (-half(top_y), top_y)],
                         closed=True, fc=GAUGE, ec="black", lw=1.2, zorder=5))
    for j in range(1, TAPER_MAX + 1):
        y = tip_y + j * TAPER_L
        hw = half(y)
        ax.plot([-hw, -hw + (0.8 if j % 2 == 0 else 0.45) * hw], [y, y], color="black",
                lw=0.8, zorder=6)
    ax.plot([0, xr + 3.4], [rf, rf], color="black", lw=0.9, ls=(0, (3, 2)), zorder=7)
    ax.add_patch(Polygon([(xr + 3.9, rf + 0.25), (xr + 3.4, rf), (xr + 3.9, rf - 0.25)],
                         closed=True, fc="black", ec="black", zorder=8))
    ax.text(xl - 1.6, -0.15, "inside", ha="center", va="top", fontsize=fs)
    if labels:
        callout(ax, "tapered leaf", (0.0, top_y - 0.5), (xl - 1.2, max(top_y, 3.4) + 0.8))
    off(ax, (xl - 3.3, xr + 4.0, min(tip_y, 0) - 0.7,
             max(top_y, 3.4) + (1.2 if labels else 0.2)))


def hilo_drills():
    for spec in HL_DRILLS:
        name = f"ch05-hl-{spec['id']}"
        fig = drill_fig()
        n32 = spec["n32"]
        val = Fraction(n32, 32)
        win = fig.add_axes([0.66, 0.0, 0.3, 0.88])
        if spec["mode"] == "hilo":
            ax = fig.add_axes([0.0, 0.0, 0.6, 0.94])
            section_hilo(ax, n32, DRILL_FS)
            slider_window(win, n32, 0, 8, DRILL_FS, pos_word="finger out")
            fig.text(0.81, 0.995, "scale, enlarged (in.)", ha="center", va="top",
                     fontsize=DRILL_FS)
            reading = f"internal misalignment (hi-lo) = {frac(val)} in. ({n32}/32)"
            ok = val <= PS1_HILO_MAX
            at = " (exactly at the limit)" if val == PS1_HILO_MAX else ""
            ps1 = f"{'ACCEPT' if ok else 'REJECT'} - 4.5: inside offset max 1/16 in.{at}"
            shows = "Hi-Lo gauge in the bore, body on the high wall, finger on the low wall"
            notes = ("Scale in 1/32 in., numbered every 1/16 in.; zero = finger flush with the "
                     "body face. Section drawn exaggerated; read the scale window.")
        else:
            ax = fig.add_axes([0.08, 0.0, 0.5, 0.86])
            section_root(ax, n32, DRILL_FS)
            slider_window(win, n32, 0, TAPER_MAX, DRILL_FS, pos_word="leaf width")
            fig.text(0.81, 0.995, "leaf, enlarged (in.)", ha="center", va="top",
                     fontsize=DRILL_FS)
            fig.text(0.0, 0.995, f"WPS root opening: {frac(spec['wps'])} in.", ha="left",
                     va="top", fontsize=DRILL_FS)
            reading = f"root opening = {frac(val)} in. ({n32}/32)"
            lo, hi = spec["wps"] - PS1_ROOT_TOL, spec["wps"] + PS1_ROOT_TOL
            ok = lo <= val <= hi
            ps1 = (f"{'ACCEPT' if ok else 'REJECT'} - 4.2: root opening {frac(spec['wps'])} "
                   f"+/- 1/16 in. (range {frac(lo)} to {frac(hi)} in.)")
            shows = ("Hi-Lo gauge tapered leaf pushed into the root opening (pipe section), "
                     "leaf graduations enlarged at right")
            notes = ("Leaf graduated every 1/32 in. of width, numbered every 1/16 in. in the "
                     "window; the black arrow in the section marks the root-face edge, the "
                     "window arrow is the same level.")
        tag(fig, f"5-HL-{spec['id']}", where="bl")
        finish(fig, name)
        record(name, shows, reading, ps1, notes)


# ================================================================== vernier caliper
CAL = {
    "in": {"main": 0.025, "vstep": 0.024, "ndiv": 25, "lab_every": 5, "unit": "in.",
           "least": 0.001},
    "mm": {"main": 1.0, "vstep": 0.95, "ndiv": 20, "lab_every": 2, "unit": "mm",
           "least": 0.05},
}


def _main_ticks(ax, unit, lo, hi, fs, big):
    c = CAL[unit]
    k0, k1 = math.ceil(lo / c["main"] - 1e-9), math.floor(hi / c["main"] + 1e-9)
    for k in range(k0, k1 + 1):
        x = k * c["main"]
        if unit == "in":
            major, mid = k % 4 == 0, k % 2 == 0
        else:
            major, mid = k % 10 == 0, k % 5 == 0
        h = 0.95 if major else (0.65 if mid else 0.45)
        ax.plot([x, x], [0, h], color="black", lw=0.55)
        if major:
            if unit == "in":
                inch, tenth = divmod(round(x * 10), 10)
                txt, w = (str(inch), "bold") if tenth == 0 else (str(tenth), "normal")
                size = fs + 3 if tenth == 0 else fs
            else:
                txt, w, size = str(round(x)), "normal", fs
            if big:
                ax.text(x, h + 0.08, txt, ha="center", va="bottom", fontsize=size,
                        fontweight=w)


def _vernier_ticks(ax, unit, start, lines, fs):
    c = CAL[unit]
    for i in lines:
        x = start + i * c["vstep"]
        labelled = i % c["lab_every"] == 0
        h = 0.75 if labelled else 0.45
        ax.plot([x, x], [0, -h], color="black", lw=0.55)
        if labelled:
            lab = str(i) if unit == "in" else str(i // 2)
            ax.text(x, -h - 0.08, lab, ha="center", va="top", fontsize=fs)


def caliper_strip(ax, unit, value, lo, hi, lines, fs, box=None):
    ax.add_patch(Rectangle((lo, 0), hi - lo, 1.55, fc="white", ec="black", lw=1.0))
    ax.add_patch(Rectangle((lo, -1.4), hi - lo, 1.4, fc=GAUGE, ec="black", lw=1.0))
    _main_ticks(ax, unit, lo, hi, fs, big=True)
    _vernier_ticks(ax, unit, value, lines, fs)
    if box:
        ax.add_patch(Rectangle((box[0], -1.3), box[1] - box[0], 2.75, fill=False, ec="black",
                               lw=1.0, ls=(0, (4, 2))))
    off(ax, (lo, hi, -1.45, 1.6), equal=False)


def caliper_drills():
    for spec in CAL_DRILLS:
        name = f"ch05-cal-{spec['id']}"
        unit, value = spec["unit"], spec["value"]
        c = CAL[unit]
        main_units = round(value / c["least"])
        per = round(c["main"] / c["least"])
        j = main_units % per                       # coincident vernier line
        assert abs((value + j * c["vstep"]) / c["main"] - round(
            (value + j * c["vstep"]) / c["main"])) < 1e-6
        fig = drill_fig()
        span_end = value + c["ndiv"] * c["vstep"]
        lo = math.floor(value / (4 * c["main"])) * 4 * c["main"] - 0.6 * c["main"]
        if unit == "mm":
            lo = math.floor(value) - 2.6
        hi = span_end + 1.6 * c["main"]
        if unit == "in" and math.floor(hi) < lo:
            # No bold whole-inch numeral in view: widen left so the reader sees which inch it is.
            lo = math.floor(value) - 0.6 * c["main"]
        a, b = spec["win"]
        i0, i1 = max(0, j - a), min(c["ndiv"], j + b)
        wlo = value + i0 * c["vstep"] - 0.6 * c["main"]
        whi = value + i1 * c["vstep"] + 0.6 * c["main"]
        top = fig.add_axes([0.1, 0.52, 0.89, 0.40])
        caliper_strip(top, unit, value, lo, hi, range(c["ndiv"] + 1), DRILL_FS,
                      box=(wlo, whi))
        fig.text(0.0, 0.76, c["unit"], ha="left", va="center", fontsize=DRILL_FS,
                 fontweight="bold")
        bot = fig.add_axes([0.1, 0.04, 0.89, 0.40])
        caliper_strip(bot, unit, value, wlo, whi, range(i0, i1 + 1), DRILL_FS + 1)
        fig.text(0.0, 0.24, "zoom", ha="left", va="center", fontsize=DRILL_FS)
        tag(fig, f"5-CAL-{spec['id']}", where="tl")
        finish(fig, name)
        if unit == "in":
            reading = f"{value:.3f} in."
            notes = ("0.001 in. vernier: main scale 0.025 in. divisions (numbers = tenths, bold = "
                     f"inches), 25 vernier divisions over 0.600 in. Coincident vernier line = {j}"
                     f" -> {value:.3f} = {value - j * 0.001:.3f} + 0.{j:03d}.")
        else:
            reading = f"{value:.2f} mm"
            notes = ("0.05 mm vernier: main scale 1 mm divisions, 20 vernier divisions over 19 "
                     "mm, vernier numbered 0-10 (each number = 0.1 mm). Coincident vernier line "
                     f"= {j} -> {value:.2f} = {value - j * 0.05:.0f} + {j * 0.05:.2f}.")
        record(name, f"vernier caliper scale ({c['unit']}), full scale on top and the dashed "
               "box enlarged below", reading, "n/a", notes)


# ================================================================== steel rule
RULE_U = 1.0                 # drawing units per inch


def rule_strip(ax, lo, hi, fs, show_end=False):
    """Rule seen from above, graduated edge on top, 1/16 in. marks. lo/hi in inches."""
    x0 = 0.0 if show_end else lo
    ax.add_patch(Rectangle((x0, -0.62), hi - x0, 0.62, fc="white", ec="black", lw=1.2,
                           zorder=4))
    for k in range(math.ceil(x0 * 16), math.floor(hi * 16) + 1):
        x = k / 16
        if k % 16 == 0:
            h = 0.36
        elif k % 8 == 0:
            h = 0.27
        elif k % 4 == 0:
            h = 0.2
        elif k % 2 == 0:
            h = 0.14
        else:
            h = 0.09
        ax.plot([x, x], [0, -h], color="black", lw=0.8, zorder=5)
        if k % 16 == 0:
            ax.text(x + 0.025, -0.4, str(k // 16), ha="left", va="top", fontsize=fs + 1,
                    fontweight="bold", zorder=12)


def rule_feature(ax, kind, x1, x2):
    """Feature in plan view, its measured ends lying exactly on the rule's graduated edge."""
    if kind == "face":
        # weld bead crossing the rule: the toes (bead edges) meet the rule edge
        ys = np.linspace(0, 1.05, 40)
        wig = 0.008 * np.sin(ys * 25)
        left = np.column_stack((x1 + wig, ys))
        right = np.column_stack((x2 - wig, ys[::-1]))
        ax.add_patch(Polygon(np.vstack((left, right)), closed=True, fc=WELD_FILL,
                             ec="black", lw=1.2, zorder=2))
        xs = np.linspace(x1 + 0.03, x2 - 0.03, 30)
        mid, half = (x1 + x2) / 2, (x2 - x1) / 2
        for y in np.arange(0.18, 1.0, 0.16):
            ax.plot(xs, y + 0.08 * (1 - ((xs - mid) / half) ** 2), color=DARK, lw=0.6,
                    zorder=3)
        ax.text(x2 + 0.06, 0.75, "weld\nface", ha="left", va="center", fontsize=DRILL_FS)
    elif kind == "segment":
        # intermittent fillet segment along the rule, upright plate beyond it
        ax.add_patch(Rectangle((x1, 0), x2 - x1, 0.45, fc=WELD_FILL, ec="black", lw=1.2,
                               zorder=2))
        for x in np.arange(x1 + 0.08, x2 - 0.04, 0.1):
            ax.plot([x, x + 0.05], [0.04, 0.41], color=DARK, lw=0.6, zorder=3)
        ax.add_patch(Rectangle((x1, 0.45), (x2 - x1) + 0.4, 0.55, fc="white",
                               ec="black", hatch="////", lw=1.0, zorder=1))
    elif kind == "undercut":
        # bead above, toe line just above the rule edge; undercut groove (black) along the toe
        ax.add_patch(Rectangle((x1 - 0.4, 0.12), x2 - x1 + 0.8, 0.75, fc=WELD_FILL, ec="black",
                               lw=1.0, zorder=1))
        ax.add_patch(Rectangle((x1, 0.0), x2 - x1, 0.12, fc="black", ec="black", zorder=3))
        ax.text((x1 + x2) / 2, 0.5, "weld", ha="center", va="center", fontsize=DRILL_FS)
    else:   # crack lying along the weld, ends projected to the rule edge
        ax.add_patch(Rectangle((x1 - 0.7, 0.0), x2 - x1 + 1.4, 0.75, fc=WELD_FILL, ec="black",
                               lw=1.0, zorder=1))
        xs = np.linspace(x1, x2, 80)
        ys = 0.3 + 0.05 * np.sin(np.linspace(0, 23, 80))
        ys[0] = ys[-1] = 0.3
        ax.plot(xs, ys, color="black", lw=2.0, zorder=3)
        for x in (x1, x2):
            ax.plot([x, x], [0.0, 0.3], color="black", lw=0.9, ls=(0, (2, 1.5)), zorder=3)


def rule_drills():
    words = {"face": "fillet weld face width (toe to toe)",
             "crack": "length of a crack in the weld face",
             "undercut": "length of undercut along the toe",
             "segment": "length of an intermittent fillet weld segment"}
    for spec in RULE_DRILLS:
        name = f"ch05-rule-{spec['id']}"
        start, length = spec["start"], spec["length"]
        x1, x2 = float(start), float(start + length)
        show_end = start == 0
        lo = 0.0 if show_end else float(start) - 0.45
        hi = max(x2 + 0.5, lo + 2.3)
        fig = drill_fig()
        ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
        rule_feature(ax, spec["feature"], x1, x2)
        rule_strip(ax, lo, hi, DRILL_FS, show_end=show_end)
        off(ax, (lo - 0.06, hi + 0.06, -0.68, 1.1), equal=False)
        tag(fig, f"5-RULE-{spec['id']}", where="tr")
        finish(fig, name)
        reading = f"{words[spec['feature']]} = {frac(length)} in."
        if show_end:
            how = "left end of the feature is at the end (zero) of the rule"
        else:
            how = (f"left end of the feature sits on the {frac(start)} in. mark: subtract "
                   f"({frac(start + length)} - {frac(start)})")
        ps1 = "n/a"
        if spec["feature"] == "face":
            W = length
            cmax = "1/16" if W <= Fraction(3, 8) else ("1/8" if W <= Fraction(3, 4) else "3/16")
            ps1 = f"6.7: face width W = {frac(W)} in. -> maximum convexity {cmax} in."
        elif spec["feature"] == "crack":
            ps1 = "REJECT - 6.1: no crack of any size (length does not matter)"
        elif spec["feature"] == "undercut":
            ps1 = ("if depth over 1/32 to 1/16 in. and this is all the undercut in 12 in.: "
                   f"{frac(length)} in. > 1 in. -> REJECT (6.4(b)); if depth <= 1/32 in. -> "
                   "ACCEPT (6.4(a))")
        elif spec["feature"] == "segment":
            ok = length >= SEGMENT_SPEC
            ps1 = (f"{'ACCEPT' if ok else 'REJECT'} - 6.13 if the specified segment is "
                   f"{frac(SEGMENT_SPEC)} in. (question must state the spec)")
        record(name, f"6 in. steel rule (1/16 in. graduations, enlarged) laid against a "
               f"{words[spec['feature']]}", reading, ps1, how)


# ================================================================== teaching figures
def _icon_fillet_set(ax):
    for k, ang in enumerate((-30, -15, 0, 15, 30)):
        a = math.radians(90 + ang)
        d = np.array([math.cos(a), math.sin(a)])
        p = np.array([-d[1], d[0]])
        base = np.array([5.0, 1.2])
        w, ln = 0.55, 4.6
        c = [base - p * w / 2, base - p * w / 2 + d * ln, base + p * w / 2 + d * ln,
             base + p * w / 2]
        notch = [c[0], base - p * w / 2 + d * (ln - 0.45), base + d * (ln - 0.45),
                 base + d * ln, c[2], c[3]]
        ax.add_patch(Polygon(notch, closed=True, fc=GAUGE if k % 2 else "white", ec="black",
                             lw=1.0))
    ax.add_patch(Circle((5.0, 1.5), 0.22, fc="white", ec="black", lw=1.0, zorder=5))


def _icon_bridge_cam(ax):
    ax.add_patch(Polygon([(1.2, 2.0), (1.7, 2.0), (1.7, 2.6), (8.3, 2.6), (8.3, 3.6), (1.2, 3.6)],
                         closed=True, fc=GAUGE, ec="black", lw=1.1))
    ax.add_patch(Circle((4.2, 3.1), 1.3, fc="white", ec="black", lw=1.1))
    for d in range(200, 341, 20):
        r = math.radians(d)
        ax.plot([4.2 + 1.05 * math.cos(r), 4.2 + 1.3 * math.cos(r)],
                [3.1 + 1.05 * math.sin(r), 3.1 + 1.3 * math.sin(r)], color="black", lw=0.7)
    ax.plot([4.2, 2.6], [3.1, 1.6], color="black", lw=2.0)
    ax.add_patch(Rectangle((6.6, 1.1), 0.35, 3.8, fc="white", ec="black", lw=1.1))
    for y in np.arange(3.7, 4.8, 0.2):
        ax.plot([6.6, 6.8], [y, y], color="black", lw=0.6)
    ax.add_patch(Circle((4.2, 3.1), 0.15, fc="black"))


def _icon_hilo(ax):
    ax.add_patch(Polygon([(1.0, 3.0), (7.0, 3.0), (7.0, 4.2), (2.4, 4.2), (2.4, 5.4), (1.0, 5.4)],
                         closed=True, fc=GAUGE, ec="black", lw=1.1))
    ax.add_patch(Rectangle((1.3, 1.4), 0.6, 1.6, fc="white", ec="black", lw=1.1))
    for x in np.arange(3.0, 6.8, 0.25):
        ax.plot([x, x], [4.2, 3.9 if round(x * 4) % 2 else 3.75], color="black", lw=0.6)
    ax.add_patch(Polygon([(7.0, 3.2), (9.0, 3.55), (7.0, 3.9)], closed=True, fc="white",
                         ec="black", lw=1.0))


def _icon_caliper(ax):
    ax.add_patch(Rectangle((1.0, 3.6), 8.2, 0.7, fc="white", ec="black", lw=1.1))
    for x in np.arange(3.6, 9.1, 0.2):
        ax.plot([x, x], [4.3, 4.1 if round(x * 5) % 5 else 3.95], color="black", lw=0.5)
    ax.add_patch(Polygon([(1.0, 3.6), (1.0, 1.0), (1.6, 1.0), (2.1, 3.6)], closed=True,
                         fc=GAUGE, ec="black", lw=1.1))
    ax.add_patch(Polygon([(2.4, 3.4), (2.4, 4.5), (3.6, 4.5), (3.6, 3.4), (3.1, 1.0),
                          (2.5, 1.0)], closed=True, fc=GAUGE, ec="black", lw=1.1))
    ax.add_patch(Polygon([(1.2, 4.3), (1.3, 5.4), (1.6, 4.3)], closed=True, fc=GAUGE,
                         ec="black", lw=1.0))
    ax.add_patch(Polygon([(2.6, 4.5), (2.5, 5.4), (2.9, 4.5)], closed=True, fc=GAUGE,
                         ec="black", lw=1.0))
    ax.plot([9.2, 9.8], [3.95, 3.95], color="black", lw=1.6)


def _icon_rule(ax):
    ax.add_patch(Rectangle((0.4, 2.6), 9.2, 1.3, fc="white", ec="black", lw=1.1))
    for k in range(0, 97):
        x = 0.4 + 9.2 * k / 96
        h = 0.55 if k % 16 == 0 else (0.38 if k % 8 == 0 else (0.25 if k % 4 == 0 else 0.15))
        ax.plot([x, x], [3.9, 3.9 - h], color="black", lw=0.45)
        if k % 16 == 0 and 0 < k < 96:
            ax.text(x, 3.05, str(k // 16), ha="center", va="center", fontsize=9)


def _icon_magnifier(ax):
    ax.add_patch(Circle((4.0, 3.9), 1.8, fc="white", ec="black", lw=2.2))
    ax.add_patch(Wedge((4.0, 3.9), 1.3, 110, 160, width=0.18, fc=GAUGE, ec="none"))
    ax.add_patch(Polygon([(5.2, 2.5), (5.6, 2.15), (8.1, 0.7), (7.7, 0.3), (5.0, 2.3)],
                         closed=True, fc=GAUGE, ec="black", lw=1.1))


def _icon_flashlight(ax):
    ax.add_patch(Rectangle((1.2, 2.6), 5.0, 1.3, fc=GAUGE, ec="black", lw=1.1))
    ax.add_patch(Polygon([(6.2, 2.6), (7.6, 2.1), (7.6, 4.4), (6.2, 3.9)], closed=True,
                         fc="white", ec="black", lw=1.1))
    for dy in (-1.0, 0.0, 1.0):
        ax.plot([7.9, 9.4], [3.25 + dy * 0.35, 3.25 + dy * 1.0], color="black", lw=0.8,
                ls=(0, (3, 2)))
    ax.add_patch(Rectangle((3.2, 3.9), 0.7, 0.25, fc="black"))


def _icon_mirror(ax):
    ax.add_patch(Rectangle((0.8, 1.6), 3.6, 0.5, fc=GAUGE, ec="black", lw=1.1))
    ax.plot([4.4, 7.0], [1.85, 3.0], color="black", lw=2.0)
    ax.add_patch(Ellipse((7.9, 3.6), 2.2, 1.6, angle=35, fc="white", ec="black", lw=1.6))
    ax.add_patch(Ellipse((7.9, 3.6), 1.6, 1.0, angle=35, fc="none", ec=GAUGE, lw=1.0))


def toolkit():
    items = [
        (_icon_fillet_set, "fillet gauge set\n(one blade per size)"),
        (_icon_bridge_cam, "bridge cam\n(multi-purpose) gauge"),
        (_icon_hilo, "Hi-Lo gauge\n(pipe fit-up)"),
        (_icon_caliper, "vernier / dial\ncaliper"),
        (_icon_rule, "6 in. steel rule\n(1/16 in. marks)"),
        (_icon_magnifier, "magnifier\n(hand lens)"),
        (_icon_flashlight, "flashlight\n(low-angle light)"),
        (_icon_mirror, "inspection mirror\n(see hidden faces)"),
    ]
    fig, axs = plt.subplots(2, 4, figsize=(6.6, 3.3))
    for ax, (draw, label) in zip(axs.flat, items):
        draw(ax)
        ax.text(5.0, -0.25, label, ha="center", va="top", fontsize=TEACH_FS)
        ax.add_patch(Rectangle((0.0, 0.0), 10.0, 6.0, fill=False, ec="#9a9a9a", lw=0.6))
        off(ax, (-0.1, 10.1, -1.9, 6.1))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01, wspace=0.08, hspace=0.06)
    finish(fig, "ch05-toolkit")
    record("ch05-toolkit", "labeled outlines of the inspector's kit: fillet gauge set, bridge "
           "cam gauge, Hi-Lo gauge, vernier/dial caliper, 6 in. steel rule, magnifier, "
           "flashlight, inspection mirror", "teaching figure", "n/a",
           "Generic outlines, no brand names.")


def fillet_gauge_leg():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.6))
    L = Fraction(5, 16)
    cases = [({"kind": "convex", "legs": (L, L)}, "(a) Legs reach the notch:\nweld is at "
              "least 5/16 in."),
             ({"kind": "convex", "legs": (Fraction(1, 4), Fraction(1, 4))},
              "(b) Gap between toe and notch:\nlegs are short (undersize)")]
    for ax, (spec, cap) in zip(axs, cases):
        fillet_panel(ax, spec, L, float(L), TEACH_FS)
        S = float(L)
        ax.text(1.1 * S, -0.75 * S, cap, ha="center", va="top", fontsize=TEACH_FS)
        ax.set_ylim(-1.6 * S, 3.35 * S)
    S = float(L)
    callout(axs[0], "notch", (0.7 * S, S), (1.6 * S, 2.95 * S))
    callout(axs[0], "convex face", (0.55 * S, 0.62 * S), (-0.55 * S, 2.6 * S), ha="right")
    callout(axs[1], "gap", (0.9 * S, 0.02 * S), (2.55 * S, 0.5 * S), ha="left")
    callout(axs[1], "gap", (0.02 * S, 0.9 * S), (-0.55 * S, 1.9 * S), ha="right")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01, wspace=0.05)
    finish(fig, "ch05-fillet-gauge-leg")
    record("ch05-fillet-gauge-leg", "leg (notch) blade, 5/16 in., on convex fillets: (a) legs "
           "5/16 fit; (b) legs 1/4 leave a 1/16 in. gap at each toe", "teaching figure")


def fillet_gauge_concave():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.6))
    L = Fraction(5, 16)
    need = float(L) / math.sqrt(2)
    cases = [({"kind": "concave", "legs": (Fraction(3, 8),) * 2, "throat": need},
              "(a) Tip touches the face, feet\nseated: throat is big enough"),
             ({"kind": "concave", "legs": (Fraction(3, 8),) * 2, "throat": need - 0.045},
              "(b) Gap at the tip: throat is\ntoo small (reject for 5/16)")]
    S = float(L)
    for ax, (spec, cap) in zip(axs, cases):
        fillet_panel(ax, spec, L, S * 1.2, TEACH_FS)
        ax.text(1.3 * S, -0.75 * S, cap, ha="center", va="top", fontsize=TEACH_FS)
        ax.set_ylim(-1.7 * S, 4.0 * S)
    callout(axs[0], "tip", (S / 2 + 0.01, S / 2 + 0.01), (2.2 * S, 2.0 * S))
    callout(axs[0], "foot", (0.0, 2.9 * S), (1.0 * S, 3.6 * S))
    dim(axs[1], (0.0, 0.0), (S / 2, S / 2))
    callout(axs[1], "gap", (S / 2 - 0.02, S / 2 - 0.02), (2.3 * S, 1.6 * S))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01, wspace=0.05)
    finish(fig, "ch05-fillet-gauge-concave")
    record("ch05-fillet-gauge-concave", "throat (pointed) blade, 5/16 in., on concave fillets: "
           "(a) actual throat = 0.221 in. fits; (b) actual throat 0.176 in. leaves a gap at the "
           "tip", "teaching figure", "n/a",
           "Tip sits at 0.707 x 5/16 = 0.221 in. from the root.")


def bridge_cam_uses():
    fig, axs = plt.subplots(2, 2, figsize=(6.6, 4.8))
    fs = TEACH_FS
    # (1) undercut
    section_undercut(axs[0, 0], 2, fs, labels=True)
    axs[0, 0].set_title("(1) Undercut depth: pointer to the\nbottom of the notch",
                        fontsize=fs, pad=2)
    # (2) reinforcement
    section_reinf(axs[0, 1], 4, fs, labels=True)
    axs[0, 1].set_title("(2) Reinforcement height: feet on the\nplate, pointer on the crown",
                        fontsize=fs, pad=2)
    # (3) fillet throat
    ax = axs[1, 0]
    metal(ax, [(-0.6, -0.6), (4.2, -0.6), (4.2, 0), (-0.6, 0)])
    metal(ax, [(-0.6, 0), (0, 0), (0, 3.6), (-0.6, 3.6)])
    face = fillet_face(1.6, 1.6, -0.18)
    ax.add_patch(Polygon(np.vstack(([0, 0], face)), closed=True, fc=WELD_FILL, ec="black",
                         lw=LINE, zorder=2))
    thr = 1.6 / math.sqrt(2) - 0.18
    tip = thr / math.sqrt(2)
    ax.add_patch(Polygon([(0, 2.4), (0, 3.4), (3.4, 0), (2.4, 0)], closed=True, fc=GAUGE,
                         ec="black", lw=1.2, zorder=4))
    ax.add_patch(Polygon([(tip, tip), (tip + 1.75, tip + 1.6), (tip + 1.6, tip + 1.75)],
                         closed=True, fc="white", ec="black", lw=1.1, zorder=5))
    dim(ax, (0.02, 0.02), (tip, tip))
    callout(ax, "actual\nthroat", (tip / 2, tip / 2), (3.0, 1.0), ha="left")
    ax.text(2.6, 2.6, "body on\nboth plates", fontsize=fs, ha="left", va="bottom")
    ax.set_title("(3) Fillet throat: pointer slid along the\n45° line to the face",
                 fontsize=fs, pad=2)
    off(ax, (-0.7, 4.3, -0.7, 3.8))
    # (4) bevel angle
    ax = axs[1, 1]
    ang = 30
    metal(ax, [(0, 0), (3.0, 0), (3.0 - 1.2 * math.tan(math.radians(ang)), 1.2), (0, 1.2)])
    ax.add_patch(Rectangle((-0.2, 1.2), 2.6, 0.35, fc=GAUGE, ec="black", lw=1.2, zorder=4))
    px, py = 3.0 - 1.2 * math.tan(math.radians(ang)), 1.2
    d = np.array([math.sin(math.radians(ang)), -math.cos(math.radians(ang))])
    ax.add_patch(Polygon([(px, py), (px + 0.1, py + 0.06), (px + 0.1 + 1.8 * d[0],
                          py + 0.06 + 1.8 * d[1]), (px + 1.8 * d[0], py + 1.8 * d[1])],
                         closed=True, fc=GAUGE, ec="black", lw=1.1, zorder=5))
    ax.add_patch(Wedge((px, py), 1.4, -90, -90 + ang, width=0.0, fill=False, ec="black",
                       lw=1.0))
    for k in range(0, 46, 5):
        a = math.radians(-90 + k)
        ax.plot([px + 1.25 * math.cos(a), px + 1.4 * math.cos(a)],
                [py + 1.25 * math.sin(a), py + 1.4 * math.sin(a)], color="black", lw=0.7)
    ax.plot([px, px], [py, py - 1.6], color="black", lw=0.8, ls=(0, (3, 2)))
    ax.text(px + 0.55, py - 1.75, "bevel angle\n(read on the cam scale)", fontsize=fs,
            ha="left", va="top")
    ax.set_title("(4) Bevel angle: body on the plate face,\ncam arm on the bevel", fontsize=fs,
                 pad=2)
    off(ax, (-0.3, 4.8, -1.3, 2.0))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.92, bottom=0.01, wspace=0.08, hspace=0.3)
    finish(fig, "ch05-bridge-cam-uses")
    record("ch05-bridge-cam-uses", "bridge cam gauge used four ways: undercut depth, "
           "reinforcement height, fillet throat, bevel angle (30° drawn)", "teaching figure",
           "n/a", "Generic gauge outline; not a specific brand's layout.")


def hilo_uses():
    fig = plt.figure(figsize=(6.8, 3.5))
    ax = fig.add_axes([0.0, 0.2, 0.33, 0.72])
    section_hilo(ax, 3, TEACH_FS, labels=True)
    win = fig.add_axes([0.34, 0.2, 0.14, 0.72])
    slider_window(win, 3, 0, 8, TEACH_FS, pos_word="finger out")
    fig.text(0.24, 0.14, "(a) Internal misalignment (hi-lo):\nbody on the high wall, finger\n"
             "on the low wall; read the scale", ha="center", va="top", fontsize=TEACH_FS)
    ax2 = fig.add_axes([0.52, 0.2, 0.32, 0.72])
    section_root(ax2, 4, TEACH_FS, labels=True)
    win2 = fig.add_axes([0.86, 0.2, 0.14, 0.72])
    slider_window(win2, 4, 0, TAPER_MAX, TEACH_FS, pos_word="leaf width")
    fig.text(0.76, 0.14, "(b) Root opening: push the tapered\nleaf in until it touches both "
             "root\nfaces; read at the root-face edge", ha="center", va="top", fontsize=TEACH_FS)
    finish(fig, "ch05-hilo-uses")
    record("ch05-hilo-uses", "Hi-Lo gauge: (a) internal misalignment, scale reads 3/32 in.; "
           "(b) root opening, leaf reads 1/8 in.", "teaching figure (a) 3/32 in., (b) 1/8 in.")


def caliper_anatomy():
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    ax.add_patch(Rectangle((0.0, 2.0), 11.0, 1.0, fc="white", ec="black", lw=1.3))
    for k in range(0, 101):
        x = 1.0 + k * 0.1
        if x > 10.8:
            break
        h = 0.45 if k % 10 == 0 else (0.3 if k % 5 == 0 else 0.18)
        ax.plot([x, x], [3.0, 3.0 - h], color="black", lw=0.5)
    ax.add_patch(Polygon([(0.0, 2.0), (0.0, -0.8), (0.75, -0.8), (1.0, 2.0)], closed=True,
                         fc=GAUGE, ec="black", lw=1.3))
    ax.add_patch(Polygon([(0.05, 3.0), (0.2, 4.2), (0.55, 3.0)], closed=True, fc=GAUGE,
                         ec="black", lw=1.1))
    hx = 3.3
    ax.add_patch(Polygon([(hx, 1.6), (hx, 3.45), (hx + 2.6, 3.45), (hx + 2.6, 1.6)],
                         closed=True, fc=GAUGE, ec="black", lw=1.3))
    ax.add_patch(Rectangle((hx + 0.35, 2.35), 1.95, 0.55, fc="white", ec="black", lw=0.9))
    for i in range(11):
        x = hx + 0.45 + i * 0.17
        ax.plot([x, x], [2.9, 2.9 - (0.3 if i % 5 == 0 else 0.18)], color="black", lw=0.5)
    ax.add_patch(Polygon([(hx, 1.6), (hx + 0.25, -0.8), (hx + 1.0, -0.8), (hx + 1.0, 1.6)],
                         closed=True, fc=GAUGE, ec="black", lw=1.3))
    ax.add_patch(Polygon([(hx + 0.05, 3.45), (hx + 0.2, 4.2), (hx + 0.5, 3.45)], closed=True,
                         fc=GAUGE, ec="black", lw=1.1))
    ax.add_patch(Circle((hx + 1.9, 1.35), 0.28, fc="white", ec="black", lw=1.1))
    ax.add_patch(Rectangle((hx + 1.3, 3.45), 0.4, 0.25, fc="white", ec="black", lw=1.0))
    ax.plot([11.0, 12.6], [2.3, 2.3], color="black", lw=2.2)
    callout(ax, "main scale\n(on the beam)", (9.0, 2.75), (10.2, 4.55))
    callout(ax, "vernier scale\n(on the slide)", (hx + 1.3, 2.6), (7.0, 1.25), ha="left")
    callout(ax, "outside jaws (outside sizes)", (0.55, -0.5), (1.6, -1.8))
    callout(ax, "inside jaws", (0.22, 3.9), (-1.3, 4.75))
    callout(ax, "depth rod", (12.3, 2.3), (12.0, 0.9))
    callout(ax, "thumb roller", (hx + 2.15, 1.3), (6.0, 0.15), ha="left")
    callout(ax, "lock screw", (hx + 1.5, 3.7), (5.9, 4.75), ha="left")
    callout(ax, "fixed jaw", (0.4, 1.0), (-1.2, 0.4), ha="right")
    callout(ax, "sliding jaw", (hx + 0.75, -0.1), (5.4, -1.0), ha="left")
    off(ax, (-2.9, 13.0, -2.2, 5.1))
    finish(fig, "ch05-caliper-anatomy")
    record("ch05-caliper-anatomy", "vernier caliper parts: main scale, vernier scale, fixed and "
           "sliding outside jaws, inside jaws, depth rod, thumb roller, lock screw",
           "teaching figure")


RULE_POINTS = [("A", Fraction(3, 16)), ("B", Fraction(9, 16)), ("C", Fraction(15, 16)),
               ("D", Fraction(5, 4)), ("E", Fraction(13, 8)), ("F", Fraction(31, 16))]


def rule_reading():
    fig = plt.figure(figsize=(6.6, 2.6))
    ax = fig.add_axes([0.01, 0.2, 0.98, 0.78])
    rule_strip(ax, 0.0, 2.1, TEACH_FS + 1, show_end=True)
    for lab, x in RULE_POINTS:
        xf = float(x)
        ax.annotate("", xy=(xf, 0.0), xytext=(xf, 0.38),
                    arrowprops={"arrowstyle": "-|>", "lw": 1.0, "color": "black",
                                "fc": "black"})
        ax.text(xf, 0.42, f"{lab}\n{frac(x)}", ha="center", va="bottom", fontsize=TEACH_FS)
    off(ax, (-0.04, 2.14, -0.68, 0.95), equal=False)
    fig.text(0.01, 0.12, "Mark lengths: inch > 1/2 > 1/4 > 1/8 > 1/16. Count 1/16 marks from "
             "the nearest longer mark.", ha="left", va="top", fontsize=TEACH_FS)
    finish(fig, "ch05-rule-reading")
    record("ch05-rule-reading", "steel rule 0-2 in., 1/16 in. marks, enlarged; points A-F",
           "; ".join(f"{a} = {frac(x)} in." for a, x in RULE_POINTS),
           "n/a", "Values are printed in this teaching figure.")


# ================================================================== main
def main():
    toolkit()
    fillet_gauge_leg()
    fillet_gauge_concave()
    bridge_cam_uses()
    hilo_uses()
    caliper_anatomy()
    rule_reading()
    fillet_drills()
    bridge_cam_drills()
    hilo_drills()
    caliper_drills()
    rule_drills()
    ANSWERS_FILE.write_text(json.dumps(ANSWERS, indent=2) + "\n")
    print(f"ok: {len(ANSWERS)} figures, answers -> {ANSWERS_FILE}")


if __name__ == "__main__":
    main()
