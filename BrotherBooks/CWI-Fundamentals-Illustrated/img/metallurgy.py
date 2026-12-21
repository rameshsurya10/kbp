"""Chapter 5 — metallurgy & heat diagrams (weld zones, Fe-C diagram, crystal structures,
preheat cooling, PWHT cycle, hydrogen cracking, carbon equivalent).

Run:  python3 img/metallurgy.py   ->  images/diagrams/ch05-*.png
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

from style import LINE, TITLE_SIZE, WELD_FILL, callout, clean, save

NOTE = 8.5
CG, FG, IC = "#c4c4c4", "#dcdcdc", "#efefef"      # HAZ sub-zone tones (dark -> light)


def _save(fig, name):
    """Labels and leader arrows always on top of the drawn parts."""
    for ax in fig.axes:
        for t in ax.texts:
            t.set_zorder(10)
    save(fig, name)


def _note(ax, x, y, text, ha="center", size=NOTE):
    ax.text(x, y, text, ha=ha, va="center", fontsize=size,
            bbox={"boxstyle": "round,pad=0.45", "fc": "white", "ec": "black", "lw": 0.8})


def _graph(ax, xlabel, ylabel):
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def _f(c):
    return round(c * 9 / 5 + 32)


# ---------------------------------------------------------------- weld zones
T, HW_TOP, HW_BOT = 2.0, 1.5, 0.5        # plate thickness, weld half-widths (top/bottom)
X_EDGE = 4.6
# peak-temperature model (°F) outside the weld: 2700 at the fusion line, falling off
T_MELT, T_CG, T_A3, T_A1 = 2700, 2000, 1550, 1340
TAU = 2.0


def _dist(temp):
    """Distance beyond the mid-thickness fusion line at which the peak temperature = temp."""
    return TAU * np.log((T_MELT - 70) / (temp - 70))


def _vee(ax, d, fc, z):
    """Single-V outline grown outward by d (a HAZ band edge), clipped to the plate."""
    pts = [(-(HW_BOT + d), 0), (HW_BOT + d, 0), (HW_TOP + d, T), (-(HW_TOP + d), T)]
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec="black", lw=0.9, ls="--", zorder=z))


def weld_zones():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.4, 7.6), sharex=True,
                                 gridspec_kw={"height_ratios": [1.05, 1.2]})
    a1.add_patch(Rectangle((-X_EDGE, 0), 2 * X_EDGE, T, fc="white", hatch="////", ec="black",
                           lw=LINE, zorder=1))
    d_cg, d_fg, d_ic = _dist(T_CG), _dist(T_A3), _dist(T_A1)
    _vee(a1, d_ic, IC, 2)
    _vee(a1, d_fg, FG, 3)
    _vee(a1, d_cg, CG, 4)
    a1.add_patch(Polygon([(-HW_BOT, 0), (HW_BOT, 0), (HW_TOP, T), (-HW_TOP, T)], closed=True,
                         fc=WELD_FILL, ec="black", lw=LINE, zorder=5))
    a1.add_patch(Rectangle((-X_EDGE, 0), 2 * X_EDGE, T, fc="none", ec="black", lw=LINE,
                           zorder=6))
    a1.text(0, T / 2, "Weld\nmetal", ha="center", va="center", fontsize=9)
    ym = T / 2
    xm = (HW_TOP + HW_BOT) / 2
    callout(a1, "Coarse-grain HAZ", (xm + d_cg / 2, ym), (2.2, T + 1.1))
    callout(a1, "Fine-grain HAZ", (xm + (d_cg + d_fg) / 2, ym + 0.3), (3.9, T + 0.55))
    callout(a1, "Intercritical HAZ", (xm + (d_fg + d_ic) / 2, ym - 0.35), (4.1, -0.75))
    callout(a1, "Unaffected base metal", (-3.9, 0.5), (-3.0, -0.75))
    callout(a1, "Fusion line", (-xm, ym), (-2.4, T + 0.8))
    a1.set_title("Zones of a single-pass weld (cross-section)", fontsize=TITLE_SIZE,
                 fontweight="bold")
    a1.set_ylim(-1.2, T + 1.5)
    a1.axis("off")                       # aspect left free so x lines up with the graph
    # peak temperature curve, sharing the same x scale
    x = np.linspace(-X_EDGE, X_EDGE, 600)
    beyond = np.abs(x) - xm
    peak = np.where(beyond <= 0, T_MELT + 250 * (1 - (np.abs(x) / xm) ** 2),
                    70 + (T_MELT - 70) * np.exp(-beyond / TAU))
    a2.plot(x, peak, color="black", lw=2.2)
    a2.axhline(T_MELT, color="black", lw=0.8, ls="--")
    a2.text(-X_EDGE + 0.05, T_MELT + 45, "Melting (about 2700°F / 1480°C)", fontsize=8.5,
            va="bottom")
    for temp, lab in ((T_CG, "Grain coarsening: well above A3"),
                      (T_A3, "Upper critical, A3 (varies with carbon)"),
                      (T_A1, "Lower critical, A1 (about 1340°F / 727°C)")):
        a2.axhline(temp, color="black", lw=0.8, ls="--")
        a2.text(0, temp + 25 if temp != T_A1 else temp - 35, lab, fontsize=8.5,
                ha="center", va="bottom" if temp != T_A1 else "top")
    for d in (0, d_cg, d_fg, d_ic):
        for sgn in (-1, 1):
            a2.axvline(sgn * (xm + d), color="black", lw=0.6, ls=":")
    a2.set_ylim(0, 3100)
    a2.set_xlim(-X_EDGE - 0.1, X_EDGE + 0.1)
    _graph(a2, "Distance from the weld centerline", "Peak temperature reached")
    a2.set_title("Peak temperature during welding sets each zone", fontsize=TITLE_SIZE,
                 fontweight="bold")
    fig.text(0.5, 0.01, "Schematic: zone widths are exaggerated for clarity.", ha="center",
             fontsize=8.5, style="italic")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    _save(fig, "ch05-weld-zones")


# ---------------------------------------------------------------- iron-carbon diagram
def iron_carbon():
    fig, ax = plt.subplots(figsize=(8.4, 6.4))
    k = lambda a, b, n=30: (np.linspace(a[0], b[0], n), np.linspace(a[1], b[1], n))  # noqa: E731
    # A3: curved from pure iron (912) to the eutectoid (0.77, 727)
    c = np.linspace(0, 0.77, 40)
    ax.plot(c, 912 - 185 * (c / 0.77) ** 0.85, color="black", lw=2)
    ax.plot(*k((0.77, 727), (2.11, 1148)), color="black", lw=2)            # Acm
    ax.plot([0.02, 2.2], [727, 727], color="black", lw=2)                    # A1
    ax.plot([0, 0.02], [912, 727], color="black", lw=1.2)                    # ferrite limit
    ax.plot(*k((0, 1538), (2.2, 1375)), color="black", lw=2)                 # liquidus
    ax.plot([0, 0.17, 2.11], [1538, 1495, 1148], color="black", lw=2)       # solidus
    ax.plot([2.11, 2.2], [1148, 1148], color="black", lw=2)
    ax.plot([0.77], [727], "o", color="black", ms=7)
    ax.add_patch(Rectangle((0.05, 560), 0.25, 1040, fc="#e6e6e6", ec="none", zorder=0))
    lab = {"Liquid": (1.1, 1560), "Liquid + austenite": (1.45, 1330),
           "Austenite (γ)\nFCC": (0.85, 1030), 
           "Austenite +\ncementite": (1.7, 860), "Ferrite + pearlite": (0.45, 640),
           "Pearlite + cementite": (1.5, 640)}
    ax.text(0.2, 762, "Ferrite + austenite", ha="center", va="center", fontsize=8)
    for t, (x, y) in lab.items():
        ax.text(x, y, t, ha="center", va="center", fontsize=9.5)
    callout(ax, "Eutectoid: 0.77% C, 727°C (1341°F)\nAustenite → pearlite on cooling",
            (0.77, 727), (1.55, 470))
    ax.text(0.175, 1585, "Most structural\nsteels", ha="center", fontsize=8, va="bottom")
    ax.text(0.95, 740, "A1", fontsize=9, va="bottom")
    ax.text(0.5, 812, "A3", fontsize=9, rotation=-17)
    ax.text(1.45, 950, "Acm", fontsize=9, rotation=36)
    ax.set_xlim(0, 2.2)
    ax.set_ylim(400, 1700)
    ax.set_xlabel("Carbon content (% by weight)")
    ax.set_ylabel("Temperature (°C)")
    sec = ax.secondary_yaxis("right", functions=(lambda c_: c_ * 9 / 5 + 32,
                                                 lambda f: (f - 32) * 5 / 9))
    sec.set_ylabel("Temperature (°F)")
    for s in ("top",):
        ax.spines[s].set_visible(False)
    ax.set_title("Iron–carbon diagram, steel portion (simplified)", fontsize=TITLE_SIZE,
                 fontweight="bold")
    fig.text(0.5, 0.01, "Simplified: the high-temperature delta-ferrite region is not shown.",
             ha="center", fontsize=8.5, style="italic")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    _save(fig, "ch05-iron-carbon")


# ---------------------------------------------------------------- crystal structures
def _proj(p):
    x, y, z = p
    return (x + 0.42 * z, y + 0.32 * z)


def _cube(ax, ox, atoms):
    corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    for a in corners:
        for b in corners:
            if sum(abs(i - j) for i, j in zip(a, b)) == 1 and a < b:
                hidden = (0, 0, 1) in (a, b)          # back-bottom-left corner is unseen
                pa, pb = _proj(a), _proj(b)
                ax.plot([ox + pa[0] * 3, ox + pb[0] * 3], [pa[1] * 3, pb[1] * 3],
                        color="black", lw=1.0, ls="--" if hidden else "-", zorder=1)
    for p, fc in sorted(atoms, key=lambda a: -a[0][2]):      # back atoms first
        q = _proj(p)
        ax.add_patch(Circle((ox + q[0] * 3, q[1] * 3), 0.26, fc=fc, ec="black", lw=1.1,
                            zorder=3))


def crystal_structures():
    fig, ax = plt.subplots(figsize=(9.0, 4.4))
    corners = [((x, y, z), "#d0d0d0") for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    bcc = corners + [((0.5, 0.5, 0.5), "#303030")]
    faces = [(0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5),
             (1, 0.5, 0.5)]
    fcc = corners + [(f, "#7a7a7a") for f in faces]
    _cube(ax, 0, bcc)
    _cube(ax, 6.2, fcc)
    ax.text(2.1, -0.75, "Body-centered cubic (BCC)", ha="center", fontsize=10.5,
            fontweight="bold")
    ax.text(2.1, -1.35, "One atom at each corner + one in the center\n"
            "Ferrite: iron at room temperature", ha="center", va="top", fontsize=9)
    ax.text(8.3, -0.75, "Face-centered cubic (FCC)", ha="center", fontsize=10.5,
            fontweight="bold")
    ax.text(8.3, -1.35, "One atom at each corner + one in each face\n"
            "Austenite: iron at high temperature;\nalso austenitic stainless steel",
            ha="center", va="top", fontsize=9)
    ax.set_xlim(-0.8, 10.8)
    ax.set_ylim(-3.2, 4.4)
    clean(ax)
    fig.tight_layout()
    _save(fig, "ch05-crystal-structures")


# ---------------------------------------------------------------- preheat
def preheat_cooling():
    fig, ax = plt.subplots(figsize=(8.4, 5.0))
    t = np.linspace(0, 60, 400)
    tau, peak = 9.0, 2600
    hi, lo = 1470, 930                                    # 800 °C and 500 °C in °F
    ax.axhspan(lo, hi, color="#e8e8e8", zorder=0)
    ax.text(58, (hi + lo) / 2, "Critical cooling range\n800–500°C (1470–930°F)",
            ha="right", va="center", fontsize=9)
    for amb, ls, lab in ((70, "-", "No preheat (plate at 70°F)"),
                         (300, "--", "Preheated to 300°F")):
        y = amb + (peak - amb) * np.exp(-t / tau)
        ax.plot(t, y, color="black", lw=2.2, ls=ls, label=lab)
        t1 = tau * np.log((peak - amb) / (hi - amb))
        t2 = tau * np.log((peak - amb) / (lo - amb))
        yy = 2150 if amb == 70 else 2450
        ax.annotate("", xy=(t1, yy), xytext=(t2, yy),
                    arrowprops={"arrowstyle": "<|-|>", "lw": 0.9, "color": "black",
                                "fc": "black"})
        for tt in (t1, t2):
            ax.plot([tt, tt], [lo if tt == t2 else hi, yy], color="black", lw=0.6, ls=":")
        ax.text((t1 + t2) / 2, yy + 60, "slower" if amb == 300 else "fast", ha="center",
                fontsize=8.5)
    ax.legend(loc="upper right", frameon=False, fontsize=9)
    _note(ax, 33, 1900, "Preheat slows cooling through the critical range:\n"
          "softer HAZ, and more time for hydrogen to escape")
    ax.set_xlim(0, 60)
    ax.set_ylim(0, 2800)
    _graph(ax, "Time after the arc passes", "Temperature at the HAZ")
    ax.set_title("Why preheat helps: weld cooling curves", fontsize=TITLE_SIZE,
                 fontweight="bold")
    fig.tight_layout()
    _save(fig, "ch05-preheat-cooling")


# ---------------------------------------------------------------- PWHT
def pwht_cycle():
    fig, ax = plt.subplots(figsize=(8.4, 4.8))
    xs = [0, 1.0, 4.0, 7.0, 10.0, 10.0, 11.5]
    ys = [70, 600, 1150, 1150, 600, 600, 150]
    ax.plot(xs[:5], ys[:5], color="black", lw=2.4)
    ax.plot([10.0, 11.0, 12.0], [600, 300, 150], color="black", lw=2.0, ls="--")
    ax.axhline(1340, color="black", lw=0.9, ls="--")
    ax.text(0.1, 1360, "Lower critical temperature (A1): stay below it", fontsize=8.5,
            va="bottom")
    ax.axhline(600, color="black", lw=0.6, ls=":")
    ax.text(5.5, 620, "Above this line, heating and cooling rates are controlled", fontsize=8,
            ha="center", va="bottom")
    callout(ax, "Controlled\nheating rate", (2.5, 875), (1.4, 1650))
    callout(ax, "Holding (soak) time\nat temperature", (5.5, 1150), (5.5, 1650))
    callout(ax, "Controlled\ncooling rate", (8.5, 875), (9.6, 1650))
    callout(ax, "Still-air cooling", (11.0, 300), (11.6, 900))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 1900)
    _graph(ax, "Time", "Temperature")
    ax.set_title("Postweld heat treatment (stress relief) cycle", fontsize=TITLE_SIZE,
                 fontweight="bold")
    fig.text(0.5, 0.01, "Purpose: relax residual stresses and temper a hard HAZ. "
             "Actual rates, temperatures and times come from the governing code and WPS.",
             ha="center", fontsize=8.5, style="italic")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    _save(fig, "ch05-pwht-cycle")


# ---------------------------------------------------------------- hydrogen cracking
def hydrogen_cracking():
    fig, ax = plt.subplots(figsize=(9.4, 5.4))
    for (cx, cy), lab, (tx, ty) in (((0, 0.75), "Hydrogen in the weld", (0, 2.12)),
                                    ((-0.75, -0.55), "Hard, crack-sensitive\nmicrostructure",
                                     (-2.0, -1.9)),
                                    ((0.75, -0.55), "Tensile (residual)\nstress",
                                     (2.0, -1.9))):
        ax.add_patch(Circle((cx, cy), 1.25, fc="none", ec="black", lw=LINE))
        ax.text(tx, ty, lab, ha="center", va="bottom" if ty > 0 else "top", fontsize=10)
    ax.add_patch(Circle((0, -0.12), 0.48, fc="#9a9a9a", ec="black", lw=LINE))
    ax.text(0, -0.12, "Cold\ncrack", ha="center", va="center", fontsize=9, fontweight="bold")
    ax.text(0, -2.85, "All three together (near room temperature) cause hydrogen cracking.\n"
            "It can appear hours or even days after welding (delayed cracking).",
            ha="center", va="top", fontsize=9)
    _note(ax, 4.6, 0.1, "Ways to prevent it\n\n"
          "• Low-hydrogen process or electrodes,\n  kept dry as the maker requires\n"
          "• Clean, dry joint (no oil, rust, moisture)\n"
          "• Preheat and controlled cooling\n"
          "• Post-heating to drive hydrogen out\n"
          "• Lower restraint and residual stress", ha="left", size=9)
    ax.set_title("Hydrogen-induced (cold) cracking: three conditions", fontsize=TITLE_SIZE,
                 fontweight="bold")
    ax.set_xlim(-3.6, 9.0)
    ax.set_ylim(-3.9, 2.8)
    clean(ax)
    fig.tight_layout()
    _save(fig, "ch05-hydrogen-cracking")


# ---------------------------------------------------------------- carbon equivalent
def carbon_equivalent():
    fig, ax = plt.subplots(figsize=(9.0, 5.0))
    ax.text(5, 4.55, "CE  =  C  +  Mn/6  +  (Cr + Mo + V)/5  +  (Ni + Cu)/15", ha="center",
            fontsize=13, fontweight="bold",
            bbox={"boxstyle": "round,pad=0.6", "fc": "white", "ec": "black", "lw": 1.2})
    ax.text(5, 3.75, "Carbon equivalent (IIW formula); element amounts in % by weight",
            ha="center", fontsize=9, style="italic")
    _note(ax, 5, 2.35,
          "Example steel: C 0.20, Mn 1.20, Cr 0.10, Mo 0.05, V 0, Ni 0.10, Cu 0.15\n"
          "CE = 0.20 + 1.20/6 + (0.10 + 0.05 + 0)/5 + (0.10 + 0.15)/15\n"
          "CE = 0.20 + 0.20 + 0.03 + 0.017 = 0.447  ≈  0.45", size=9.5)
    grad = np.linspace(0, 1, 256).reshape(1, -1)
    ax.imshow(grad, extent=(1, 9, 0.45, 0.95), cmap="Greys", vmin=-0.15, vmax=1.15,
              aspect="auto", zorder=1)
    ax.add_patch(Rectangle((1, 0.45), 8, 0.5, fc="none", ec="black", lw=LINE, zorder=2))
    ax.text(1, 0.2, "Lower CE", ha="left", va="top", fontsize=9.5, fontweight="bold")
    ax.text(1, -0.15, "easier to weld, softer HAZ,\nless need for preheat", ha="left",
            va="top", fontsize=9)
    ax.text(9, 0.2, "Higher CE", ha="right", va="top", fontsize=9.5, fontweight="bold")
    ax.text(9, -0.15, "harder HAZ, higher cracking risk,\nmore preheat and care needed",
            ha="right", va="top", fontsize=9)
    ax.set_xlim(0, 10)
    ax.set_ylim(-1.2, 5.2)
    ax.axis("off")
    ax.set_title("Carbon equivalent: one number for hardenability", fontsize=TITLE_SIZE,
                 fontweight="bold")
    fig.tight_layout()
    _save(fig, "ch05-carbon-equivalent")


FIGURES = [weld_zones, iron_carbon, crystal_structures, preheat_cooling, pwht_cycle,
           hydrogen_cracking, carbon_equivalent]

if __name__ == "__main__":
    for f in FIGURES:
        f()
    print(f"{len(FIGURES)} metallurgy figures written")
