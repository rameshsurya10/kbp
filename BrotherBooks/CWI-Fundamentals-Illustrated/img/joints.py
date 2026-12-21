"""Chapter 3 diagrams: basic joints, groove anatomy, groove types, fillet anatomy."""
import math

from matplotlib.patches import Arc
import matplotlib.pyplot as plt

from style import TITLE_SIZE, callout, clean, dim, metal, save, weld

T = 3.0      # plate thickness
W = 4.0      # plate width shown either side of the joint
G = 0.2      # half root opening


def basic_joints():
    """The five basic joint types (cross-section views)."""
    fig, axes = plt.subplots(1, 5, figsize=(13, 3.2))
    shapes = {
        "Butt joint": [[(0, 0), (3, 0), (3, 1), (0, 1)],
                       [(3.3, 0), (6.3, 0), (6.3, 1), (3.3, 1)]],
        "Corner joint": [[(0, 0), (3, 0), (3, 1), (0, 1)],
                         [(3, 0), (4, 0), (4, 3.5), (3, 3.5)]],
        "T-joint": [[(0, 0), (6, 0), (6, 1), (0, 1)],
                    [(2.5, 1), (3.5, 1), (3.5, 4), (2.5, 4)]],
        "Lap joint": [[(0, 0), (4, 0), (4, 1), (0, 1)],
                      [(2.5, 1), (6.5, 1), (6.5, 2), (2.5, 2)]],
        "Edge joint": [[(0, 0), (4.5, 0), (4.5, 1), (0, 1)],
                       [(0, 1), (4.5, 1), (4.5, 2), (0, 2)]],
    }
    for ax, (title, parts) in zip(axes, shapes.items()):
        for p in parts:
            metal(ax, p)
        ax.set_xlim(-0.5, 7)
        ax.set_ylim(-0.8, 4.5)
        ax.set_title(title, fontsize=TITLE_SIZE, fontweight="bold", y=-0.18)
        clean(ax)
    return save(fig, "ch03-basic-joints")


def _single(kind, t, f, y0=0.0):
    """Left-member groove-face profile (bottom→top) for a single-sided prep of height t."""
    if kind == "square":
        return [(-G, y0), (-G, y0 + t)]
    if kind in ("V", "bevel"):
        ang = math.radians(30 if kind == "V" else 45)
        return [(-G, y0), (-G, y0 + f), (-G - (t - f) * math.tan(ang), y0 + t)]
    if kind in ("U", "J"):
        r, wall = 0.8, math.radians(10)
        cx, cy = -G, y0 + f + r
        arc = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
               for a in range(-90, -181, -10)]
        top_x = -G - r - (t - f - r) * math.tan(wall)
        return [(-G, y0)] + arc + [(top_x, y0 + t)]
    raise ValueError(kind)


def _double(kind, t, f):
    """Double-sided prep: mirror the top half about mid-thickness."""
    half = t / 2
    top = _single(kind, half, f / 2, y0=half)
    bottom = [(x, t - y) for x, y in reversed(top)]
    return bottom + top[1:]


def _plates(ax, left_profile, right_profile, t=T):
    metal(ax, [(-W, 0)] + left_profile + [(-W, t)])
    metal(ax, [(W, 0)] + [(-x, y) for x, y in right_profile] + [(W, t)])


def groove_anatomy():
    """Single-V groove with every geometry term labelled."""
    f, ang = 0.6, 30
    prof = _single("V", T, f)
    fig, ax = plt.subplots(figsize=(9, 5))
    _plates(ax, prof, prof)
    top = prof[-1][0]
    # angle arcs measured from the vertical through the root face
    ax.add_patch(Arc((-G, f), 3.2, 3.2, theta1=90, theta2=90 + ang, lw=1))
    ax.add_patch(Arc((0, f - G / math.tan(math.radians(ang))), 5.0, 5.0,
                     theta1=90 - ang, theta2=90 + ang, lw=1))
    ax.plot([-G, -G], [f, T + 0.4], ls="--", lw=0.8, color="black")
    callout(ax, "Bevel angle", (-0.6, f + 1.52), (-2.6, 4.5))
    callout(ax, "Groove angle", (0, T + 0.25), (2.6, 4.5))
    callout(ax, "Groove face", (-G - 1.0 * math.tan(math.radians(ang)) - 0.05, f + 1.0), (-6.0, 1.6))
    callout(ax, "Root face", (-G - 0.05, f / 2), (-2.6, -0.9))
    callout(ax, "Root opening", (0, 0.05), (2.4, -0.9))
    dim(ax, (W + 0.3, 0), (W + 0.3, T))
    ax.text(W + 0.5, T / 2, "Thickness", va="center")
    ax.set_xlim(-7, 6.5)
    ax.set_ylim(-1.4, 4.9)
    clean(ax)
    return save(fig, "ch03-groove-anatomy")


def groove_types():
    """Eight common groove preparations (weld metal not shown)."""
    preps = [
        ("Square groove", _single("square", T, 0), _single("square", T, 0)),
        ("Single-V groove", _single("V", T, 0.5), _single("V", T, 0.5)),
        ("Double-V groove", _double("V", T, 0.5), _double("V", T, 0.5)),
        ("Single-bevel groove", _single("bevel", T, 0.5), _single("square", T, 0)),
        ("Double-bevel groove", _double("bevel", T, 0.5), _single("square", T, 0)),
        ("Single-U groove", _single("U", T, 0.4), _single("U", T, 0.4)),
        ("Double-U groove", _double("U", T, 0.4), _double("U", T, 0.4)),
        ("Single-J groove", _single("J", T, 0.4), _single("square", T, 0)),
    ]
    fig, axes = plt.subplots(2, 4, figsize=(13, 4.6))
    for ax, (title, left, right) in zip(axes.flat, preps):
        t = max(y for _, y in left)
        _plates(ax, left, right, t)
        ax.set_xlim(-W - 0.3, W + 0.3)
        ax.set_ylim(-0.4, 4.6)
        ax.set_title(title, fontsize=TITLE_SIZE, fontweight="bold", y=-0.16)
        clean(ax)
    fig.subplots_adjust(hspace=0.25)
    return save(fig, "ch03-groove-types")


def fillet_anatomy():
    """Flat-faced fillet weld in a T-joint with its parts labelled."""
    leg = 1.6
    fig, ax = plt.subplots(figsize=(8, 5.5))
    metal(ax, [(-5, -1), (5, -1), (5, 0), (-5, 0)])
    metal(ax, [(-0.5, 0), (0.5, 0), (0.5, 5), (-0.5, 5)])
    weld(ax, [(0.5, 0), (0.5 + leg, 0), (0.5, leg)])
    mid = (0.5 + leg / 2, leg / 2)
    ax.plot([0.5, mid[0]], [0, mid[1]], ls="--", lw=0.9, color="black")
    dim(ax, (0.5, -1.5), (0.5 + leg, -1.5))
    ax.text(0.5 + leg / 2, -1.95, "Leg", ha="center")
    ax.plot([0.5, 0.5], [-1.0, -1.7], lw=0.6, color="black")
    ax.plot([0.5 + leg, 0.5 + leg], [-1.0, -1.7], lw=0.6, color="black")
    ax.plot([0.5, 2.9], [leg, leg], lw=0.6, color="black")
    dim(ax, (2.7, 0), (2.7, leg))
    ax.text(2.85, leg / 2, "Leg", va="center")
    callout(ax, "Theoretical throat", (0.5 + leg * 0.3, leg * 0.3), (-3.2, 3.0))
    callout(ax, "Face", (mid[0] + 0.1, mid[1] + 0.1), (4.2, 3.3))
    callout(ax, "Toe", (0.5 + leg, 0), (4.4, 0.6))
    callout(ax, "Toe", (0.55, leg + 0.05), (2.4, 4.4))
    callout(ax, "Root", (0.5, 0), (-2.4, -1.8))
    ax.set_xlim(-5.3, 5.3)
    ax.set_ylim(-2.4, 5.2)
    clean(ax)
    return save(fig, "ch03-fillet-anatomy")


if __name__ == "__main__":
    for fn in (basic_joints, groove_anatomy, groove_types, fillet_anatomy):
        print(fn())
