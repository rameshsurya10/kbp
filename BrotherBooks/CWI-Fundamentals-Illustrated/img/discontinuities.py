"""Chapter 6 diagrams: weld discontinuities.

Each discontinuity is drawn twice from the same function:
  * unlabeled single image  -> picture questions  (images/diagrams/ch06-<slug>.png)
  * labeled grid charts     -> teaching figures   (images/diagrams/ch06-chart-*.png)
Answer key for the single images: images/diagrams/ch06-discontinuities-answers.json

B&W convention used throughout (stated in the chart footnote):
  white with outline = void (gas, unfused gap) | solid black = slag or crack |
  gray = weld metal | hatched = base metal (section) | dashed = HAZ boundary
"""
import json
import math
import random

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Polygon

from style import LINE, OUT_DIR, TITLE_SIZE, WELD_FILL, clean, metal, save

# ---- butt-joint geometry (single-V, 60-degree included angle) ----------------
T = 3.0                      # plate thickness
W = 4.5                      # plate length shown either side of the joint
G = 0.15                     # half root opening
F = 0.3                      # root face
TAN = math.tan(math.radians(30))
XT = G + (T - F) * TAN       # groove half-width at the plate surface
HAZ = 0.35                   # HAZ width beyond the fusion line
CRACK_LW = 1.8
KEY = ("Key: gray = weld metal   hatched = base metal   dashed = HAZ boundary   "
       "white = void / unfused gap   black = slag or crack")


def face_x(y):
    """Half-width of the groove at height y (right-hand face)."""
    return G + max(0.0, y - F) * TAN


def _void(ax, pts, lw=1.0):
    ax.add_patch(Polygon(pts, closed=True, facecolor="white", edgecolor="black", linewidth=lw,
                         zorder=6))


def _solid(ax, pts):
    ax.add_patch(Polygon(pts, closed=True, facecolor="black", edgecolor="black", linewidth=0.8,
                         zorder=6))


def _crack(ax, pts, lw=CRACK_LW):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color="black", lw=lw, solid_joinstyle="miter", zorder=5)


def _jag(p0, p1, n=7, amp=0.06, seed=1):
    """Jagged polyline from p0 to p1 (deterministic)."""
    rnd = random.Random(seed)
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy)
    nx, ny = -dy / length, dx / length
    pts = []
    for i in range(n + 1):
        t = i / n
        off = 0 if i in (0, n) else amp * (1 if i % 2 else -1) * (0.6 + 0.8 * rnd.random())
        pts.append((x0 + dx * t + nx * off, y0 + dy * t + ny * off))
    return pts


def butt(ax, crown=0.35, root=0.25, dy=0.0, bottom=None, haz=True):
    """Draw a single-V butt weld section.

    crown  : reinforcement height (negative = underfill)
    root   : root reinforcement (negative = root concavity)
    dy     : right plate raised by dy (misalignment / hi-lo)
    bottom : if set, weld stops at this height (incomplete joint penetration)
    """
    # plates
    lp = [(-W, 0), (-G, 0), (-G, F), (-XT, T), (-W, T)]
    rp = [(W, dy), (G, dy), (G, F + dy), (XT, T + dy), (W, T + dy)]
    metal(ax, lp)
    metal(ax, rp)
    if haz:
        for s, off in ((-1, 0.0), (1, dy)):
            ys = [i * T / 10 for i in range(11)]
            ax.plot([s * (face_x(y) + HAZ) for y in ys], [y + off for y in ys],
                    ls=(0, (4, 3)), lw=0.8, color="black", zorder=3)

    ca = XT + 0.2 if crown > 0 else XT       # toe position
    pts = []
    if bottom is None:
        b = G + 0.15 if root > 0 else G
        for i in range(13):                  # root, left -> right
            x = -b + 2 * b * i / 12
            lin = dy * (x + b) / (2 * b)
            pts.append((x, lin - root * (1 - (x / b) ** 2)))
        ys = [F + (T - F) * i / 10 for i in range(11)]
        pts += [(G, dy)] + [(face_x(y), y + dy) for y in ys]
    else:
        xb = face_x(bottom)
        for i in range(9):
            x = -xb + 2 * xb * i / 8
            pts.append((x, bottom - 0.12 * (1 - (x / xb) ** 2)))
        ys = [bottom + (T - bottom) * i / 10 for i in range(11)]
        pts += [(face_x(y), y + dy) for y in ys]
    pts.append((ca, T + dy))
    for i in range(1, 24):                   # crown, right -> left
        x = ca - 2 * ca * i / 24
        lin = T + dy * (x + ca) / (2 * ca)
        pts.append((x, lin + crown * (1 - (x / ca) ** 2)))
    pts.append((-ca, T))
    ys = [T - (T - (bottom if bottom is not None else F)) * i / 10 for i in range(11)]
    pts += [(-face_x(y), y) for y in ys]
    if bottom is None:
        pts.append((-G, 0))
    ax.add_patch(Polygon(pts, closed=True, facecolor=WELD_FILL, edgecolor="black",
                         linewidth=LINE, zorder=4))
    return ca


def _butt_lims(ax):
    ax.set_xlim(-W - 0.2, W + 0.2)
    ax.set_ylim(-1.2, T + 1.4)


# ---- butt-joint discontinuities ---------------------------------------------
def d_sound(ax):
    butt(ax)


def d_porosity(ax):
    butt(ax)
    for x, y, r in ((-0.7, 2.3, 0.11), (0.6, 2.6, 0.09), (0.1, 1.5, 0.1),
                    (-0.15, 0.75, 0.08), (1.0, 2.2, 0.08), (-0.35, 3.0, 0.07)):
        ax.add_patch(Circle((x, y), r, facecolor="white", edgecolor="black", lw=0.9, zorder=6))


def d_cluster(ax):
    butt(ax)
    rnd = random.Random(7)
    for _ in range(11):
        a, d = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 0.33)
        ax.add_patch(Circle((0.25 + d * math.cos(a), 2.05 + d * math.sin(a)),
                            rnd.uniform(0.045, 0.075), facecolor="white",
                            edgecolor="black", lw=0.8, zorder=6))


def d_piping(ax):
    butt(ax)
    for x, y, h in ((0.05, 1.6, 1.5), (0.75, 2.4, 0.8)):
        ax.add_patch(Ellipse((x, y), 0.17, h, angle=-6, facecolor="white",
                             edgecolor="black", lw=0.9, zorder=6))


def d_slag(ax):
    butt(ax)
    _solid(ax, [(-0.95, 1.55), (-0.6, 1.68), (-0.2, 1.62), (0.05, 1.7), (0.12, 1.55),
                (-0.15, 1.47), (-0.5, 1.5), (-0.8, 1.42)])
    _solid(ax, [(0.55, 2.62), (0.8, 2.7), (1.05, 2.66), (1.0, 2.56), (0.7, 2.55)])


def d_incomplete_fusion(ax):
    butt(ax)
    ys = [1.1 + 1.4 * i / 8 for i in range(9)]
    outer = [(-face_x(y), y) for y in ys]
    inner = [(-face_x(y) + 0.12, y) for y in reversed(ys)]
    _void(ax, outer + inner)


def d_ijp(ax):
    butt(ax, bottom=1.0)


def d_undercut(ax):
    ca = butt(ax)
    notch = [(-ca + 0.02, T)] + [(-ca - 0.25 + 0.27 * math.cos(math.radians(a)),
                                  T - 0.32 * math.sin(math.radians(a))) for a in range(0, 181, 15)]
    _void(ax, notch)


def d_underfill(ax):
    butt(ax, crown=-0.35)


def d_excess_reinf(ax):
    butt(ax, crown=1.05)


def d_root_concavity(ax):
    butt(ax, root=-0.3)


def d_excess_root(ax):
    butt(ax, root=0.85)


def d_misalignment(ax):
    butt(ax, dy=0.6)


def d_lamination(ax):
    butt(ax)
    _void(ax, [(-4.3, 1.55), (-3.6, 1.6), (-2.9, 1.58), (-2.5, 1.55),
               (-2.9, 1.5), (-3.6, 1.49)])
    _void(ax, [(2.7, 1.25), (3.4, 1.3), (4.2, 1.28), (3.5, 1.21)])


def d_centerline_crack(ax):
    butt(ax)
    _crack(ax, _jag((0.0, T + 0.25), (0.02, 1.0), n=10, amp=0.05, seed=3))


def d_toe_crack(ax):
    ca = butt(ax)
    _crack(ax, _jag((ca, T), (ca + 0.35, T - 1.1), n=6, amp=0.05, seed=4))


def d_underbead_crack(ax):
    butt(ax)
    p0 = (-(face_x(0.9) + 0.17), 0.9)
    p1 = (-(face_x(2.1) + 0.17), 2.1)
    _crack(ax, _jag(p0, p1, n=7, amp=0.05, seed=5))


def d_root_crack(ax):
    butt(ax)
    _crack(ax, _jag((0.0, -0.25), (0.05, 1.05), n=7, amp=0.05, seed=6))


# ---- fillet welds (T-joint) --------------------------------------------------
SX = 0.5          # half stem thickness
BT = 1.0          # base plate thickness


def fillet(ax, lh=1.4, lv=1.4, bulge=0.06, base_t=BT, both=False):
    metal(ax, [(-3.3, 0), (3.3, 0), (3.3, base_t), (-3.3, base_t)])
    metal(ax, [(-SX, base_t), (SX, base_t), (SX, base_t + 3.6), (-SX, base_t + 3.6)])
    sides = (-1, 1) if both else (-1,)
    for s in sides:
        a = (s * (SX + lh), base_t)
        b = (s * SX, base_t + lv)
        n = (-lv, lh)
        nl = math.hypot(*n)
        n = (n[0] / nl, n[1] / nl)
        pts = [(s * SX, base_t), a]
        for i in range(1, 20):
            t = i / 20
            off = bulge * 4 * t * (1 - t)
            x = a[0] + (b[0] - a[0]) * t
            y = a[1] + (b[1] - a[1]) * t
            pts.append((x - s * n[0] * off, y + n[1] * off))
        pts.append(b)
        ax.add_patch(Polygon(pts, closed=True, facecolor=WELD_FILL, edgecolor="black",
                             linewidth=LINE, zorder=4))


def _fillet_lims(ax, base_t=BT):
    ax.set_xlim(-3.6, 3.6)
    ax.set_ylim(-0.4, base_t + 3.8)


def f_sound(ax):
    fillet(ax)


def f_convexity(ax):
    fillet(ax, bulge=0.32)


def f_concavity(ax):
    fillet(ax, bulge=-0.38)


def f_unequal(ax):
    fillet(ax, lh=2.3, lv=0.9)


def f_overlap(ax):
    fillet(ax)
    x0 = -SX - 1.4
    lip = [(x0 + 0.3, BT + 0.3), (x0 - 0.15, BT + 0.33), (x0 - 0.45, BT + 0.27),
           (x0 - 0.62, BT + 0.15), (x0 - 0.66, BT + 0.05), (x0 - 0.6, BT), (x0 + 0.3, BT)]
    ax.add_patch(Polygon(lip, closed=True, facecolor=WELD_FILL, edgecolor="black",
                         linewidth=LINE, zorder=3))
    ax.plot([x0 - 0.6, x0 + 0.05], [BT, BT], color="black", lw=2.2, zorder=6)


def f_undercut(ax):
    fillet(ax)
    y0 = BT + 1.4
    notch = [(-SX, y0 - 0.02)] + [(-SX + 0.24 * math.sin(math.radians(a)),
                                   y0 + 0.2 - 0.22 * math.cos(math.radians(a)))
                                  for a in range(0, 181, 15)]
    _void(ax, notch)


def f_lamellar(ax):
    fillet(ax, base_t=1.8, both=True)
    _crack(ax, [(-1.7, 1.42), (-1.0, 1.42), (-1.0, 1.2), (-0.2, 1.2), (-0.2, 1.0),
                (0.7, 1.0), (0.7, 0.85), (1.3, 0.85)], lw=1.6)


# ---- plan (top) views -----------------------------------------------------------
BL, BR, BY, BH = 0.6, 7.3, 2.0, 0.55     # bead left/right x, centre y, half-width


def plan(ax, crater=True):
    for y0, y1 in ((0.2, BY - 0.12), (BY + 0.12, 3.8)):
        ax.add_patch(Polygon([(0, y0), (8, y0), (8, y1), (0, y1)], closed=True,
                             facecolor="white", edgecolor="black", lw=LINE))
    bead = [(BL, BY - BH), (BR, BY - BH)]
    bead += [(BR + BH * math.cos(math.radians(a)), BY + BH * math.sin(math.radians(a)))
             for a in range(-90, 91, 10)]
    bead += [(BL, BY + BH)]
    ax.add_patch(Polygon(bead, closed=True, facecolor=WELD_FILL, edgecolor="black",
                         lw=LINE, zorder=3))
    x = BL + 0.35
    while x < BR - 0.2:
        ys = [BY - BH + 2 * BH * i / 12 for i in range(13)]
        ax.plot([x - 0.3 * ((y - BY) / BH) ** 2 for y in ys], ys, color="black", lw=0.5, zorder=4)
        x += 0.32
    if crater:
        ax.add_patch(Circle((BR - 0.05, BY), 0.34, facecolor="#c8c8c8", edgecolor="black",
                            lw=0.9, zorder=4))


def _plan_lims(ax):
    ax.set_xlim(-0.2, 8.2)
    ax.set_ylim(0, 4.0)


def p_transverse(ax):
    plan(ax)
    _crack(ax, _jag((3.9, BY - BH - 0.25), (4.0, BY + BH + 0.25), n=8, amp=0.06, seed=8))


def p_longitudinal(ax):
    plan(ax)
    _crack(ax, _jag((2.0, BY + 0.02), (5.6, BY - 0.02), n=16, amp=0.05, seed=9))


def p_crater(ax):
    plan(ax)
    cx, cy = BR - 0.05, BY
    for k, ang in enumerate((15, 100, 200, 290)):
        r = 0.3
        _crack(ax, _jag((cx, cy), (cx + r * math.cos(math.radians(ang)),
                                   cy + r * math.sin(math.radians(ang))),
                        n=3, amp=0.03, seed=10 + k), lw=1.4)


def p_arc_strike(ax):
    plan(ax)
    ax.add_patch(Ellipse((2.9, 3.15), 0.42, 0.3, facecolor="#c8c8c8", edgecolor="black",
                         lw=0.8, zorder=5))
    _solid(ax, [(2.78, 3.1), (2.88, 3.24), (3.02, 3.2), (3.0, 3.06), (2.88, 3.04)])


def p_spatter(ax):
    plan(ax)
    rnd = random.Random(12)
    for _ in range(34):
        y = rnd.choice((rnd.uniform(0.4, BY - BH - 0.15), rnd.uniform(BY + BH + 0.15, 3.6)))
        ax.add_patch(Circle((rnd.uniform(0.6, 7.4), y), rnd.uniform(0.03, 0.06),
                            facecolor="black", edgecolor="black", zorder=5))


# ---- registry -----------------------------------------------------------------
# slug, answer, view, draw fn
ITEMS = [
    ("sound-butt", "Sound weld (no discontinuity) - reference", "butt", d_sound),
    ("porosity", "Porosity (scattered)", "butt", d_porosity),
    ("cluster-porosity", "Cluster porosity", "butt", d_cluster),
    ("piping-porosity", "Piping (elongated/wormhole) porosity", "butt", d_piping),
    ("slag-inclusion", "Slag inclusion", "butt", d_slag),
    ("incomplete-fusion", "Incomplete fusion (sidewall)", "butt", d_incomplete_fusion),
    ("incomplete-joint-penetration", "Incomplete joint penetration", "butt", d_ijp),
    ("undercut", "Undercut", "butt", d_undercut),
    ("underfill", "Underfill", "butt", d_underfill),
    ("excessive-reinforcement", "Excessive weld reinforcement", "butt", d_excess_reinf),
    ("root-concavity", "Root concavity (suck-back)", "butt", d_root_concavity),
    ("excessive-root-reinforcement", "Excessive root reinforcement (melt-through)", "butt",
     d_excess_root),
    ("misalignment", "Misalignment (high-low)", "butt", d_misalignment),
    ("lamination", "Lamination (in the base metal)", "butt", d_lamination),
    ("centerline-crack", "Centerline (longitudinal) crack", "butt", d_centerline_crack),
    ("toe-crack", "Toe crack", "butt", d_toe_crack),
    ("underbead-crack", "Underbead (HAZ) crack", "butt", d_underbead_crack),
    ("root-crack", "Root crack", "butt", d_root_crack),
    ("sound-fillet", "Sound fillet weld - reference", "fillet", f_sound),
    ("excessive-convexity", "Excessive convexity", "fillet", f_convexity),
    ("insufficient-throat", "Excessive concavity (insufficient throat)", "fillet", f_concavity),
    ("unequal-legs", "Unequal fillet legs", "fillet", f_unequal),
    ("overlap", "Overlap (cold lap at the toe)", "fillet", f_overlap),
    ("fillet-undercut", "Undercut (fillet weld, vertical member)", "fillet", f_undercut),
    ("lamellar-tearing", "Lamellar tearing", "fillet-thick", f_lamellar),
    ("transverse-crack", "Transverse crack (top view)", "plan", p_transverse),
    ("longitudinal-crack", "Longitudinal crack (top view)", "plan", p_longitudinal),
    ("crater-crack", "Crater crack (top view)", "plan", p_crater),
    ("arc-strike", "Arc strike (top view)", "plan", p_arc_strike),
    ("spatter", "Spatter (top view)", "plan", p_spatter),
]

LIMS = {"butt": _butt_lims, "fillet": _fillet_lims,
        "fillet-thick": lambda ax: _fillet_lims(ax, 1.8), "plan": _plan_lims}
SIZE = {"butt": (4.6, 2.6), "fillet": (4.0, 2.7), "fillet-thick": (4.0, 3.0), "plan": (4.6, 2.3)}

CHARTS = {
    "ch06-chart-voids-inclusions": ["sound-butt", "porosity", "cluster-porosity",
                                    "piping-porosity", "slag-inclusion", "incomplete-fusion",
                                    "incomplete-joint-penetration", "lamination", "misalignment"],
    "ch06-chart-profile": ["undercut", "underfill", "excessive-reinforcement",
                           "root-concavity", "excessive-root-reinforcement", "sound-fillet",
                           "excessive-convexity", "insufficient-throat", "unequal-legs"],
    "ch06-chart-cracks-surface": ["centerline-crack", "toe-crack", "underbead-crack",
                                  "root-crack", "transverse-crack", "longitudinal-crack",
                                  "crater-crack", "overlap", "fillet-undercut"],
    "ch06-chart-other": ["lamellar-tearing", "arc-strike", "spatter"],
}


def _draw(ax, slug):
    _, _, view, fn = BY_SLUG[slug]
    fn(ax)
    LIMS[view](ax)
    clean(ax)


BY_SLUG = {i[0]: i for i in ITEMS}


def singles():
    for slug, _, view, _ in ITEMS:
        fig, ax = plt.subplots(figsize=SIZE[view])
        _draw(ax, slug)
        save(fig, f"ch06-{slug}")
    key = {f"ch06-{s}.png": {"answer": a, "view": v} for s, a, v, _ in ITEMS}
    (OUT_DIR / "ch06-discontinuities-answers.json").write_text(json.dumps(key, indent=2))


def charts():
    for name, slugs in CHARTS.items():
        cols = 3
        rows = math.ceil(len(slugs) / cols)
        fig, axes = plt.subplots(rows, cols, figsize=(12, 3.3 * rows))
        axes = axes.flatten() if hasattr(axes, "flatten") else [axes]
        for ax, slug in zip(axes, slugs):
            _draw(ax, slug)
            ax.set_title(BY_SLUG[slug][1], fontsize=TITLE_SIZE, fontweight="bold", y=-0.08)
        for ax in axes[len(slugs):]:
            ax.axis("off")
        fig.text(0.5, 0.005, KEY, ha="center", fontsize=8.5)
        fig.tight_layout(rect=(0, 0.03 if rows > 1 else 0.09, 1, 1))
        save(fig, name)


if __name__ == "__main__":
    singles()
    charts()
    print(f"{len(ITEMS)} singles + {len(CHARTS)} charts written")
