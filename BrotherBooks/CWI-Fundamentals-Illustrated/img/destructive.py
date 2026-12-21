"""Chapter 7 — destructive testing diagrams (tensile, bend, impact, hardness, macroetch, break tests).

Run:  python3 img/destructive.py   ->  images/diagrams/ch07-*.png
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

from style import LINE, WELD_FILL, TITLE_SIZE, callout, clean, dim, metal, save, weld

PART = "#bdbdbd"   # machine / tooling parts
HAZ = "#e4e4e4"    # etched heat-affected zone tint
NOTE = 8.5         # small explanatory text


def _poly(ax, pts, fc="white", hatch=None, lw=LINE, z=2):
    ax.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor="black",
                         hatch=hatch, linewidth=lw, zorder=z))


def _save(fig, name):
    """Bring every label and leader arrow in front of the drawn parts, then save."""
    for ax in fig.axes:
        for t in ax.texts:
            t.set_zorder(10)
    save(fig, name)


def _title(ax, text):
    ax.set_title(text, fontsize=TITLE_SIZE, fontweight="bold")


def _note(ax, x, y, text, ha="center"):
    ax.text(x, y, text, ha=ha, va="center", fontsize=NOTE,
            bbox={"boxstyle": "round,pad=0.4", "fc": "white", "ec": "black", "lw": 0.8})


# ---------------------------------------------------------------- tensile
def _dogbone(ax, x0, hg=1.0, hr=0.6, grip=2.0, red=5.0, r=0.6, neck=False):
    """Plan view of a reduced-section tensile specimen (weld across the middle).

    With neck=True it is drawn necked and broken in two at mid-length.
    """
    th = np.linspace(0, np.pi / 2, 20)
    xa = x0 + grip                     # start of left shoulder
    xb = xa + r + red                  # start of right shoulder
    mid = xa + r + red / 2
    ry = hg - hr                       # shoulders curve inward (concave fillet)
    down = [(xa + r - r * np.cos(t), hg - ry * np.sin(t)) for t in th]
    up = [(xb + r * np.cos(t), hg - ry * np.sin(t)) for t in th][::-1]
    left = [(x0, hg)] + down
    right = up + [(xb + r + grip, hg)]
    if not neck:
        top = left + right
        _poly(ax, top + [(x, -y) for x, y in top[::-1]], hatch="////")
        return
    gap, wn = 0.35, 0.45 * hr          # fracture gap, half-width at the break
    lt = left + [(mid - 0.7, hr), (mid, wn)]
    rt = [(mid, wn), (mid + 0.7, hr)] + right
    _poly(ax, lt + [(x, -y) for x, y in lt[::-1]], hatch="////")
    rt = [(x + gap, y) for x, y in rt]
    _poly(ax, rt + [(x, -y) for x, y in rt[::-1]], hatch="////")


def tensile_specimen():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.6, 6.4))
    # before
    _dogbone(a1, 0)
    mid = 2.0 + 0.6 + 2.5
    a1.add_patch(Polygon([(mid - 0.35, 0.6), (mid + 0.35, 0.6), (mid + 0.35, -0.6),
                          (mid - 0.35, -0.6)], closed=True, facecolor=WELD_FILL,
                         edgecolor="black", linewidth=LINE, zorder=3))
    for gx in (mid - 2.0, mid + 2.0):
        a1.plot([gx, gx], [0.6, 0.85], color="black", lw=1.0)
    dim(a1, (mid - 2.0, 0.78), (mid + 2.0, 0.78))
    a1.text(mid, 1.0, "Gauge length (marked before the test)", ha="center", fontsize=9)
    callout(a1, "Grip end", (1.0, -0.6), (1.0, -1.6))
    callout(a1, "Reduced section", (mid - 1.4, -0.6), (mid - 1.6, -1.6))
    callout(a1, "Weld across the middle", (mid, -0.4), (mid + 1.9, -1.6))
    callout(a1, "Radius (shoulder)", (2.35, 0.8), (1.0, 1.65))
    a1.text(mid, 2.25, "Transverse tensile specimen (plan view)", ha="center",
            fontsize=TITLE_SIZE, fontweight="bold")
    a1.set_xlim(-0.5, 10.8)
    a1.set_ylim(-2.0, 2.5)
    clean(a1)
    # after
    _dogbone(a2, 0, neck=True)
    callout(a2, "Necking (local thinning)", (mid - 0.45, 0.42), (mid - 2.4, 1.55))
    callout(a2, "Fracture", (mid + 0.17, 0.0), (mid + 2.6, 1.55))
    a2.text(mid, 2.25, "After the test: necked and broken", ha="center",
            fontsize=TITLE_SIZE, fontweight="bold")
    _note(a2, mid, -1.75,
          "Tensile strength = maximum load ÷ original cross-sectional area\n"
          "Elongation % = (final gauge length − original gauge length) ÷ original gauge length × 100\n"
          "Reduction of area % = (original area − final area) ÷ original area × 100")
    a2.set_xlim(-0.5, 10.8)
    a2.set_ylim(-2.4, 2.5)
    clean(a2)
    fig.tight_layout()
    _save(fig, "ch07-tensile-specimen")


def stress_strain():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 4.6))
    # (a) mild steel with a distinct yield point (elastic slope exaggerated)
    x = [0, 1.0, 1.08, 1.25, 3.0]
    y = [0, 5.2, 4.7, 4.85, 4.75]
    xs = np.linspace(3.0, 7.0, 40)
    ys = 4.75 + (7.4 - 4.75) * np.sin((xs - 3.0) / 4.0 * np.pi / 2)
    xn = np.linspace(7.0, 9.0, 20)
    yn = 7.4 - 1.6 * ((xn - 7.0) / 2.0) ** 1.6
    a1.plot(x + list(xs) + list(xn), y + list(ys) + list(yn), color="black", lw=2)
    a1.plot([9.0], [yn[-1]], marker="x", color="black", ms=10, mew=2)
    callout(a1, "Upper yield point", (1.0, 5.2), (1.3, 6.6), ha="left")
    callout(a1, "Lower yield point\n(yield plateau)", (2.2, 4.8), (3.1, 3.2), ha="left")
    callout(a1, "Ultimate tensile\nstrength (peak)", (7.0, 7.4), (5.0, 8.6))
    callout(a1, "Fracture", (9.0, yn[-1]), (9.2, 4.0))
    a1.text(0.75, 1.6, "Elastic\nregion", fontsize=9, ha="left")
    a1.text(4.6, 5.3, "Strain hardening", fontsize=9, rotation=28)
    a1.text(7.4, 7.55, "Necking", fontsize=9)
    a1.set_title("(a) Low-carbon steel", fontsize=TITLE_SIZE, fontweight="bold")
    # (b) no sharp yield: 0.2% offset method
    xb = np.linspace(0, 9, 200)
    yb = 7.2 * (1 - np.exp(-xb * 5.0 / 7.2))          # smooth: no sharp yield point
    a2.plot(xb, yb, color="black", lw=2)
    a2.plot([0.6, 0.6 + 1.42], [0, 7.1], color="black", lw=1.2, ls="--")
    k = np.argmin(np.abs(yb - 5.0 * (xb - 0.6)))     # offset line meets the curve
    xi, yi = xb[k], yb[k]
    a2.plot([xi], [yi], "o", color="black", ms=6)
    callout(a2, "Yield strength\n(where the offset line\ncrosses the curve)", (xi, yi), (4.4, 3.4))
    callout(a2, "Line parallel to the elastic\nslope, offset by 0.2% strain", (1.84, 6.2),
            (3.6, 8.6))
    a2.annotate("", xy=(0.0, 0.25), xytext=(0.6, 0.25),
                arrowprops={"arrowstyle": "<|-|>", "lw": 0.9, "color": "black", "fc": "black"})
    a2.text(0.75, 0.25, "0.2%", ha="left", va="center", fontsize=8.5)
    a2.set_title("(b) No distinct yield point: 0.2% offset", fontsize=TITLE_SIZE,
                 fontweight="bold")
    for a in (a1, a2):
        a.set_xlim(0, 10)
        a.set_ylim(0, 9.5)
        a.set_xticks([])
        a.set_yticks([])
        a.set_xlabel("Strain (stretch)")
        a.set_ylabel("Stress (load ÷ area)")
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    fig.text(0.5, 0.01, "Schematic, not to scale: the elastic part is drawn wider than it really is.",
             ha="center", fontsize=8.5, style="italic")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    _save(fig, "ch07-stress-strain")


# ---------------------------------------------------------------- bend tests
R, TK = 1.0, 0.45   # plunger radius, specimen thickness


def _u_specimen(ax, cx, cy, legs=2.2, weld_on=True):
    """Specimen wrapped into a U around a plunger whose centre is (cx, cy)."""
    th = np.linspace(np.pi, 2 * np.pi, 60)
    outer = [(cx - R - TK, cy + legs)] + [(cx + (R + TK) * np.cos(t), cy + (R + TK) * np.sin(t))
                                           for t in th] + [(cx + R + TK, cy + legs)]
    inner = [(cx + R, cy + legs)] + [(cx + R * np.cos(t), cy + R * np.sin(t))
                                      for t in th[::-1]] + [(cx - R, cy + legs)]
    _poly(ax, outer + inner, hatch="////", z=3)
    if weld_on:
        tw = np.linspace(np.radians(258), np.radians(282), 12)
        w = [(cx + (R + TK) * np.cos(t), cy + (R + TK) * np.sin(t)) for t in tw]
        w += [(cx + R * np.cos(t), cy + R * np.sin(t)) for t in tw[::-1]]
        ax.add_patch(Polygon(w, closed=True, facecolor=WELD_FILL, edgecolor="black",
                             linewidth=LINE, zorder=4))


def _plunger(ax, cx, bottom_y):
    """Plunger with a rounded nose whose lowest point is bottom_y."""
    cy = bottom_y + R
    th = np.linspace(np.pi, 2 * np.pi, 40)
    pts = [(cx - R, cy + 3.0)] + [(cx + R * np.cos(t), cy + R * np.sin(t)) for t in th] + \
          [(cx + R, cy + 3.0)]
    ax.add_patch(Polygon(pts, closed=True, facecolor=PART, edgecolor="black", linewidth=LINE,
                         zorder=5))
    return cy


def _die(ax, cx, top=0.0):
    gap = R + TK + 0.12
    for s in (-1, 1):
        x_in, x_out = cx + s * gap, cx + s * (gap + 1.6)
        ax.add_patch(Polygon([(x_in, top - 0.25), (x_in, -3.6), (x_out, -3.6), (x_out, top),
                              (x_in + s * 0.25, top)], closed=True, facecolor=PART,
                             edgecolor="black", linewidth=LINE, zorder=1))
    ax.add_patch(Rectangle((cx - gap - 1.6, -4.1), 2 * (gap + 1.6), 0.5, facecolor=PART,
                           edgecolor="black", linewidth=LINE, zorder=1))


def guided_bend():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 5.6))
    # before
    _die(a1, 0)
    metal(a1, [(-3.6, 0), (3.6, 0), (3.6, TK), (-3.6, TK)])
    weld(a1, [(-0.22, 0), (0.22, 0), (0.22, TK), (-0.22, TK)])
    top = _plunger(a1, 0, TK + 0.9) + 3.0
    a1.annotate("", xy=(0, top), xytext=(0, top + 1.0),
                arrowprops={"arrowstyle": "-|>", "lw": 2, "color": "black", "fc": "black"})
    a1.text(0.25, top + 0.6, "Load", fontsize=9)
    callout(a1, "Plunger (mandrel)", (R * 0.9, TK + 2.4), (2.9, TK + 3.2))
    callout(a1, "Specimen\n(weld centered)", (-2.4, TK), (-3.4, 2.4))
    callout(a1, "Die", (2.6, -1.5), (3.9, -1.0), ha="left")
    _title(a1, "Before: specimen laid across the die")
    # after
    _die(a2, 0)
    cy = _plunger(a2, 0, -2.6)
    _u_specimen(a2, 0, cy, legs=2.4)
    callout(a2, "Outer (convex) surface\nis stretched: look here for\nopen cracks or other\ndiscontinuities",
            (0.55, cy - R - TK + 0.05), (3.9, -4.9), ha="center")
    callout(a2, "Weld at the bottom\nof the bend", (0, cy - R - 0.2), (-3.4, -4.9))
    _title(a2, "After: bent into a U around the plunger")
    for a in (a1, a2):
        a.set_xlim(-5.2, 5.6)
        a.set_ylim(-6.0, 7.2)
        clean(a)
    fig.tight_layout()
    _save(fig, "ch07-guided-bend")


def bend_specimens():
    fig, axes = plt.subplots(1, 3, figsize=(10.8, 4.6))
    titles = ["Face bend", "Root bend", "Side bend"]
    tens = ["Weld FACE on the outside", "Weld ROOT on the outside",
            "Cut SIDE (full weld\ncross-section) on the outside"]
    for a, t, s, kind in zip(axes, titles, tens, ("face", "root", "side")):
        # small U, schematic only
        cx, cy = 0, 2.6
        _u_specimen(a, cx, cy, legs=1.6, weld_on=True)
        a.text(0, cy - R - TK - 0.45, "outside of the bend (stretched)", ha="center",
               fontsize=8)
        # view of the stretched surface
        y0 = -2.6
        a.add_patch(Rectangle((-2.2, y0 - 0.8), 4.4, 1.6, facecolor="white", hatch="////",
                              edgecolor="black", linewidth=LINE))
        if kind == "face":
            weld(a, [(-0.6, y0 - 0.8), (0.6, y0 - 0.8), (0.6, y0 + 0.8), (-0.6, y0 + 0.8)])
        elif kind == "root":
            weld(a, [(-0.2, y0 - 0.8), (0.2, y0 - 0.8), (0.2, y0 + 0.8), (-0.2, y0 + 0.8)])
        else:   # the V profile: wide face at top, narrow root at bottom
            weld(a, [(-0.2, y0 - 0.8), (0.2, y0 - 0.8), (0.75, y0 + 0.8), (-0.75, y0 + 0.8)])
        a.text(0, y0 - 1.25, "What the inspector sees on\nthe stretched surface", ha="center",
               va="top", fontsize=8)
        a.text(0, 6.3, s, ha="center", fontsize=9.5)
        _title(a, t)
        a.set_xlim(-2.8, 2.8)
        a.set_ylim(-4.9, 7.0)
        clean(a)
    fig.tight_layout()
    _save(fig, "ch07-bend-specimens")


# ---------------------------------------------------------------- impact
def charpy():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.8, 5.2),
                                 gridspec_kw={"width_ratios": [1.0, 1.15]})
    # specimen (side view, not to scale)
    L, H, d = 5.5, 1.0, 0.2
    pts = [(0, 0), (L / 2 - d, 0), (L / 2, d), (L / 2 + d, 0), (L, 0), (L, H), (0, H)]
    _poly(a1, pts, hatch="////")
    dim(a1, (0, -0.85), (L, -0.85))
    a1.text(L / 4, -1.12, "55 mm long", ha="center", fontsize=9)
    dim(a1, (L + 0.3, 0), (L + 0.3, H))
    a1.text(L + 0.45, H / 2, "10 mm\nsquare", va="center", fontsize=9)
    callout(a1, "V-notch (45°, 2 mm deep)", (L / 2, d), (L * 0.72, -1.6))
    a1.annotate("", xy=(L / 2, H + 0.05), xytext=(L / 2, H + 1.0),
                arrowprops={"arrowstyle": "-|>", "lw": 2, "color": "black", "fc": "black"})
    a1.text(L / 2, H + 1.2, "Striker hits the face\nopposite the notch", ha="center",
            fontsize=9)
    for sx in (0.5, L - 0.5):
        a1.add_patch(Polygon([(sx - 0.22, -0.5), (sx + 0.22, -0.5), (sx, 0.0)],
                             closed=True, fc=PART, ec="black", lw=LINE))
    a1.text(L / 2, -2.4, "Supported at both ends, notch facing away from the striker",
            ha="center", fontsize=8.5)
    _title(a1, "Charpy V-notch specimen")
    a1.set_xlim(-0.6, 6.9)
    a1.set_ylim(-2.8, 3.2)
    clean(a1)
    # pendulum machine
    piv = (0, 4.0)
    a2.add_patch(Circle(piv, 0.15, fc="black"))
    a2.plot([-1.2, 1.2], [4.0, 4.0], color="black", lw=1.0)
    Lp = 3.5
    for ang, style, lab in ((-125, "-", "Start position"), (-90, ":", None), (-48, "--", None)):
        tx = piv[0] + Lp * np.cos(np.radians(ang))
        ty = piv[1] + Lp * np.sin(np.radians(ang))
        a2.plot([piv[0], tx], [piv[1], ty], color="black", lw=1.6, ls=style)
        a2.add_patch(Circle((tx, ty), 0.38, fc=PART if style == "-" else "white",
                            ec="black", lw=LINE, ls=style))
        if lab:
            a2.text(tx, ty + 0.65, lab, ha="center", fontsize=9)
    a2.text(2.9, 2.0, "Rise after breaking\nthe specimen", ha="left", fontsize=9)
    a2.add_patch(Rectangle((-0.35, 0.05), 0.7, 0.32, fc="white", hatch="////", ec="black",
                           lw=LINE))
    callout(a2, "Specimen on the anvil", (0.3, 0.2), (2.4, -0.4))
    a2.plot([-2.6, 2.6], [0.05, 0.05], color="black", lw=2)
    hs = piv[1] + Lp * np.sin(np.radians(-125))
    hr = piv[1] + Lp * np.sin(np.radians(-48))
    a2.plot([-4.0, -2.3], [hs, hs], color="black", lw=0.8, ls="--")
    a2.plot([2.3, 4.0], [hr, hr], color="black", lw=0.8, ls="--")
    _note(a2, 0, -1.4, "Energy absorbed = energy lost by the hammer\n(start height − rise height) × hammer weight")
    _title(a2, "Pendulum impact test")
    a2.set_xlim(-4.6, 4.8)
    a2.set_ylim(-2.2, 4.6)
    clean(a2)
    fig.tight_layout()
    _save(fig, "ch07-charpy")


def transition_curve():
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    t = np.linspace(-6, 6, 200)
    e = 1.0 + 7.0 / (1 + np.exp(-1.2 * t))
    ax.plot(t, e, color="black", lw=2.2)
    ax.axvline(0, color="black", lw=0.9, ls="--", ymax=0.88)
    ax.text(-5.6, 1.55, "Lower shelf: brittle\n(flat, shiny, crystalline fracture)", fontsize=9)
    ax.text(5.6, 8.45, "Upper shelf: ductile\n(dull, fibrous fracture, high energy)",
            fontsize=9, ha="right")
    ax.text(0.2, 4.15, "Transition region", fontsize=9, ha="left")
    ax.text(0, 9.55, "Transition temperature", ha="center", fontsize=9)
    ax.set_xlim(-6.2, 6.2)
    ax.set_ylim(0, 10)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("Test temperature  (colder  →  warmer)")
    ax.set_ylabel("Absorbed energy")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title("Ductile-to-brittle transition (carbon steel)", fontsize=TITLE_SIZE,
                 fontweight="bold", pad=22)
    fig.tight_layout()
    _save(fig, "ch07-transition-curve")


# ---------------------------------------------------------------- hardness
def hardness():
    fig, axes = plt.subplots(1, 3, figsize=(10.8, 5.0))
    for a in axes:
        a.add_patch(Rectangle((-2.0, -1.6), 4.0, 1.6, fc="white", hatch="////", ec="black",
                              lw=LINE))
    # Brinell: ball
    a = axes[0]
    a.add_patch(Polygon([(-0.9, 0.0), (0.9, 0.0)] + [(0.9 * np.cos(x), -0.35 * np.sin(x))
                        for x in np.linspace(0, np.pi, 30)], fc="white", ec="black", lw=LINE,
                        zorder=3))
    a.add_patch(Circle((0, 0.65), 1.0, fc=PART, ec="black", lw=LINE, zorder=4))
    callout(a, "Hardened steel or\ncarbide ball", (0.7, 1.2), (1.4, 2.45))
    a.add_patch(Circle((0, -3.2), 0.8, fc="white", ec="black", lw=LINE))
    dim(a, (-0.8, -3.2), (0.8, -3.2))
    a.text(0, -4.55, "Round impression:\nmeasure its DIAMETER", ha="center", va="top", fontsize=9)
    _title(a, "Brinell")
    # Vickers: square pyramid
    a = axes[1]
    a.add_patch(Polygon([(-0.55, 0.0), (0.55, 0.0), (0, -0.4)], fc="white", ec="black",
                        lw=LINE, zorder=3))
    a.add_patch(Polygon([(-0.55, 0.0), (0, -0.4), (0.55, 0.0), (0.55, 1.6), (-0.55, 1.6)],
                        fc=PART, ec="black", lw=LINE, zorder=4))
    a.text(0, 0.35, "136°", ha="center", fontsize=8.5, zorder=5)
    callout(a, "Diamond pyramid", (0.45, 1.0), (1.3, 2.45))
    sq = [(0, -2.4), (0.8, -3.2), (0, -4.0), (-0.8, -3.2)]
    a.add_patch(Polygon(sq, fc="white", ec="black", lw=LINE))
    a.plot([0, 0], [-2.4, -4.0], color="black", lw=0.7)
    a.plot([-0.8, 0.8], [-3.2, -3.2], color="black", lw=0.7)
    a.text(0, -4.55, "Square impression:\nmeasure both DIAGONALS", ha="center", va="top",
           fontsize=9)
    _title(a, "Vickers (microhardness)")
    # Rockwell: depth
    a = axes[2]
    a.add_patch(Polygon([(-0.5, 0.0), (0.5, 0.0), (0, -0.55)], fc="white", ec="black",
                        lw=LINE, zorder=3))
    a.add_patch(Polygon([(-0.5, 0.0), (0, -0.55), (0.5, 0.0), (0.5, 1.6), (-0.5, 1.6)],
                        fc=PART, ec="black", lw=LINE, zorder=4))
    a.text(0, 0.35, "120°", ha="center", fontsize=8.5, zorder=5)
    callout(a, "Diamond cone (or ball)", (0.45, 1.0), (1.3, 2.45))
    a.plot([2.0, 2.45], [0, 0], color="black", lw=0.8, ls="--")
    a.plot([0.15, 2.45], [-0.55, -0.55], color="black", lw=0.8, ls="--")
    dim(a, (2.3, 0.0), (2.3, -0.55))
    a.text(2.3, 0.08, "depth", fontsize=8.5, ha="center", va="bottom")
    a.text(0, -3.0, "Minor load, then major load:\nthe machine reads hardness\nfrom the DEPTH "
           "of penetration\n(no measuring of the impression)", ha="center", fontsize=9)
    _title(a, "Rockwell")
    for a in axes:
        a.set_xlim(-2.4, 2.6)
        a.set_ylim(-5.3, 3.0)
        clean(a)
    fig.tight_layout()
    _save(fig, "ch07-hardness")


# ---------------------------------------------------------------- macroetch
def macroetch():
    fig, ax = plt.subplots(figsize=(8.4, 5.6))
    t, Lw = 1.0, 2.0
    metal(ax, [(-5.0, -t), (5.0, -t), (5.0, 0), (-5.0, 0)])              # flange
    metal(ax, [(-0.5, 0), (0.5, 0), (0.5, 5.0), (-0.5, 5.0)])           # web
    # HAZ band (drawn first, under the weld)
    hz = [(0.5, Lw + 0.55), (0.5 + Lw + 0.55, 0), (0.5 + Lw + 0.55, -0.55), (0.3, -0.55),
          (0.05, -0.2), (0.05, Lw + 0.55)]
    ax.add_patch(Polygon(hz, closed=True, fc=HAZ, ec="black", lw=0.9, ls="--", zorder=3))
    # weld with penetration below the original surfaces
    wpts = [(0.5, Lw), (0.5 + Lw, 0), (0.5 + Lw - 0.1, -0.12), (1.4, -0.32), (0.6, -0.28),
            (0.32, 0.1), (0.32, Lw - 0.15)]
    ax.add_patch(Polygon(wpts, closed=True, fc=WELD_FILL, ec="black", lw=LINE, zorder=4))
    ax.plot([0.5, 0.5], [0, Lw], color="black", lw=0.8, ls=":", zorder=5)
    ax.plot([0.5, 0.5 + Lw], [0, 0], color="black", lw=0.8, ls=":", zorder=5)
    callout(ax, "Weld metal", (1.15, 0.6), (3.6, 2.6))
    callout(ax, "Fusion boundary", (0.35, 1.1), (-2.6, 2.6))
    callout(ax, "Heat-affected zone", (0.25, Lw + 0.35), (-2.6, 3.9))
    callout(ax, "Penetration below the\noriginal surface (dotted)", (1.4, -0.3), (3.4, -2.1))
    callout(ax, "Root", (0.5, 0.0), (-2.6, -2.1))
    _note(ax, 6.6, 4.4, "Cut across the weld,\nground smooth, then\netched with a mild acid\n"
          "to show the weld zones", ha="center")
    ax.set_title("Macroetch section of a fillet weld", fontsize=TITLE_SIZE, fontweight="bold")
    ax.set_xlim(-5.2, 8.6)
    ax.set_ylim(-2.7, 5.3)
    clean(ax)
    fig.tight_layout()
    _save(fig, "ch07-macroetch")


# ---------------------------------------------------------------- break tests
def break_tests():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.8, 5.0))
    # fillet weld break test
    metal(a1, [(-3.0, -0.6), (3.0, -0.6), (3.0, 0), (-3.0, 0)])
    metal(a1, [(-0.4, 0), (0.4, 0), (0.4, 4.0), (-0.4, 4.0)])
    weld(a1, [(0.4, 0.9), (1.3, 0), (0.4, 0)])
    a1.annotate("", xy=(0.45, 3.6), xytext=(-1.5, 3.6),
                arrowprops={"arrowstyle": "-|>", "lw": 2, "color": "black", "fc": "black"})
    a1.text(-1.6, 3.6, "Force", ha="right", va="center", fontsize=9)
    callout(a1, "Single fillet weld", (0.9, 0.35), (2.4, 1.8))
    callout(a1, "Root of the weld is\npulled open (tension)", (0.42, 0.03), (-1.9, 1.3))
    a1.text(0, -1.3, "Stem is pushed toward the weld until it breaks or bends flat;\n"
            "inspect the broken surface for fusion and porosity", ha="center", va="top",
            fontsize=8.5)
    _title(a1, "Fillet weld break test")
    a1.set_xlim(-3.4, 3.6)
    a1.set_ylim(-2.5, 4.6)
    clean(a1)
    # nick-break (plan view of a strip cut across a butt weld)
    metal(a2, [(-3.0, -1.0), (3.0, -1.0), (3.0, 1.0), (-3.0, 1.0)])
    weld(a2, [(-0.35, -1.0), (0.35, -1.0), (0.35, 1.0), (-0.35, 1.0)])
    for s in (1, -1):
        a2.add_patch(Polygon([(-0.08, s * 1.0), (0.08, s * 1.0), (0.08, s * 0.7),
                              (-0.08, s * 0.7)], closed=True, fc="white", ec="black",
                             lw=LINE, zorder=5))
    callout(a2, "Saw-cut notch", (0.08, 0.85), (1.9, 2.1))
    callout(a2, "Saw-cut notch", (0.08, -0.85), (1.9, -2.1))
    callout(a2, "Butt weld", (-0.3, 0.2), (-2.0, 2.1))
    a2.text(0, -2.8, "Strip is broken through the weld at the notches;\n"
            "the exposed weld metal is inspected for slag, porosity\nand lack of fusion",
            ha="center", va="top", fontsize=8.5)
    _title(a2, "Nick-break test (plan view)")
    a2.set_xlim(-3.4, 3.6)
    a2.set_ylim(-4.4, 2.8)
    clean(a2)
    fig.tight_layout()
    _save(fig, "ch07-break-tests")


FIGURES = [tensile_specimen, stress_strain, guided_bend, bend_specimens, charpy,
           transition_curve, hardness, macroetch, break_tests]

if __name__ == "__main__":
    for f in FIGURES:
        f()
    print(f"{len(FIGURES)} destructive-test figures written")
