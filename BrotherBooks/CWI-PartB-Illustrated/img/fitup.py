"""Chapter 4 — joint preparation and fit-up (teaching figures + measurement drills).

Run from the book folder:  python3 img/fitup.py
Writes images/diagrams/ch04-*.png and images/diagrams/ch04-fitup-answers.json.

Every drill is drawn from the constants below, and the PS-1 verdict in the answers file
is computed from the same constants, so the picture and the key cannot disagree.
Reference values: WPS-01 (Exhibit B-1) single-V groove, 45 deg, 1/4 in. root opening,
0 root face, steel backing 1/4 x 1 in.; PS-1 Section 4.
"""
import math

import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle, Polygon, Rectangle

from measure_kit import (FS, TOOL, finish, frac, new_drill, plate, proj, protractor, rule,
                         weld_poly, write_answers, zig, zig_v)
from style import WELD_FILL, callout, dim, save

# ---- WPS-01 joint and PS-1 Section 4 limits -------------------------------------------
T = 3 / 8                      # plate thickness used for the WPS-01 drawings
WPS_ANGLE = 45.0               # groove angle, degrees
WPS_OPEN = 1 / 4               # root opening
WPS_FACE = 0.0                 # root face
BACK_T, BACK_W = 1 / 4, 1.0    # steel backing bar
TOL_OPEN = TOL_FACE = 1 / 16   # PS-1 4.2
TOL_ANGLE = (-5.0, 10.0)       # PS-1 4.2
OFFSET_PCT, OFFSET_CAP = 0.10, 1 / 8          # PS-1 4.4
GAP_OK, GAP_MAX = 1 / 16, 3 / 16              # PS-1 4.3
CLEAN_ZONE = 1.0                              # PS-1 4.1
EPS = 1e-9

# ---- drill definitions (name -> geometry) --------------------------------------------
ANGLE_DRILLS = {"ch04-fu-01": (20, 20), "ch04-fu-02": (19, 19),
                "ch04-fu-03": (28, 27), "ch04-fu-04": (30, 28)}      # bevel L, bevel R (deg)
OPEN_DRILLS = {"ch04-fu-05": 5 / 16, "ch04-fu-06": 3 / 8,
               "ch04-fu-07": 3 / 16, "ch04-fu-08": 1 / 8}             # root opening (in.)
FACE_DRILLS = {"ch04-fu-09": 1 / 16, "ch04-fu-10": 3 / 32}            # root face (in.)
OFFSET_DRILLS = {"ch04-fu-11": (3 / 8, 1 / 2, 1 / 32), "ch04-fu-12": (3 / 8, 1 / 2, 1 / 16),
                 "ch04-fu-13": (5 / 8, 3 / 4, 1 / 16), "ch04-fu-14": (1.0, 1.25, 1 / 8),
                 "ch04-fu-15": (1.5, 1.5, 1 / 8), "ch04-fu-16": (1.5, 1.5, 5 / 32)}
FILLET_DRILLS = {"ch04-fu-17": (1 / 16, 1 / 4), "ch04-fu-18": (1 / 8, 5 / 16),
                 "ch04-fu-19": (3 / 16, 1 / 4), "ch04-fu-20": (1 / 4, 5 / 16)}  # gap, leg


def _tag(name):
    return "D4-" + name.rsplit("-", 1)[1]


def _tan(deg):
    return math.tan(math.radians(deg))


# ---- verdicts (single source of truth for the answers file) --------------------------
def angle_verdict(total):
    lo, hi = WPS_ANGLE + TOL_ANGLE[0], WPS_ANGLE + TOL_ANGLE[1]
    ok = lo - EPS <= total <= hi + EPS
    edge = " (exactly on the limit)" if min(abs(total - lo), abs(total - hi)) < EPS else ""
    return (f"{'ACCEPT' if ok else 'REJECT'}{edge} — PS-1 4.2 allows {lo:g}° to {hi:g}° "
            f"for the 45° WPS-01 groove")


def limit_verdict(value, nominal, tol, what):
    dev = value - nominal
    ok = abs(dev) <= tol + EPS
    edge = " (exactly on the limit)" if abs(abs(dev) - tol) < EPS else ""
    return (f"{'ACCEPT' if ok else 'REJECT'}{edge} — PS-1 4.2 {what} {frac(nominal)} "
            f"±{frac(tol)} in. = {frac(max(nominal - tol, 0))} to {frac(nominal + tol)} in.")


def offset_limit(t1, t2):
    return min(OFFSET_PCT * min(t1, t2), OFFSET_CAP)


def offset_verdict(t1, t2, off):
    lim = offset_limit(t1, t2)
    pct = OFFSET_PCT * min(t1, t2)
    ok = off <= lim + EPS
    edge = " (exactly on the limit)" if abs(off - lim) < EPS else ""
    which = "10% governs" if pct < OFFSET_CAP - EPS else (
        "1/8 in. governs" if pct > OFFSET_CAP + EPS else "both equal 1/8 in.")
    return (f"{'ACCEPT' if ok else 'REJECT'}{edge} — PS-1 4.4: 10% of {frac(min(t1, t2))} in. "
            f"= {pct:.4g} in.; cap 1/8 in.; {which}; limit {lim:.4g} in.")


def gap_verdict(gap, leg):
    if gap <= GAP_OK + EPS:
        return "ACCEPT, no change — PS-1 4.3 (gap 1/16 in. or less)"
    if gap <= GAP_MAX + EPS:
        edge = " (exactly on the 3/16 in. limit)" if abs(gap - GAP_MAX) < EPS else ""
        return (f"ACCEPT ONLY WITH LARGER WELD{edge} — PS-1 4.3: increase the leg by the gap, "
                f"{frac(leg)} + {frac(gap)} = {frac(leg + gap)} in.")
    return "REJECT the fit-up — PS-1 4.3 (gap over 3/16 in.); correct before welding"


# ---- shared joint drawing ------------------------------------------------------------
def groove_plates(ax, a_l, a_r, opening, face, xe, backing=True, broken=True):
    """WPS-01 style single-V/bevel plates; root at y=0, plate surface at y=T."""
    xl, xr = -opening / 2, opening / 2
    left = [(-xe, 0), (xl, 0), (xl, face), (xl - (T - face) * _tan(a_l), T), (-xe, T)]
    right = [(xr, 0), (xr, face), (xr + (T - face) * _tan(a_r), T), (xe, T), (xe, 0)]
    if broken:
        left = zig_v(-xe, T, 0, 0.03, 2) + left[1:4]
        right = right[:3] + zig_v(xe, T, 0, 0.03, 2)
    plate(ax, left)
    plate(ax, right)
    if backing:
        plate(ax, [(-BACK_W / 2, -BACK_T), (BACK_W / 2, -BACK_T), (BACK_W / 2, 0),
                   (-BACK_W / 2, 0)], hatch="\\\\\\\\")


# ---- drills --------------------------------------------------------------------------
def drill_angle(name, a_l, a_r):
    fig, ax = new_drill()
    xe = 1.6
    groove_plates(ax, a_l, a_r, WPS_OPEN, WPS_FACE, xe)
    tl, tr = _tan(a_l), _tan(a_r)
    yv = WPS_FACE - WPS_OPEN / (tl + tr)
    xv = -WPS_OPEN / 2 + WPS_OPEN * tl / (tl + tr)
    r = max(1.45 * (T - yv), 1.05)
    band = 0.12 * r
    protractor(ax, (xv, yv), r, span=40, band=band)
    for ang, sgn in ((a_l, -1), (a_r, 1)):
        a = math.radians(90 + sgn * -ang)
        ux, uy = math.cos(a), math.sin(a)
        ax.plot([xv, xv + r * ux], [yv, yv + r * uy], color="black", lw=0.8,
                ls=(0, (5, 2)), zorder=9)
        ax.plot([xv + r * ux, xv + (r + band) * ux], [yv + r * uy, yv + (r + band) * uy],
                color="black", lw=0.7, zorder=9)
    ax.plot([xv], [yv], marker="o", ms=3, color="black", zorder=9)
    ax.text(-xe, yv + r + band + 0.15, "WPS-01 groove,\nfit-up (enlarged).\nBevel faces "
            "are\nextended to the\narc scale.", ha="left", va="top", fontsize=FS)
    return finish(fig, ax, (-xe - 0.05, xe + 0.05), (min(yv, -BACK_T) - 0.04,
                  yv + r + band + 0.17), name, _tag(name))


def drill_opening(name, opening):
    fig, ax = new_drill()
    xe = 0.75
    groove_plates(ax, 22.5, 22.5, opening, WPS_FACE, xe)
    y0 = -BACK_T - 0.08
    rule(ax, -opening / 2, y0, 1 / 2, axis="x", side=-1, width=0.1, minor=1 / 16,
         label_step=1 / 8, margin=0.06)
    for x in (-opening / 2, opening / 2):
        proj(ax, (x, 0), (x, y0))
    ax.text(-xe, y0 - 0.02, "WPS-01 groove\nwith backing,\nfit-up (enlarged)",
            ha="left", va="top", fontsize=FS)
    ax.text(0.5, y0 - 0.05, "steel rule, in.", ha="left", va="top", fontsize=FS)
    return finish(fig, ax, (-xe - 0.05, xe + 0.12), (y0 - 0.25, T + 0.04), name, _tag(name))


def drill_face(name, face):
    fig, ax = new_drill()
    xe = 0.62
    bev = 22.5
    pts = [(0, 0), (xe, 0)] + zig_v(xe, 0, T, 0.025, 2)[1:-1] + [(xe, T),
                                                                  ((T - face) * _tan(bev), T),
                                                                  (0, face)]
    plate(ax, pts)
    x0 = -0.16
    rule(ax, x0, 0, 3 / 8, side=-1, width=0.11, minor=1 / 32, label_step=1 / 16,
         title="rule, in.")
    proj(ax, (0, 0), (x0, 0))
    if face > 0:
        proj(ax, (0, face), (x0, face))
    ax.text(xe + 0.08, T * 0.75, "Beveled plate\nfor WPS-01\n(enlarged)", ha="left",
            va="center", fontsize=FS)
    return finish(fig, ax, (-0.62, xe + 0.55), (-0.06, T + 0.1), name, _tag(name))


def drill_offset(name, t1, t2, off):
    fig, ax = new_drill()
    h = 0.2
    left = [(-0.5, 0), (-0.04, 0), (-0.04, h)] + zig(-0.04, -0.5, h, 0.02, 4)[1:]
    right = ([(0.04, off), (0.38, off)] + zig_v(0.38, off, off + h, 0.02, 2)[1:]
             + zig(0.38, 0.04, off + h, 0.02, 3)[1:])
    plate(ax, left)
    plate(ax, right)
    for x, t, y in ((-0.27, t1, h / 2), (0.21, t2, off + h / 2)):
        ax.text(x, y, f"{frac(t)} in.\nplate", ha="center", va="center", fontsize=FS,
                bbox={"fc": "white", "ec": "none", "pad": 1.5})
    x0 = 0.47
    rule(ax, x0, 0, 3 / 16, width=0.08, minor=1 / 32, label_step=1 / 16)
    proj(ax, (-0.04, 0), (x0, 0))
    proj(ax, (0.38, off), (x0, off))
    ax.text(-0.5, h + 0.21, "Butt joint fit-up, end view\n(enlarged, plates broken). Detail\n"
            "requires the lower surfaces in line.", ha="left", va="top", fontsize=FS)
    ax.text(x0 + 0.1, -0.035, "rule, in.", ha="left", va="top", fontsize=FS)
    return finish(fig, ax, (-0.53, 0.8), (-0.1, h + 0.22), name, _tag(name))


def drill_fillet(name, gap, leg):
    fig, ax = new_drill()
    half = 3 / 16
    top = 0.42
    base = [(-0.75, 0), (0.75, 0)] + zig(0.75, -0.75, -0.1, 0.02, 7)
    stem = [(-half, gap), (half, gap), (half, top)] + zig(half, -half, top, 0.02, 2)[1:]
    plate(ax, base)
    plate(ax, stem, hatch="\\\\\\\\")
    x0 = 0.42
    rule(ax, x0, 0, 5 / 16, width=0.08, minor=1 / 32, label_step=1 / 16, margin=0.015)
    proj(ax, (half, gap), (x0, gap))
    ax.text(-0.75, top + 0.02, "T-joint fit-up before\nwelding (enlarged).\nDrawing: "
            f"{frac(leg)} in.\nfillet, both sides.", ha="left", va="top", fontsize=FS)
    ax.text(x0 + 0.04, 5 / 16 + 0.03, "rule, in.", ha="center", va="bottom", fontsize=FS)
    return finish(fig, ax, (-0.78, 0.8), (-0.14, top + 0.04), name, _tag(name))


def drills():
    ans = {}
    for name, (al, ar) in ANGLE_DRILLS.items():
        drill_angle(name, al, ar)
        ans[f"{name}.png"] = {
            "shows": "WPS-01 single-V fit-up with backing; arc scale (1° graduations, 0° = "
                     "vertical) centered where the extended bevel faces meet",
            "reading": f"left bevel {al}°, right bevel {ar}°; groove angle {al + ar}°",
            "ps1": angle_verdict(al + ar),
            "notes": "Groove angle = sum of the two bevel readings. Root opening 1/4 in. and "
                     "root face 0 are drawn at nominal."}
    for name, ro in OPEN_DRILLS.items():
        drill_opening(name, ro)
        ans[f"{name}.png"] = {
            "shows": "WPS-01 single-V fit-up on backing; steel rule (1/16 in. graduations, "
                     "zero at the left root edge) with projection lines from both root edges",
            "reading": f"root opening = {frac(ro)} in.",
            "ps1": limit_verdict(ro, WPS_OPEN, TOL_OPEN, "root opening"),
            "notes": "Bevels drawn at 22.5° each (45° groove), root face 0."}
    for name, rf in FACE_DRILLS.items():
        drill_face(name, rf)
        ans[f"{name}.png"] = {
            "shows": "single beveled plate for WPS-01, rule with 1/32 in. graduations, zero at "
                     "the plate's root-side surface",
            "reading": f"root face = {frac(rf)} in. (plate thickness reads 3/8 in.)",
            "ps1": limit_verdict(rf, WPS_FACE, TOL_FACE, "root face"),
            "notes": "WPS-01 root face is 0, so the tolerance gives 0 to 1/16 in."}
    for name, (t1, t2, off) in OFFSET_DRILLS.items():
        drill_offset(name, t1, t2, off)
        ans[f"{name}.png"] = {
            "shows": f"butt joint fit-up, {frac(t1)} in. and {frac(t2)} in. plates (labeled, "
                     "broken), lower surfaces offset; rule 1/32 in. graduations, zero at the "
                     "lower plate surface",
            "reading": f"offset = {frac(off)} in. ({off:.4g} in.)",
            "ps1": offset_verdict(t1, t2, off),
            "notes": "The figure states that the detail requires the lower surfaces in line, so "
                     "the offset is measured there. Question writers should repeat that."}
    for name, (gap, leg) in FILLET_DRILLS.items():
        drill_fillet(name, gap, leg)
        ans[f"{name}.png"] = {
            "shows": f"T-joint fit-up, {frac(leg)} in. fillet required both sides; rule with "
                     "1/32 in. graduations, zero on the base plate surface",
            "reading": f"root gap = {frac(gap)} in.",
            "ps1": gap_verdict(gap, leg),
            "notes": "Ask for the verdict and/or the required leg size."}
    write_answers(ans, "ch04-fitup-answers.json")


# ---- teaching figures ----------------------------------------------------------------
def _arc(ax, c, r, th1, th2, lw=0.9):
    ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=th1, theta2=th2, lw=lw, color="black", zorder=6))


def _off(ax, xl, yl):
    ax.set_xlim(*xl)
    ax.set_ylim(*yl)
    ax.set_aspect("equal")
    ax.axis("off")


def fig_groove_terms():
    fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.4))
    # (a) generic single-V, with a root face and no backing
    ax = axs[0]
    t, ro, rf, bev = 1.0, 0.22, 0.2, 30
    tb = _tan(bev)
    left = [(-1.6, 0), (-ro / 2, 0), (-ro / 2, rf), (-ro / 2 - (t - rf) * tb, t), (-1.6, t)]
    right = [(ro / 2, 0), (1.6, 0), (1.6, t), (ro / 2 + (t - rf) * tb, t), (ro / 2, rf)]
    plate(ax, left)
    plate(ax, right)
    yv = rf - (ro / 2) / tb
    for s in (-1, 1):
        ax.plot([s * ro / 2, s * (ro / 2 + (t + 0.35 - rf) * tb)], [rf, t + 0.35], color="black",
                lw=0.7, ls=":")
        ax.plot([s * ro / 2, 0], [rf, yv], color="black", lw=0.7, ls=":")
    _arc(ax, (0, yv), t + 0.25 - yv, 90 - bev, 90 + bev)
    ax.text(0, t + 0.42, "groove angle", ha="center", va="bottom", fontsize=9.5)
    xr = ro / 2
    ax.plot([xr, xr], [rf, t + 0.15], color="black", lw=0.7, ls="--")
    _arc(ax, (xr, rf), 0.62, 90 - bev, 90)
    callout(ax, "bevel angle", (xr + 0.18, rf + 0.58), (1.15, 1.45))
    dim(ax, (-ro / 2, -0.18), (ro / 2, -0.18))
    for s in (-1, 1):
        ax.plot([s * ro / 2] * 2, [0, -0.26], color="black", lw=0.6)
    ax.text(0, -0.32, "root opening", ha="center", va="top", fontsize=9.5)
    dim(ax, (-ro / 2 - 0.22, 0), (-ro / 2 - 0.22, rf))
    callout(ax, "root face", (-ro / 2 - 0.22, rf / 2), (-1.15, -0.4))
    ax.text(0, -0.75, "(a) The terms", ha="center", va="top", fontsize=10, fontweight="bold")
    _off(ax, (-1.65, 1.65), (-1.0, 1.75))
    # (b) WPS-01 detail
    ax = axs[1]
    s = 1.0 / T          # draw 3/8 in. plate at the same height as panel (a)
    tb = _tan(WPS_ANGLE / 2)
    xo = WPS_OPEN / 2 * s
    plate(ax, [(-1.6, 0), (-xo, 0), (-xo - 1.0 * tb, 1.0), (-1.6, 1.0)])
    plate(ax, [(xo, 0), (1.6, 0), (1.6, 1.0), (xo + 1.0 * tb, 1.0)])
    bw, bt = BACK_W * s / 2, BACK_T * s
    plate(ax, [(-bw, -bt), (bw, -bt), (bw, 0), (-bw, 0)], hatch="\\\\\\\\")
    yv = -xo / tb
    _arc(ax, (0, yv), 1.25 - yv, 90 - WPS_ANGLE / 2, 90 + WPS_ANGLE / 2)
    for sg in (-1, 1):
        ax.plot([sg * xo, sg * (xo + 1.3 * tb)], [0, 1.3], color="black", lw=0.7, ls=":")
    ax.text(0, 1.33, "45°", ha="center", va="bottom", fontsize=10)
    dim(ax, (-xo, 0.12), (xo, 0.12))
    callout(ax, "root opening\n1/4 in.", (-0.05, 0.12), (-1.1, 1.55))
    callout(ax, "root face 0\n(sharp edge)", (xo, 0.0), (1.1, 1.55))
    callout(ax, "steel backing 1/4 × 1 in.", (bw * 0.5, -bt * 0.7), (0.6, -0.95))
    ax.text(0, -1.2, "(b) WPS-01 joint", ha="center", va="top", fontsize=10,
            fontweight="bold")
    _off(ax, (-1.65, 1.65), (-1.45, 1.85))
    fig.text(0.5, 0.01, "PS-1 4.2 tolerances: root opening ±1/16 in.   root face ±1/16 in.   "
             "groove angle −5° / +10°", ha="center", fontsize=9.5)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(fig, "ch04-groove-terms")


def fig_measuring_angle():
    fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.3))
    # (a) one bevel
    ax = axs[0]
    bev = 22.5
    tb = _tan(bev)
    plate(ax, [(0, 0), (1.6, 0), (1.6, T), (T * tb, T)])
    r = 1.0
    protractor(ax, (0, 0), r, span=40, band=0.11, fs=8.5)
    ax.plot([0, (r + 0.11) * math.sin(math.radians(bev))], [0, (r + 0.11) *
            math.cos(math.radians(bev))], color="black", lw=0.8, ls=(0, (5, 2)))
    ax.plot([0, 0], [0, r], color="black", lw=0.6, ls=":")
    ax.text(0.8, -0.12, "Read the bevel face against the\nscale: 0° is square to the plate.\n"
            "This bevel reads 22.5°.", ha="center", va="top", fontsize=9)
    ax.text(0.8, -0.62, "(a) Bevel angle", ha="center", va="top", fontsize=10,
            fontweight="bold")
    _off(ax, (-0.95, 1.65), (-0.82, 1.35))
    # (b) groove angle = sum of bevels
    ax = axs[1]
    al, ar = 20, 25
    tl, tr = _tan(al), _tan(ar)
    ro = WPS_OPEN
    plate(ax, [(-1.1, 0), (-ro / 2, 0), (-ro / 2 - T * tl, T), (-1.1, T)])
    plate(ax, [(ro / 2, 0), (1.1, 0), (1.1, T), (ro / 2 + T * tr, T)])
    yv = -ro / (tl + tr)
    xv = -ro / 2 + ro * tl / (tl + tr)
    r = 1.45 * (T - yv)
    protractor(ax, (xv, yv), r, span=40, band=0.1, fs=8.5)
    for ang, sg in ((al, -1), (ar, 1)):
        a = math.radians(90 - sg * ang)
        ax.plot([xv, xv + (r + 0.1) * math.cos(a)], [yv, yv + (r + 0.1) * math.sin(a)],
                color="black", lw=0.8, ls=(0, (5, 2)))
    ax.text(0, yv - 0.1, "20° + 25° = 45° groove angle\n(bevels need not be equal)",
            ha="center", va="top", fontsize=9)
    ax.text(0, yv - 0.6, "(b) Groove angle", ha="center", va="top", fontsize=10,
            fontweight="bold")
    _off(ax, (-1.15, 1.15), (yv - 0.82, yv + r + 0.35))
    fig.text(0.5, 0.01, "Shop tools: a bevel protractor, or the angle scale of a bridge cam "
             "gauge, gives the same two readings.", ha="center", fontsize=9)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(fig, "ch04-measuring-angle")


def fig_root_opening_check():
    fig, axs = plt.subplots(1, 2, figsize=(6.5, 3.4))
    tb = _tan(22.5)
    ro = WPS_OPEN
    for ax in axs:
        plate(ax, [(-1.0, 0), (-ro / 2, 0), (-ro / 2 - T * tb, T), (-1.0, T)])
        plate(ax, [(ro / 2, 0), (1.0, 0), (1.0, T), (ro / 2 + T * tb, T)])
    # (a) taper gauge: width grows 1 in. per 2 in. of length (slope 1/4 each side)
    ax = axs[0]
    k = 0.25
    y_top = 0.8
    w_tip = 1 / 8
    y_tip = -(ro - w_tip) / (2 * k)
    gauge = [(-w_tip / 2, y_tip), (w_tip / 2, y_tip), (w_tip / 2 + k * (y_top - y_tip), y_top),
             (-w_tip / 2 - k * (y_top - y_tip), y_top)]
    ax.add_patch(Polygon(gauge, closed=True, fc=TOOL, ec="black", lw=1.0, zorder=7))
    for w in (1 / 8, 3 / 16, 1 / 4, 5 / 16, 3 / 8, 7 / 16):
        y = (w - ro) / (2 * k)
        ax.plot([-w / 2, w / 2], [y, y], color="black", lw=0.7, zorder=8)
        if w >= 1 / 4:
            ax.text(0, y + 0.015, frac(w), fontsize=8, ha="center", va="bottom", zorder=12)
    callout(ax, "gauge stops where its width\nequals the opening: 1/4 in.", (ro / 2, 0.0),
            (0.62, -0.42))
    ax.text(0, -0.82, "(a) Taper gauge", ha="center", va="top", fontsize=10,
            fontweight="bold")
    _off(ax, (-1.05, 1.15), (-1.0, 0.95))
    # (b) gap pins
    ax = axs[1]
    ax.add_patch(Circle((0, ro / 2), ro / 2, fc=TOOL, ec="black", lw=1.0, zorder=7))
    big = 5 / 16
    ax.add_patch(Circle((0, 0.62), big / 2, fc="white", ec="black", lw=1.0, ls="--", zorder=7))
    callout(ax, "1/4 in. pin slides in", (ro / 2, ro / 2), (0.62, -0.35))
    callout(ax, "5/16 in. pin will not", (-big / 2, 0.62), (-0.62, 0.92))
    ax.text(0, -0.82, "(b) Gap pins", ha="center", va="top", fontsize=10,
            fontweight="bold")
    _off(ax, (-1.05, 1.15), (-1.0, 0.95))
    fig.text(0.5, 0.01, "Check the opening at the root, before the backing is tacked.\n"
             "WPS-01: 1/4 in. ±1/16 in. (PS-1 4.2)", ha="center", fontsize=9)
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    save(fig, "ch04-root-opening-check")


def fig_plate_misalignment():
    fig = plt.figure(figsize=(6.8, 3.6))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.1, 1])
    # (a) equal plates, (b) unequal plates with lower surfaces in line
    for i, (t1, t2, lab) in enumerate(((1 / 2, 1 / 2, "(a) Equal plates"),
                                       (3 / 8, 1 / 2, "(b) Unequal plates: lower\n"
                                        "surfaces meant to be in line"))):
        ax = fig.add_subplot(gs[i, 0])
        off = 0.1
        plate(ax, [(-1.0, 0), (-0.03, 0), (-0.03, t1), (-1.0, t1)])
        plate(ax, [(0.03, off), (1.0, off), (1.0, off + t2), (0.03, off + t2)])
        ax.plot([-0.03, 0.4], [0, 0], color="black", lw=0.6, ls="--")
        dim(ax, (0.3, 0), (0.3, off))
        callout(ax, "offset", (0.3, off / 2), (1.3, 0.0), ha="left")
        ax.text(-1.0, 0.68, lab, ha="left", va="bottom", fontsize=9.5, fontweight="bold")
        _off(ax, (-1.05, 1.9), (-0.15, 1.0))
    ax = fig.add_subplot(gs[:, 1])
    ax.axis("off")
    rows = [("Thinner part", "10%", "Limit")]
    for t in (1 / 4, 3 / 8, 1 / 2, 5 / 8, 1.0, 1.25, 1.5):
        rows.append((f"{frac(t)} in.", f"{0.1 * t:.4g}", f"{offset_limit(t, t):.4g} in."))
    ax.text(0.5, 1.0, "PS-1 4.4: 10% of the thinner part\nor 1/8 in., whichever is smaller",
            ha="center", va="top", fontsize=9.5, transform=ax.transAxes)
    for j, row in enumerate(rows):
        y = 0.8 - j * 0.085
        for x, cell in zip((0.12, 0.5, 0.86), row):
            ax.text(x, y, cell, ha="center", va="center", fontsize=9,
                    fontweight="bold" if j == 0 else "normal", transform=ax.transAxes)
    ax.text(0.5, 0.02, "1-1/4 in. and thicker: 1/8 in. governs", ha="center", va="bottom",
            fontsize=9, transform=ax.transAxes)
    fig.tight_layout()
    save(fig, "ch04-plate-misalignment")


def fig_fillet_gap():
    fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.4), gridspec_kw={"width_ratios": [1, 1.2]})
    ax = axs[0]
    g, leg, half = 0.1, 0.42, 0.14
    plate(ax, [(-1.0, -0.25), (1.0, -0.25), (1.0, 0), (-1.0, 0)])
    plate(ax, [(-half, g), (half, g), (half, 1.1), (-half, 1.1)], hatch="\\\\\\\\")
    big = leg + g
    weld_poly(ax, [(half, 0), (half + big, 0), (half, big)])
    ax.plot([half, half + leg], [leg, 0], color="black", lw=0.9, ls="--", zorder=6)
    dim(ax, (-half - 0.12, 0), (-half - 0.12, g))
    ax.text(-half - 0.18, g / 2, "gap", ha="right", va="center", fontsize=9)
    dim(ax, (half, -0.4), (half + big, -0.4))
    ax.text(half + big / 2, -0.47, "leg = nominal + gap", ha="center", va="top", fontsize=9)
    callout(ax, "nominal fillet\n(dashed)", (half + leg / 2, leg / 2), (-0.55, 0.75))
    _off(ax, (-1.05, 1.05), (-0.75, 1.15))
    ax = axs[1]
    scale = 8.0                                   # drawing units per inch of gap
    zones = [(0, GAP_OK, "#ffffff", "OK,\nno\nchange"),
             (GAP_OK, GAP_MAX, "#d4d4d4", "OK only if\nthe leg is\nincreased\nby the gap"),
             (GAP_MAX, 0.3, "#7a7a7a", "REJECT:\nfix the\nfit-up")]
    for a, b, fc, txt in zones:
        ax.add_patch(Rectangle((a * scale, 0), (b - a) * scale, 0.5, fc=fc, ec="black",
                               lw=1.0))
        ax.text((a + b) / 2 * scale, -0.12, txt, ha="center", va="top", fontsize=8.5,
                linespacing=1.1)
    for v in (0, 1 / 16, 1 / 8, 3 / 16, 1 / 4):
        ax.plot([v * scale] * 2, [0.5, 0.62], color="black", lw=0.8)
        ax.text(v * scale, 0.68, frac(v), ha="center", va="bottom", fontsize=9)
    ax.text(0.3 * scale / 2, 1.05, "Root gap, in. (PS-1 4.3)", ha="center", va="bottom",
            fontsize=9.5)
    _off(ax, (-0.3, 0.3 * scale + 0.3), (-1.1, 1.4))
    fig.text(0.5, 0.01, "Example: 5/16 in. fillet with a 1/8 in. gap → weld a 7/16 in. leg.",
             ha="center", fontsize=9.5)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(fig, "ch04-fillet-gap")


def fig_cleanliness_zone():
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    tb = _tan(22.5)
    ro, t = WPS_OPEN, T * 2         # drawn twice as thick so the faces read clearly
    edge = ro / 2 + t * tb
    xe = edge + CLEAN_ZONE + 0.6
    plate(ax, [(-xe, 0), (-ro / 2, 0), (-edge, t), (-xe, t)])
    plate(ax, [(ro / 2, 0), (xe, 0), (xe, t), (edge, t)])
    band = 0.05
    for s in (-1, 1):
        ax.add_patch(Rectangle((min(s * edge, s * (edge + CLEAN_ZONE)), t),
                               CLEAN_ZONE, band, fc=WELD_FILL, ec="none", zorder=4))
        ax.add_patch(Rectangle((min(s * ro / 2, s * (ro / 2 + CLEAN_ZONE)), -band),
                               CLEAN_ZONE, band, fc=WELD_FILL, ec="none", zorder=4))
        ax.plot([s * ro / 2, s * edge], [0, t], color=WELD_FILL, lw=5, zorder=4,
                solid_capstyle="butt")
    dim(ax, (edge, t + 0.2), (edge + CLEAN_ZONE, t + 0.2))
    ax.text(edge + CLEAN_ZONE / 2, t + 0.3, "1 in.", ha="center", va="bottom", fontsize=9.5)
    dim(ax, (ro / 2, -0.2), (ro / 2 + CLEAN_ZONE, -0.2))
    ax.text(ro / 2 + CLEAN_ZONE / 2, -0.27, "1 in.", ha="center", va="top", fontsize=9.5)
    callout(ax, "fusion face:\nclean all over", (-edge / 2 - 0.05, t / 2), (-0.9, t + 0.4))
    for x in (-(edge + CLEAN_ZONE + 0.3), edge + CLEAN_ZONE + 0.35):
        for dx in (-0.08, 0.0, 0.09):
            ax.plot([x + dx], [t + 0.03], marker="x", color="black", ms=4)
    callout(ax, "scale or paint out here\nis outside the zone", (edge + CLEAN_ZONE + 0.35,
            t + 0.05), (edge + CLEAN_ZONE + 0.45, -0.4))
    ax.text(0, -0.55, "Gray band = PS-1 4.1 zone: no scale, rust, paint, oil or moisture\n"
            "within 1 in. of the weld (both faces, both plates).", ha="center", va="top",
            fontsize=9.5)
    _off(ax, (-xe - 0.05, xe + 0.05), (-0.95, t + 0.6))
    fig.tight_layout()
    save(fig, "ch04-cleanliness-zone")


def teaching():
    fig_groove_terms()
    fig_measuring_angle()
    fig_root_opening_check()
    fig_plate_misalignment()
    fig_fillet_gap()
    fig_cleanliness_zone()


if __name__ == "__main__":
    teaching()
    drills()
    print("ok")
