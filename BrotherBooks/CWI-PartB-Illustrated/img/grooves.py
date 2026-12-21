"""Chapter 7 — groove welds and pipe replicas (teaching figures + measurement drills).

Run from the book folder:  python3 img/grooves.py
Writes images/diagrams/ch07-*.png and images/diagrams/ch07-grooves-answers.json.

Every drill is drawn from the constants below, and the PS-1 verdict in the answers file is
computed from the same constants. Limits: PS-1 4.5, 6.5(a), 6.8 and 6.9.
"""
import math

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

from measure_kit import (FS, TOOL, finish, frac, new_drill, plate, proj, rule, weld_poly,
                         write_answers, zig_v)
from style import LINE, WELD_FILL, callout, dim, save

# ---- geometry and PS-1 limits ------------------------------------------------------------
T = 3 / 8                  # plate thickness / pipe wall used in every drill
BEVEL = 30.0               # bevel angle of each member (60 deg groove)
RF = 1 / 16                # root face
GAP = 1 / 8                # root opening
TOE_EXT = 0.035            # face and root beads spread this far past the groove edge
CAP_MAX = 1 / 8            # PS-1 6.8 face reinforcement
ROOT_MAX = 1 / 8           # PS-1 6.9(a)
CONC_MAX = 1 / 16          # PS-1 6.9(b)
HILO_MAX = 1 / 16          # PS-1 4.5
EPS = 1e-9
DEFAULT_ROOT = 1 / 32      # small root bead drawn on plate drills (not measured)
DEFAULT_CAP = 1 / 16       # cap drawn on pipe-root drills (not measured)

# face reinforcement (+) or underfill (-), inches
REINF_DRILLS = {"ch07-gr-01": 3 / 32, "ch07-gr-02": 1 / 8, "ch07-gr-03": 5 / 32,
                "ch07-gr-04": 3 / 16, "ch07-gr-05": -1 / 32, "ch07-gr-06": 0.0}
ROOT_DRILLS = {"ch07-gr-07": 3 / 32, "ch07-gr-08": 1 / 8, "ch07-gr-09": 3 / 16}
# (root concavity, cap reinforcement)
CONC_DRILLS = {"ch07-gr-10": (1 / 32, 1 / 16), "ch07-gr-11": (1 / 16, 3 / 32),
               "ch07-gr-12": (3 / 32, 1 / 8), "ch07-gr-13": (1 / 16, 1 / 32)}
HILO_DRILLS = {"ch07-gr-14": 1 / 32, "ch07-gr-15": 1 / 16, "ch07-gr-16": 3 / 32,
               "ch07-gr-17": 1 / 8}
# pores on a groove weld face: (x, y, diameter)
PORE_DRILLS = {"ch07-gr-18": [(-0.35, 0.02, 1 / 16)],
               "ch07-gr-19": [(-0.6, -0.05, 1 / 64), (0.15, 0.06, 1 / 64),
                              (0.55, -0.02, 1 / 64)]}
IJP_DRILL = "ch07-gr-20"


def _tag(name):
    return "D7-" + name.rsplit("-", 1)[1]


def _half(y):
    """Half-width of the groove at height y (root at y=0, surface at y=T)."""
    return GAP / 2 + max(0.0, y - RF) * math.tan(math.radians(BEVEL))


W_TOP = _half(T)


# ---- verdicts ------------------------------------------------------------------------------
def _edge(v, lim):
    return " (exactly on the limit)" if abs(v - lim) < EPS else ""


def face_verdict(h):
    if h < -EPS:
        return "REJECT — PS-1 6.8: underfill (face below the base metal surface) is not acceptable"
    ok = h <= CAP_MAX + EPS
    return (f"{'ACCEPT' if ok else 'REJECT'}{_edge(h, CAP_MAX)} — PS-1 6.8: face reinforcement "
            "flush to 1/8 in.")


def root_verdict(p):
    ok = p <= ROOT_MAX + EPS
    return (f"{'ACCEPT' if ok else 'REJECT'}{_edge(p, ROOT_MAX)} — PS-1 6.9(a): root "
            "reinforcement no more than 1/8 in.")


def conc_verdict(c, cap):
    total = T + cap - c
    if c > CONC_MAX + EPS:
        return (f"REJECT — PS-1 6.9(b): concavity {frac(c)} in. is deeper than 1/16 in. "
                f"(a weld thickness of {frac(total)} in. does not save it)")
    if total < T - EPS:
        return (f"REJECT — PS-1 6.9(b): concavity {frac(c)} in. is within 1/16 in., but the weld "
                f"thickness {frac(total)} in. is less than the {frac(T)} in. wall")
    return (f"ACCEPT{_edge(c, CONC_MAX)} — PS-1 6.9(b): concavity {frac(c)} in. ≤ 1/16 in. "
            f"and weld thickness {frac(total)} in. ≥ {frac(T)} in. wall")


def hilo_verdict(o):
    ok = o <= HILO_MAX + EPS
    return (f"{'ACCEPT' if ok else 'REJECT'}{_edge(o, HILO_MAX)} — PS-1 4.5: inside-surface "
            "offset at the root no more than 1/16 in.")


# ---- shared drawing ------------------------------------------------------------------------
def _profile(x0, x1, base, height, n=60):
    """Parabolic bead profile from x0 to x1 on level `base`, peak `height` at the centre."""
    xs = np.linspace(x0, x1, n)
    c, hw = (x0 + x1) / 2, (x1 - x0) / 2
    return [(x, base + height * (1 - ((x - c) / hw) ** 2)) for x in xs]


def groove_weld(ax, cap, root, xe, *, concave=0.0, root_unfused=False):
    """Butt joint in section (root at y=0) with a complete groove weld.

    cap     : face reinforcement (+) or underfill (-) at the centre
    root    : root reinforcement below y=0
    concave : root concavity (suck-back) above y=0, used instead of root
    root_unfused : weld stops above the root faces (incomplete joint penetration)
    """
    left = zig_v(-xe, T, 0, 0.025, 2) + [(-GAP / 2, 0), (-GAP / 2, RF), (-W_TOP, T)]
    right = [(GAP / 2, 0)] + zig_v(xe, 0, T, 0.025, 2) + [(W_TOP, T), (GAP / 2, RF)]
    plate(ax, left)
    plate(ax, right)
    wf = W_TOP + TOE_EXT
    face = _profile(wf, -wf, T, cap)
    if root_unfused:
        y_b = RF + 0.012
        weld_poly(ax, [(-_half(y_b), y_b), (_half(y_b), y_b), (W_TOP, T)] + face
                  + [(-W_TOP, T)])
        return
    if concave > 0:
        bottom = _profile(-GAP / 2, GAP / 2, 0, concave)
    else:
        wr = GAP / 2 + TOE_EXT
        bottom = _profile(-wr, wr, 0, -root)
    weld_poly(ax, bottom + [(GAP / 2, 0), (GAP / 2, RF), (W_TOP, T)] + face
              + [(-W_TOP, T), (-GAP / 2, RF), (-GAP / 2, 0)])


def hilo_fitup(ax, off, xe):
    """Pipe fit-up in section, right member raised by `off` at the ID."""
    left = zig_v(-xe, T, 0, 0.025, 2) + [(-GAP / 2, 0), (-GAP / 2, RF), (-W_TOP, T)]
    right = ([(GAP / 2, off)] + zig_v(xe, off, off + T, 0.025, 2)
             + [(W_TOP, off + T), (GAP / 2, off + RF)])
    plate(ax, left)
    plate(ax, right)


# ---- drills --------------------------------------------------------------------------------
def drill_face(name, h):
    fig, ax = new_drill()
    xe = 0.62
    groove_weld(ax, h, DEFAULT_ROOT, xe)
    x0 = xe + 0.08
    if h < 0:
        rule(ax, x0, T, 1 / 8, direction=-1, width=0.08, minor=1 / 32, label_step=1 / 16)
    else:
        rule(ax, x0, T, 1 / 4, width=0.08, minor=1 / 32, label_step=1 / 16)
    proj(ax, (0, T + h), (x0, T + h))
    ax.text(-xe, T + 0.3, "Plate groove weld,\nsection (enlarged).\nPlates 3/8 in.",
            ha="left", va="top", fontsize=FS)
    ax.text(x0 - 0.03, T + (0.06 if h < 0 else 0.25), "rule, in.", ha="right", va="center", fontsize=FS)
    return finish(fig, ax, (-xe - 0.04, x0 + 0.33), (-0.07, T + 0.31), name, _tag(name))


def drill_root(name, p):
    fig, ax = new_drill()
    xe = 0.62
    groove_weld(ax, DEFAULT_CAP, p, xe)
    x0 = xe + 0.08
    rule(ax, x0, 0, 1 / 4, direction=-1, width=0.08, minor=1 / 32, label_step=1 / 16)
    proj(ax, (xe, 0), (x0, 0))
    proj(ax, (0, -p), (x0, -p))
    ax.text(-xe, -0.03, "Pipe groove weld,\nsection (enlarged).\nWall 3/8 in.\nID at the bottom.",
            ha="left", va="top", fontsize=FS)
    return finish(fig, ax, (-xe - 0.04, x0 + 0.33), (-0.32, T + 0.1), name, _tag(name))


def drill_conc(name, c, cap):
    fig, ax = new_drill()
    xe = 0.62
    groove_weld(ax, cap, 0, xe, concave=c)
    x0 = xe + 0.08
    rule(ax, x0, 0, 1 / 2, width=0.08, minor=1 / 32, label_step=1 / 16, margin=0.02)
    proj(ax, (xe, 0), (x0, 0))
    proj(ax, (0, c), (x0, c))
    proj(ax, (0, T + cap), (x0, T + cap))
    ax.text(-xe, -0.03, "Pipe groove weld, longitudinal\nsection (enlarged). Wall 3/8 in.\nInside surface (ID) at the bottom.", ha="left", va="top", fontsize=FS)
    return finish(fig, ax, (-xe - 0.04, x0 + 0.33), (-0.27, 0.54), name, _tag(name))


def drill_hilo(name, off):
    fig, ax = new_drill()
    xe = 0.6
    hilo_fitup(ax, off, xe)
    x0 = xe + 0.08
    rule(ax, x0, 0, 3 / 16, width=0.08, minor=1 / 32, label_step=1 / 16)
    proj(ax, (-GAP / 2, 0), (x0, 0))
    proj(ax, (xe, off), (x0, off))
    ax.text(-xe, T + 0.3, "Pipe joint fit-up, longitudinal\nsection (enlarged). Wall 3/8 in.;\n"
            "inside surface (ID) at the bottom.", ha="left", va="top", fontsize=FS)
    ax.text(x0 + 0.1, 3 / 16 + 0.06, "rule, in.", ha="left", va="center", fontsize=FS)
    return finish(fig, ax, (-xe - 0.04, x0 + 0.33), (-0.08, T + 0.31), name, _tag(name))


def _face_view(ax, half_len, wf):
    """Plan view of a groove weld face: bead between y=-wf and y=+wf."""
    ax.add_patch(Rectangle((-half_len, -wf - 0.3), 2 * half_len, 2 * wf + 0.6, fc="white",
                           ec="black", lw=LINE))
    ax.add_patch(Rectangle((-half_len, -wf), 2 * half_len, 2 * wf, fc=WELD_FILL, ec="black",
                           lw=LINE))
    ys = np.linspace(-wf, wf, 30)
    for xc in np.arange(-half_len + 0.1, half_len, 0.09):
        ax.plot(xc - 0.07 * (1 - (ys / wf) ** 2), ys, color="#555555", lw=0.6)


def drill_pores(name, pores):
    fig, ax = new_drill()
    hl, wf = 1.4, 0.25
    _face_view(ax, hl, wf)
    for x, y, d in pores:
        ax.add_patch(Circle((x, y), d / 2, fc="white", ec="black", lw=0.8, zorder=6))
    y0 = -wf - 0.34
    rule(ax, -0.5, y0, 1 / 2, axis="x", side=-1, width=0.07, minor=1 / 16, label_step=1 / 4)
    ax.text(-hl, wf + 0.33, "Plate groove weld, face view (enlarged),\ncleaned for visual "
            "inspection.", ha="left", va="bottom", fontsize=FS)
    ax.text(0.12, y0 - 0.035, "rule, in.", ha="left", va="center", fontsize=FS)
    return finish(fig, ax, (-hl - 0.03, hl + 0.03), (y0 - 0.2, wf + 0.55), name, _tag(name))


def drill_ijp(name):
    fig, ax = new_drill()
    xe = 0.62
    groove_weld(ax, DEFAULT_CAP, 0, xe, root_unfused=True)
    ax.text(-xe, -0.03, "Pipe groove weld, longitudinal\nsection (enlarged). Wall 3/8 in.\nInside surface (ID) at the bottom.", ha="left", va="top", fontsize=FS)
    return finish(fig, ax, (-xe - 0.04, xe + 0.4), (-0.3, T + 0.1), name, _tag(name))


def drills():
    ans = {}
    for name, h in REINF_DRILLS.items():
        drill_face(name, h)
        if h < 0:
            reading = f"weld face {frac(-h)} in. BELOW the plate surface (underfill)"
            shows = ("plate groove weld, face dished below the plate surface; rule reading "
                     "downward from the plate surface (1/32 in. graduations)")
        else:
            reading = (f"face reinforcement = {frac(h)} in." if h > 0 else
                       "face flush with the plate surface (reinforcement 0)")
            shows = ("plate groove weld in section; rule with 1/32 in. graduations, zero at "
                     "the plate surface")
        ans[f"{name}.png"] = {"shows": shows, "reading": reading, "ps1": face_verdict(h),
                              "notes": "3/8 in. plates, 60° groove. The small root bead is not "
                                       "part of the question."}
    for name, p in ROOT_DRILLS.items():
        drill_root(name, p)
        ans[f"{name}.png"] = {
            "shows": "pipe groove weld, longitudinal section, ID at the bottom; rule reading "
                     "downward from the ID surface (1/32 in. graduations)",
            "reading": f"root reinforcement = {frac(p)} in.",
            "ps1": root_verdict(p),
            "notes": f"Cap drawn at {frac(DEFAULT_CAP)} in. (not measured)."}
    for name, (c, cap) in CONC_DRILLS.items():
        drill_conc(name, c, cap)
        total = T + cap - c
        ans[f"{name}.png"] = {
            "shows": "pipe groove weld with root concavity (suck-back); rule zero at the ID, "
                     "projection lines from the top of the concavity and the top of the cap",
            "reading": f"concavity = {frac(c)} in.; top of cap reads {frac(T + cap)} in.; weld "
                       f"thickness = {frac(T + cap)} − {frac(c)} = {frac(total)} in.; wall "
                       f"{frac(T)} in. (labeled, and also the plate-surface reading)",
            "ps1": conc_verdict(c, cap),
            "notes": "Weld thickness = cap-top reading minus concavity reading."}
    for name, o in HILO_DRILLS.items():
        drill_hilo(name, o)
        ans[f"{name}.png"] = {
            "shows": "pipe fit-up, longitudinal section, ID at the bottom, right member high; "
                     "rule 1/32 in. graduations, zero at the lower ID surface",
            "reading": f"Hi-Lo (ID offset) = {frac(o)} in.",
            "ps1": hilo_verdict(o),
            "notes": "Equal walls, so the OD shows the same offset."}
    for name, pores in PORE_DRILLS.items():
        drill_pores(name, pores)
        sizes = ", ".join(f"{frac(d, 64)} in." for _, _, d in pores)
        ans[f"{name}.png"] = {
            "shows": f"groove weld face view with {len(pores)} surface pore(s), drawn "
                     f"diameter(s) {sizes}",
            "reading": f"{len(pores)} visible pore(s)",
            "ps1": "REJECT — PS-1 6.5(a): no visible porosity is acceptable in a groove weld "
                   "(size does not matter)",
            "notes": "Trap: the fillet-weld 1/32 in. counting rule of 6.5(b) does not apply to "
                     "groove welds. Rule (1/16 in.) only shows scale."}
    drill_ijp(IJP_DRILL)
    ans[f"{IJP_DRILL}.png"] = {
        "shows": "pipe groove weld, longitudinal section: the root faces are still visible as "
                 "an open, unfused notch at the ID",
        "reading": "incomplete joint penetration at the root (no rule needed)",
        "ps1": "REJECT — PS-1 6.9(c): incomplete joint penetration at the root is not acceptable",
        "notes": "Contrast with root concavity, where the root is fused but dished."}
    write_answers(ans, "ch07-grooves-answers.json")


# ---- teaching figures ----------------------------------------------------------------------
def _off(ax, xl, yl):
    ax.set_xlim(*xl)
    ax.set_ylim(*yl)
    ax.set_aspect("equal")
    ax.axis("off")


def fig_groove_anatomy():
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    xe = 0.75
    groove_weld(ax, 3 / 32, 1 / 16, xe)
    wf, wr = W_TOP + TOE_EXT, GAP / 2 + TOE_EXT
    callout(ax, "weld face", (-0.08, T + 0.085), (-0.45, T + 0.3))
    callout(ax, "face reinforcement", (0.0, T + 0.045), (0.45, T + 0.3))
    callout(ax, "toe", (wf, T), (0.75, T + 0.14))
    callout(ax, "toe", (-wf, T), (-0.75, T + 0.14))
    callout(ax, "fusion line", ((_half(T / 2 + 0.05)), T / 2 + 0.05), (0.95, T / 2 + 0.08),
            ha="left")
    callout(ax, "root (root surface)", (-0.03, -0.06), (-0.55, -0.22))
    callout(ax, "root reinforcement", (0.02, -0.03), (0.45, -0.22))
    callout(ax, "root toe", (wr, 0), (0.95, -0.06), ha="left")
    ax.text(-xe + 0.05, T / 2, "base\nmetal", ha="left", va="center", fontsize=9.5,
            bbox={"fc": "white", "ec": "none", "pad": 1})
    ax.text(0, T * 0.55, "weld\nmetal", ha="center", va="center", fontsize=9)
    _off(ax, (-xe - 0.05, 1.45), (-0.3, T + 0.38))
    fig.tight_layout()
    save(fig, "ch07-groove-anatomy")


def _gauge(ax, x0, x1, y_feet, pointer_x, tip_y, reading):
    """Bridge-type weld gauge: bar on two feet, sliding pointer."""
    bar_y = y_feet + 0.16
    ax.add_patch(Rectangle((x0, bar_y), x1 - x0, 0.05, fc=TOOL, ec="black", lw=1.0, zorder=7))
    for x in (x0, x1 - 0.04):
        ax.add_patch(Rectangle((x, y_feet), 0.04, 0.16, fc=TOOL, ec="black", lw=1.0, zorder=7))
    ax.add_patch(Rectangle((pointer_x - 0.012, tip_y), 0.024, bar_y + 0.18 - tip_y, fc="white",
                           ec="black", lw=1.0, zorder=8))
    ax.text(pointer_x + 0.03, bar_y + 0.13, f"pointer scale\nreads {reading}", fontsize=9,
            va="bottom", zorder=12)


def fig_reinforcement_measure():
    fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.1), gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axs[0]
    h = 3 / 32
    groove_weld(ax, h, DEFAULT_ROOT, 0.65)
    _gauge(ax, -0.6, 0.6, T, 0.0, T + h, "3/32 in.")
    dim(ax, (0.3, T), (0.3, T + h))
    ax.text(0.34, T + h / 2, "h", fontsize=9.5, va="center")
    ax.text(0, -0.1, "(a) Feet on the plate, pointer on the\nhighest point of the crown",
            ha="center", va="top", fontsize=9.5)
    _off(ax, (-0.7, 0.7), (-0.35, T + 0.62))
    ax = axs[1]
    rows = [(0.0, "flush: OK"), (1 / 8, "1/8 in.: OK\n(maximum)"),
            (3 / 16, "over 1/8 in.:\nREJECT")]
    for i, (hh, lab) in enumerate(rows):
        y = -i * 0.36
        plate(ax, [(-0.5, y - 0.12), (0.5, y - 0.12), (0.5, y), (-0.5, y)])
        weld_poly(ax, [(0.22, y - 0.12), (0.22, y)] + _profile(0.22, -0.22, y, hh)
                  + [(-0.22, y - 0.12)])
        ax.text(0.58, y - 0.02, lab, va="center", fontsize=9)
    ax.text(0.35, -0.98, "(b) PS-1 6.8: flush to 1/8 in.,\nblending smoothly; no underfill",
            ha="center", va="top", fontsize=9.5)
    _off(ax, (-0.55, 1.3), (-1.25, 0.3))
    fig.tight_layout()
    save(fig, "ch07-reinforcement-measure")


def fig_underfill():
    fig, axs = plt.subplots(1, 2, figsize=(6.8, 2.9))
    ax = axs[0]
    groove_weld(ax, -1 / 16, DEFAULT_ROOT, 0.65)
    ax.add_patch(Rectangle((-0.55, T), 1.1, 0.04, fc=TOOL, ec="black", lw=1.0, zorder=7))
    ax.text(0, T + 0.06, "straightedge", ha="center", va="bottom", fontsize=9)
    callout(ax, "gap under the straightedge =\nunderfill (face below surface)", (0.0, T - 0.03),
            (0.0, -0.27))
    ax.text(0, -0.47, "(a) Underfill: REJECT (PS-1 6.8)", ha="center", va="top", fontsize=9.5,
            fontweight="bold")
    _off(ax, (-0.7, 0.7), (-0.6, T + 0.18))
    ax = axs[1]
    groove_weld(ax, 1 / 16, DEFAULT_ROOT, 0.65)
    wf = W_TOP + TOE_EXT
    ax.add_patch(Polygon([(wf - 0.005, T), (wf + 0.07, T), (wf + 0.03, T - 0.045)],
                         closed=True, fc="white", ec="black", lw=1.0, zorder=6))
    callout(ax, "undercut: notch in the BASE\nmetal at the toe (PS-1 6.4)", (wf + 0.03, T - 0.03),
            (0.1, -0.27))
    ax.text(0, -0.47, "(b) Compare: undercut", ha="center", va="top", fontsize=9.5,
            fontweight="bold")
    _off(ax, (-0.7, 0.7), (-0.6, T + 0.18))
    fig.tight_layout()
    save(fig, "ch07-underfill")


def fig_pipe_root():
    fig, axs = plt.subplots(1, 3, figsize=(6.9, 2.8))
    specs = [("(a) Root reinforcement\n≤ 1/8 in.", {"root": 3 / 32}),
             ("(b) Root concavity ≤ 1/16 in.\nAND weld thickness ≥ wall",
              {"root": 0, "concave": 1 / 16}),
             ("(c) Incomplete joint\npenetration: REJECT", {"root": 0, "root_unfused": True})]
    for ax, (lab, kw) in zip(axs, specs):
        groove_weld(ax, 3 / 32, kw.pop("root"), 0.42, **kw)
        ax.text(0, -0.19, lab, ha="center", va="top", fontsize=9)
        ax.text(-0.42, -0.02, "ID", ha="left", va="top", fontsize=9)
        _off(ax, (-0.45, 0.45), (-0.45, T + 0.13))
    dim(axs[1], (0.3, 1 / 16), (0.3, T + 3 / 32))
    axs[1].plot([0, 0.32], [1 / 16, 1 / 16], color="black", lw=0.5, ls=":")
    axs[1].plot([0, 0.32], [T + 3 / 32, T + 3 / 32], color="black", lw=0.5, ls=":")
    axs[1].text(0.33, T * 0.62, "weld\nthick-\nness", ha="left", va="center", fontsize=8.5,
                bbox={"fc": "white", "ec": "none", "pad": 1}, zorder=12)
    callout(axs[2], "unfused\nroot faces", (GAP / 2 - 0.01, RF * 0.5), (0.25, -0.1), ha="left")
    fig.tight_layout()
    save(fig, "ch07-pipe-root")


def fig_pipe_hilo():
    fig, axs = plt.subplots(1, 2, figsize=(6.8, 3.0), gridspec_kw={"width_ratios": [1, 1.2]})
    ax = axs[0]
    r_out, wall, off = 1.0, 0.22, 0.09
    for sgn, dy in ((-1, 0.0), (1, off)):
        x0, x1 = (-1.6, -0.03) if sgn < 0 else (0.03, 1.6)
        for side in (1, -1):
            yo, yi = side * r_out + dy, side * (r_out - wall) + dy
            plate(ax, [(x0, yo), (x1, yo), (x1, yi), (x0, yi)])
    ax.plot([-1.7, 1.7], [0, 0], color="black", lw=0.6, ls="-.")
    ax.text(-1.65, 0.05, "pipe axis", fontsize=8.5, va="bottom")
    callout(ax, "ID offset at the root", (0.03, -(r_out - wall) + off / 2), (0.0, -1.45))
    ax.text(0, 1.2, "(a) Pipe ends, section along the axis", ha="center", va="bottom",
            fontsize=9.5)
    _off(ax, (-1.75, 1.75), (-1.6, 1.55))
    ax = axs[1]
    hilo_fitup(ax, 1 / 16, 0.6)
    ax.plot([-GAP / 2, 0.36], [0, 0], color="black", lw=0.6, ls="--")
    dim(ax, (0.3, 0), (0.3, 1 / 16))
    callout(ax, "Hi-Lo (ID offset)", (0.3, 1 / 32), (0.2, -0.15))
    ax.text(0.0, T + 0.13, "(b) Enlarged root, ID at the bottom.\nPS-1 4.5: no more than "
            "1/16 in.", ha="center", va="bottom", fontsize=9.5)
    _off(ax, (-0.65, 0.65), (-0.27, T + 0.3))
    fig.tight_layout()
    save(fig, "ch07-pipe-hilo")


def fig_pipe_replica():
    """Three-quarter view of a coupon cut across a circumferential pipe weld."""
    fig, ax = plt.subplots(figsize=(6.6, 3.5))
    t, hw = 0.38, 1.2
    dvec = (0.55, 0.42)
    bulge = 0.08                        # pipe curvature across the coupon width

    def back(p, s):
        return (p[0] + s * dvec[0], p[1] + s * dvec[1] + bulge * 4 * s * (1 - s))

    wt, wr = 0.24, 0.08                 # groove half-width at OD and ID
    ss = np.linspace(0, 1, 20)
    od = ([back((-hw, t), s) for s in ss] + [back((hw, t), s) for s in ss[::-1]])
    ax.add_patch(Polygon(od, closed=True, fc="white", ec="black", lw=LINE, zorder=1))
    cw = wt + 0.03
    cap = [back((-cw, t), s) for s in ss] + [back((cw, t), s) for s in ss[::-1]]
    ax.add_patch(Polygon(cap, closed=True, fc=WELD_FILL, ec="black", lw=1.0, zorder=2))
    for s in np.linspace(0.08, 0.92, 9):
        a, b = back((-cw, t), s), back((cw, t), s)
        mid = ((a[0] + b[0]) / 2 - 0.05, (a[1] + b[1]) / 2 + 0.03)
        ax.plot([a[0], mid[0], b[0]], [a[1], mid[1], b[1]], color="#555555", lw=0.6, zorder=3)
    end = [back((hw, 0), s) for s in ss] + [back((hw, t), s) for s in ss[::-1]]
    ax.add_patch(Polygon(end, closed=True, fc="#eeeeee", ec="black", lw=LINE, zorder=1))
    plate(ax, [(-hw, 0), (-wr, 0), (-wt, t), (-hw, t)], zorder=4)
    plate(ax, [(wr, 0), (hw, 0), (hw, t), (wt, t)], zorder=4)
    weld_poly(ax, _profile(-wr - 0.03, wr + 0.03, 0, -0.05) + [(wr, 0), (wt, t)]
              + _profile(cw, -cw, t, 0.06) + [(-wt, t), (-wr, 0)], zorder=5)
    callout(ax, "weld cap (OD)", back((0.05, t + 0.03), 0.6), (1.95, 1.2), ha="left")
    callout(ax, "cut face shows the groove\nweld in section", (0.1, t * 0.5), (1.95, 0.25),
            ha="left")
    callout(ax, "root (ID)", (0.0, -0.04), (0.9, -0.33), ha="left")
    callout(ax, "pipe wall", (-hw + 0.05, t / 2), (-1.75, 0.8))
    ax.text(0.3, -0.52, "Pipe replica: a coupon cut across the weld, three-quarter view",
            ha="center", va="top", fontsize=9.5)
    for txt in ax.texts:
        txt.set_zorder(12)
    _off(ax, (-2.05, 3.0), (-0.7, 1.45))
    fig.tight_layout()
    save(fig, "ch07-pipe-replica")


def teaching():
    fig_groove_anatomy()
    fig_reinforcement_measure()
    fig_underfill()
    fig_pipe_root()
    fig_pipe_hilo()
    fig_pipe_replica()


if __name__ == "__main__":
    teaching()
    drills()
    print("ok")
