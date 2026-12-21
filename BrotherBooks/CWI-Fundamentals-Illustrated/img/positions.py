"""Chapter 3 — welding position diagrams (plate groove 1G-4G, plate fillet 1F-4F, pipe 1G-6GR).

Plates are drawn in a simple oblique projection; the weld is the thick gray band.
Run:  python3 img/positions.py   ->  images/diagrams/ch03-positions-*.png
"""
import math

import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch, Polygon, Rectangle

from style import LINE, WELD_FILL, save

K = 0.45                      # oblique depth scale
ANG = math.radians(35)        # oblique depth angle
FACE = {"top": "#f4f4f4", "front": "white", "side": "#d9d9d9"}
CAP = 10


def P(x, y, z):
    """Project a 3-D point (x right, y away from viewer, z up) to 2-D."""
    return (x + K * y * math.cos(ANG), z + K * y * math.sin(ANG))


def box(ax, x0, y0, z0, dx, dy, dz, z=1):
    """Draw the three visible faces (front, top, right side) of a plate."""
    x1, y1, z1 = x0 + dx, y0 + dy, z0 + dz
    faces = [
        ("front", [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)]),
        ("top", [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]),
        ("side", [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)]),
    ]
    for kind, pts in faces:
        ax.add_patch(Polygon([P(*p) for p in pts], closed=True, fc=FACE[kind],
                             ec="black", lw=LINE, zorder=z))


def bead(ax, a, b, z=5, w=7):
    """Weld bead along the line a -> b (3-D points)."""
    (xa, ya), (xb, yb) = P(*a), P(*b)
    ax.plot([xa, xb], [ya, yb], color="black", lw=w + 2.2, solid_capstyle="butt", zorder=z)
    ax.plot([xa, xb], [ya, yb], color=WELD_FILL, lw=w, solid_capstyle="butt", zorder=z + 0.1)


def torch(ax, tip, frm, text=None):
    """Arrow showing the direction the electrode points (from `frm` to `tip`, 2-D)."""
    ax.add_patch(FancyArrowPatch(frm, tip, arrowstyle="-|>", mutation_scale=14, lw=1.4,
                                 color="black", zorder=8))
    if text:
        ax.text(frm[0], frm[1] + 0.25, text, ha="center", va="bottom", fontsize=8.5)


def panel(ax, code, name, lim=(-0.6, 5.0, -1.4, 4.0)):
    ax.set_xlim(lim[0], lim[1])
    ax.set_ylim(lim[2], lim[3])
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text((lim[0] + lim[1]) / 2, lim[2] + 0.15, f"{code} — {name}", ha="center",
            va="bottom", fontsize=CAP, fontweight="bold")


def _save(fig, name):
    for ax in fig.axes:
        for t in ax.texts:
            t.set_zorder(10)
    save(fig, name)


# ---------------------------------------------------------------- plate grooves
def plate_grooves():
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.9))
    # 1G: two plates flat, joint runs away from the viewer
    ax = axs[0]
    box(ax, 0, 0, 0.6, 1.45, 3, 0.35)
    box(ax, 1.55, 0, 0.6, 1.45, 3, 0.35, z=2)
    bead(ax, (1.5, 0, 0.95), (1.5, 3, 0.95))
    torch(ax, P(1.5, 1.5, 1.0), (P(1.5, 1.5, 1.0)[0], 3.4), "electrode")
    panel(ax, "1G", "flat")
    # 2G: plates stand on edge, one above the other; joint horizontal
    ax = axs[1]
    box(ax, 0.2, 0.6, 0.0, 3.2, 0.35, 1.25)
    box(ax, 0.2, 0.6, 1.35, 3.2, 0.35, 1.25, z=2)
    bead(ax, (0.2, 0.6, 1.3), (3.4, 0.6, 1.3))
    ax.text(2.0, -0.45, "plates stand vertical;\nweld axis runs level", fontsize=8.5,
            ha="center", va="center")
    panel(ax, "2G", "horizontal")
    # 3G: plates side by side standing up; joint vertical
    ax = axs[2]
    box(ax, 0.6, 0.6, 0.0, 1.25, 0.35, 3.0)
    box(ax, 1.95, 0.6, 0.0, 1.25, 0.35, 3.0, z=2)
    bead(ax, (1.9, 0.6, 0.0), (1.9, 0.6, 3.0))
    ax.annotate("", xy=(3.75, 2.6), xytext=(3.75, 0.5),
                arrowprops={"arrowstyle": "-|>", "lw": 1.2, "color": "black"})
    ax.text(3.95, 1.55, "travel up\n(or down)", fontsize=8.5, va="center", ha="left")
    panel(ax, "3G", "vertical", lim=(-0.6, 5.0, -1.4, 4.0))
    # 4G: plates flat overhead; welded from below
    ax = axs[3]
    box(ax, 0, 0, 2.6, 1.45, 3, 0.35)
    box(ax, 1.55, 0, 2.6, 1.45, 3, 0.35, z=2)
    bx, by = P(1.5, 0, 2.6)
    ax.add_patch(Rectangle((bx - 0.13, by - 0.18), 0.26, 0.18, fc=WELD_FILL, ec="black",
                           lw=1.0, zorder=6))
    torch(ax, (bx, by - 0.25), (bx, 0.2))
    ax.text(bx + 0.15, 0.2, "electrode points\nup from below", fontsize=8.5, ha="left",
            va="center")
    panel(ax, "4G", "overhead")
    fig.tight_layout()
    _save(fig, "ch03-positions-plate-groove")


# ---------------------------------------------------------------- plate fillets
def tee(ax, base, stem):
    """Draw a T-joint from two plate polygons given in 2-D section, extruded in depth."""
    for pts, z in ((base, 1), (stem, 2)):
        ax.add_patch(Polygon(pts, closed=True, fc="white", ec="black", lw=LINE,
                             hatch="////", zorder=z))


def plate_fillets():
    fig, axs = plt.subplots(1, 4, figsize=(13, 3.9))
    s = 0.35   # plate thickness
    # 1F: T-joint tilted 45 deg so the fillet forms a trough facing up
    ax = axs[0]
    c = (2.0, 1.2)
    r = math.radians(45)

    def rot(p):
        x, y = p
        return (c[0] + x * math.cos(r) - y * math.sin(r), c[1] + x * math.sin(r) + y * math.cos(r))
    base = [rot(p) for p in [(-1.6, -s), (1.6, -s), (1.6, 0), (-1.6, 0)]]
    stem = [rot(p) for p in [(-s / 2, 0), (s / 2, 0), (s / 2, 2.2), (-s / 2, 2.2)]]
    tee(ax, base, stem)
    fil = [rot(p) for p in [(s / 2, 0), (s / 2 + 0.55, 0), (s / 2, 0.55)]]
    ax.add_patch(Polygon(fil, closed=True, fc=WELD_FILL, ec="black", lw=1.1, zorder=3))
    m = rot((s / 2 + 0.18, 0.18))
    torch(ax, (m[0], m[1] + 0.12), (m[0], 3.5), "electrode")
    panel(ax, "1F", "flat (joint tilted)")
    # 2F: base flat, stem vertical, fillet in the corner
    ax = axs[1]
    tee(ax, [(0.2, 0.6), (4.0, 0.6), (4.0, 0.6 + s), (0.2, 0.6 + s)],
        [(1.9, 0.95), (1.9 + s, 0.95), (1.9 + s, 3.2), (1.9, 3.2)])
    ax.add_patch(Polygon([(1.9 + s, 0.95), (1.9 + s + 0.55, 0.95), (1.9 + s, 1.5)],
                         closed=True, fc=WELD_FILL, ec="black", lw=1.1, zorder=3))
    torch(ax, (2.5, 1.18), (3.6, 2.4))
    ax.text(3.6, 2.55, "electrode at\nabout 45°", fontsize=8.5, ha="center", va="bottom")
    panel(ax, "2F", "horizontal")
    # 3F: plan view (looking down on the T); the weld axis runs vertically, toward you
    ax = axs[2]
    tee(ax, [(0.2, 1.0), (3.4, 1.0), (3.4, 1.0 + s), (0.2, 1.0 + s)],
        [(1.6, 1.0 + s), (1.6 + s, 1.0 + s), (1.6 + s, 3.2), (1.6, 3.2)])
    ax.add_patch(Polygon([(1.6 + s, 1.0 + s), (1.6 + s + 0.55, 1.0 + s), (1.6 + s, 1.9)],
                         closed=True, fc=WELD_FILL, ec="black", lw=1.1, zorder=3))
    ax.text(1.8, 0.45, "seen from ABOVE: both plates\nstand upright", ha="center",
            va="center", fontsize=8.5)
    ax.annotate("", xy=(4.15, 3.0), xytext=(4.15, 1.0),
                arrowprops={"arrowstyle": "-|>", "lw": 1.2, "color": "black"})
    ax.text(4.15, 3.15, "weld axis\nvertical:\ntravel up\n(or down)", fontsize=8.5,
            va="bottom", ha="center")
    panel(ax, "3F", "vertical")
    # 4F: T-joint upside down overhead; fillet made from below
    ax = axs[3]
    tee(ax, [(0.2, 3.0), (4.0, 3.0), (4.0, 3.0 + s), (0.2, 3.0 + s)],
        [(1.9, 0.9), (1.9 + s, 0.9), (1.9 + s, 3.0), (1.9, 3.0)])
    ax.add_patch(Polygon([(1.9 + s, 3.0), (1.9 + s + 0.55, 3.0), (1.9 + s, 2.45)],
                         closed=True, fc=WELD_FILL, ec="black", lw=1.1, zorder=3))
    torch(ax, (2.5, 2.8), (3.6, 1.4))
    ax.text(3.6, 1.25, "electrode points\nup from below", fontsize=8.5, ha="center",
            va="top")
    panel(ax, "4F", "overhead")
    fig.tight_layout()
    _save(fig, "ch03-positions-plate-fillet")


# ---------------------------------------------------------------- pipe
def pipe(ax, cx, cy, length, dia, angle_deg, ring=False):
    """Two pipe sections butted together at (cx, cy), axis at angle_deg from horizontal."""
    import matplotlib.transforms as mt
    tr = mt.Affine2D().rotate_deg_around(cx, cy, angle_deg) + ax.transData
    half = length / 2
    for x0 in (cx - half, cx + 0.04):
        ax.add_patch(Rectangle((x0, cy - dia / 2), half - 0.04, dia, fc="#f4f4f4",
                               ec="black", lw=LINE, transform=tr, zorder=1))
    ax.add_patch(Ellipse((cx + half, cy), 0.32, dia, fc="#d9d9d9", ec="black", lw=LINE,
                         transform=tr, zorder=2))
    ax.add_patch(Ellipse((cx + half, cy), 0.2, dia * 0.72, fc="white", ec="black", lw=1.0,
                         transform=tr, zorder=3))
    ax.add_patch(Rectangle((cx - 0.09, cy - dia / 2 - 0.04), 0.18, dia + 0.08, fc=WELD_FILL,
                           ec="black", lw=1.1, transform=tr, zorder=4))
    if ring:
        ax.add_patch(Rectangle((cx + 0.55 - 0.06, cy - dia / 2 - 0.55), 0.12, dia + 1.1,
                               fc="black", ec="black", transform=tr, zorder=5))


def pipes():
    fig, axs = plt.subplots(1, 5, figsize=(16, 4.0))
    lim = (-0.4, 4.4, -1.6, 4.0)
    # 1G rotated
    ax = axs[0]
    pipe(ax, 2.0, 1.4, 3.6, 1.2, 0)
    ax.annotate("", xy=(2.75, 2.35), xytext=(1.25, 2.35),
                arrowprops={"arrowstyle": "-|>", "lw": 1.2, "color": "black",
                            "connectionstyle": "arc3,rad=-0.35"})
    ax.text(2.0, 2.95, "pipe ROTATES;\nwelder stays at the top", ha="center", va="bottom",
            fontsize=8.5)
    ax.text(2.0, 0.35, "axis horizontal", ha="center", va="top", fontsize=8.5)
    panel(ax, "1G", "rotated", lim)
    # 2G vertical axis
    ax = axs[1]
    pipe(ax, 2.0, 1.55, 3.2, 1.2, 90)
    ax.text(3.0, 1.55, "axis vertical;\nweld runs\naround\nhorizontally", ha="left",
            va="center", fontsize=8.5)
    panel(ax, "2G", "axis vertical", lim)
    # 5G horizontal fixed
    ax = axs[2]
    pipe(ax, 2.0, 1.4, 3.6, 1.2, 0)
    ax.text(2.0, 2.3, "FIXED: flat at the top", ha="center", va="bottom", fontsize=8.5)
    ax.text(2.0, 0.55, "overhead at the bottom", ha="center", va="top", fontsize=8.5)
    ax.text(2.0, 0.1, "vertical up the sides", ha="center", va="top", fontsize=8.5)
    panel(ax, "5G", "horizontal fixed", lim)
    # 6G inclined
    ax = axs[3]
    pipe(ax, 2.0, 1.45, 3.4, 1.1, 45)
    ax.plot([0.3, 3.7], [0.0, 0.0], color="black", lw=0.8, ls="--")
    ax.text(3.2, 0.12, "45°", fontsize=9, va="bottom")
    ax.text(0.35, 3.55, "FIXED, axis\ninclined 45°", fontsize=8.5, va="top")
    panel(ax, "6G", "inclined fixed", lim)
    # 6GR inclined with restriction ring
    ax = axs[4]
    pipe(ax, 2.0, 1.45, 3.4, 1.1, 45, ring=True)
    ax.plot([0.3, 3.7], [0.0, 0.0], color="black", lw=0.8, ls="--")
    ax.text(3.2, 0.12, "45°", fontsize=9, va="bottom")
    ax.text(0.35, 3.55, "as 6G, plus a ring\nclose to the joint\nthat blocks access", fontsize=8.5, va="top")
    panel(ax, "6GR", "restricted", lim)
    fig.tight_layout()
    _save(fig, "ch03-positions-pipe")


if __name__ == "__main__":
    plate_grooves()
    plate_fillets()
    pipes()
    print("ok")
