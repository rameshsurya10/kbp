"""Chapter 10 — in-process monitoring (PS-1 Sections 5 and 10).

Run:  python3 img/inprocess.py   ->  images/diagrams/ch10-*.png
Worked numbers are computed from the constants below so the figure text is always right.
"""
from fractions import Fraction as F

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

from drill_kit import LABEL_SIZE, arrow, box, frac
from style import LINE, WELD_FILL, callout, clean, dim, metal, save, weld

TEACH_W = 6.8

# PS-1 5.2: distance from the joint for the temperature reading
PREHEAT_DIST = F(3)
PREHEAT_T = F(3, 2)       # thickest plate PS-1 covers (1.1)

# Travel-speed example
TRAVEL_LEN = 10.0         # in. between the start and stop marks
TRAVEL_SEC = 120          # seconds on the stopwatch

# Heat-input example (Exhibit B-2, fill passes)
HI_V, HI_A, HI_S = 24, 125, 5.0
WPS01_MAX_HI = 45.0       # Exhibit B-1


def heat_input(volts, amps, speed):
    """PS-1 10.4: kJ/in. = V x A x 60 / (S x 1000)."""
    return volts * amps * 60 / (speed * 1000)


def preheat_location():
    fig, ax = plt.subplots(figsize=(TEACH_W, 3.4))
    t = float(PREHEAT_T)
    d = max(PREHEAT_DIST, PREHEAT_T)
    half_gap = 0.5
    # two plates with a single-V groove, section view
    metal(ax, [(-5.0, 0), (-half_gap, 0), (-0.12, t * 0.75), (-0.12, t), (-5.0, t)][::-1])
    metal(ax, [(5.0, 0), (half_gap, 0), (0.12, t * 0.75), (0.12, t), (5.0, t)])
    weld(ax, [(-half_gap, 0), (half_gap, 0), (0.12, t * 0.75), (0.12, t), (-0.12, t),
              (-0.12, t * 0.75)])
    for side in (-1, 1):
        xm = side * (half_gap + float(d))
        ax.add_patch(Circle((xm, -0.12), 0.12, fc="black"))
        ax.plot([xm, xm], [-0.12, -0.9], color="black", lw=1.0)
        dim(ax, (side * half_gap, -0.6), (xm, -0.6))
        ax.text((side * half_gap + xm) / 2, -0.7, f"{frac(d)} in.", ha="center", va="top",
                fontsize=LABEL_SIZE + 0.5, fontweight="bold")
    callout(ax, "measure here\n(both sides)", (-(half_gap + float(d)), -0.24), (-4.6, -1.7),
            ha="left")
    callout(ax, f"thickness {frac(PREHEAT_T)} in.", (4.5, t / 2), (5.9, t + 0.9))
    ax.text(0, t + 0.35, "joint", ha="center", va="bottom", fontsize=LABEL_SIZE)
    ax.text(-5.0, -2.35, "PS-1 5.2: on the base metal 3 in. from the joint, or a distance equal "
            "to the thickness if that is greater,\nbefore the arc is started. PS-1 stops at "
            "1-1/2 in. thick, so under PS-1 the distance is always 3 in.",
            ha="left", va="top", fontsize=LABEL_SIZE)
    ax.set_xlim(-5.3, 6.8)
    ax.set_ylim(-3.2, t + 1.3)
    clean(ax)
    save(fig, "ch10-preheat-location")


def temp_crayon():
    fig, axs = plt.subplots(1, 2, figsize=(TEACH_W, 2.9))
    cases = [(False, "Mark stays dry and chalky:\nplate is BELOW the crayon rating"),
             (True, "Mark melts to a wet, glossy smear:\nplate is AT or ABOVE the rating")]
    for ax, (melted, txt) in zip(axs, cases):
        ax.add_patch(Rectangle((0, 0), 6, 2.6, fc="white", ec="black", lw=LINE))
        ax.add_patch(Rectangle((2.85, 0), 0.3, 2.6, fc=WELD_FILL, ec="black", lw=1.0))
        if melted:
            ax.add_patch(Polygon([(4.0, 1.0), (4.9, 1.1), (5.0, 1.45), (4.05, 1.4)],
                                 closed=True, fc="#4a4a4a", ec="black", lw=0.8))
        else:
            for k in range(5):
                ax.plot([4.0 + 0.2 * k, 4.12 + 0.2 * k], [1.0, 1.45], color="#8a8a8a", lw=2.2)
        # crayon stick
        ax.add_patch(Polygon([(4.55, 1.6), (4.75, 1.6), (5.75, 2.9), (5.55, 3.0)], closed=True,
                             fc="white", ec="black", lw=1.0))
        ax.text(5.95, 2.3, "150°F\ncrayon", ha="left", va="center", fontsize=LABEL_SIZE)
        ax.text(3.0, -0.25, txt, ha="center", va="top", fontsize=LABEL_SIZE)
        ax.text(3.0, 2.7, "joint", ha="center", va="bottom", fontsize=LABEL_SIZE)
        ax.set_xlim(-0.2, 7.4)
        ax.set_ylim(-1.1, 3.15)
        clean(ax)
    fig.text(0.5, 0.0, "Minimum preheat: use a crayon rated at the minimum - it must melt.\n"
             "Maximum interpass: use one rated at the maximum - it must NOT melt.",
             ha="center", va="bottom", fontsize=LABEL_SIZE)
    save(fig, "ch10-temp-crayon")


def travel_speed():
    fig, ax = plt.subplots(figsize=(TEACH_W, 3.4))
    ax.add_patch(Rectangle((0, 0.9), 12, 0.6, fc=WELD_FILL, ec="black", lw=LINE))
    ax.add_patch(Rectangle((0, 0), 12, 0.9, fc="#f4f4f4", ec="black", lw=0.9))
    ax.add_patch(Rectangle((0, 1.5), 12, 0.7, fc="#f4f4f4", ec="black", lw=0.9))
    for x, lab in ((1.0, "START mark:\nclock on"), (1.0 + TRAVEL_LEN, "STOP mark:\nclock off")):
        ax.plot([x, x], [0, 2.2], color="black", lw=2.0)
        ax.text(x, 2.35, lab, ha="center", va="bottom", fontsize=LABEL_SIZE)
    dim(ax, (1.0, 0.62), (1.0 + TRAVEL_LEN, 0.62))
    ax.text(1.0 + TRAVEL_LEN / 2, 0.45, f"measured length {TRAVEL_LEN:g} in.", ha="center",
            va="top", fontsize=LABEL_SIZE + 0.5)
    # stopwatch
    ax.add_patch(Circle((13.6, 1.2), 0.75, fc="white", ec="black", lw=LINE))
    ax.add_patch(Rectangle((13.5, 1.95), 0.2, 0.2, fc="black"))
    m, s = divmod(TRAVEL_SEC, 60)
    ax.text(13.6, 1.2, f"{m}:{s:02d}", ha="center", va="center", fontsize=LABEL_SIZE + 2,
            fontweight="bold")
    speed = TRAVEL_LEN / (TRAVEL_SEC / 60)
    ax.text(0, -0.45, f"Travel speed = length / time = {TRAVEL_LEN:g} in. / "
            f"{TRAVEL_SEC / 60:g} min = {speed:.1f} in./min",
            ha="left", va="top", fontsize=LABEL_SIZE + 1, fontweight="bold")
    ax.text(0, -1.05, "Time in seconds? Divide by 60 first. Then compare with the WPS travel "
            "speed range (PS-1 10.3).", ha="left", va="top", fontsize=LABEL_SIZE)
    ax.set_xlim(-0.3, 14.6)
    ax.set_ylim(-1.6, 3.3)
    clean(ax)
    save(fig, "ch10-travel-speed")
    return speed


def _meter(ax, xy, reading, unit):
    x, y = xy
    ax.add_patch(FancyBboxPatch((x - 0.8, y - 0.55), 1.6, 1.1,
                                boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc="white", ec="black", lw=LINE))
    ax.add_patch(Rectangle((x - 0.62, y - 0.05), 1.24, 0.45, fc="#e8e8e8", ec="black", lw=0.8))
    ax.text(x, y + 0.17, f"{reading} {unit}", ha="center", va="center",
            fontsize=LABEL_SIZE + 1, fontweight="bold")


def amp_volt_check():
    fig, ax = plt.subplots(figsize=(TEACH_W, 4.0))
    # power source
    ax.add_patch(Rectangle((0, 1.0), 1.8, 2.0, fc="#e4e4e4", ec="black", lw=LINE))
    ax.text(0.9, 2.0, "welding\npower\nsource", ha="center", va="center", fontsize=LABEL_SIZE)
    # work piece
    metal(ax, [(6.2, 0.3), (9.4, 0.3), (9.4, 0.8), (6.2, 0.8)])
    # electrode cable to holder
    ax.plot([1.8, 4.0, 6.4, 7.4], [2.6, 2.6, 3.0, 2.7], color="black", lw=3)
    ax.add_patch(Polygon([(7.3, 2.75), (7.75, 2.45), (7.85, 2.55), (7.4, 2.85)], closed=True,
                         fc="black"))
    ax.plot([7.8, 8.0], [2.5, 0.85], color="black", lw=2)  # electrode
    ax.add_patch(Polygon([(7.9, 0.82), (8.1, 0.82), (8.0, 0.95)], closed=True, fc=WELD_FILL,
                         ec="black"))
    # work cable
    ax.plot([1.8, 4.0, 6.0, 6.3], [1.3, 1.3, 0.55, 0.55], color="black", lw=3)
    ax.add_patch(Rectangle((6.2, 0.45), 0.3, 0.25, fc="#666666", ec="black"))
    # clamp ammeter round the electrode cable
    ax.add_patch(Circle((3.0, 2.6), 0.32, fc="none", ec="black", lw=2.2))
    ax.plot([3.0, 3.0], [2.92, 3.45], color="black", lw=1.0)
    _meter(ax, (3.0, 4.0), HI_A, "A")
    ax.text(3.0, 4.75, "clamp (tong) ammeter:\njaws around ONE lead", ha="center",
            va="bottom", fontsize=LABEL_SIZE)
    # voltmeter leads: holder and work, close to the arc
    _meter(ax, (9.4, 3.3), HI_V, "V")
    ax.plot([8.75, 7.65], [2.95, 2.75], color="black", lw=0.9, ls="--")
    ax.plot([10.0, 10.0, 9.2], [2.75, 0.9, 0.7], color="black", lw=0.9, ls="--")
    ax.text(9.4, 4.0, "voltmeter: one lead at the\nholder, one on the work,\nas near "
            "the arc as practical", ha="center", va="bottom", fontsize=LABEL_SIZE)
    ax.text(0, -0.15, "Read both while the arc is burning and compare with the WPS ranges "
            "(PS-1 10.3).\nVoltage read at the machine terminals includes cable drop and "
            "reads higher.", ha="left", va="top", fontsize=LABEL_SIZE)
    ax.set_xlim(-0.2, 10.9)
    ax.set_ylim(-1.0, 5.6)
    clean(ax)
    save(fig, "ch10-amp-volt-check")


def heat_input_fig():
    hi = heat_input(HI_V, HI_A, HI_S)
    fig, ax = plt.subplots(figsize=(TEACH_W, 3.8))
    ax.text(0, 4.3, "Heat input (kJ/in.)  =", ha="left", va="center", fontsize=LABEL_SIZE + 2,
            fontweight="bold")
    ax.text(5.6, 4.62, "volts  x  amps  x  60", ha="center", va="center",
            fontsize=LABEL_SIZE + 2)
    ax.plot([3.7, 7.5], [4.3, 4.3], color="black", lw=1.2)
    ax.text(5.6, 3.98, "travel speed (in./min)  x  1,000", ha="center", va="center",
            fontsize=LABEL_SIZE + 2)
    ax.text(7.8, 4.3, "PS-1 10.4", ha="left", va="center", fontsize=LABEL_SIZE,
            fontstyle="italic")
    box(ax, (1.2, 2.6), f"{HI_V} V", 1.6, 0.7)
    box(ax, (3.2, 2.6), f"{HI_A} A", 1.6, 0.7)
    box(ax, (5.2, 2.6), f"{HI_S:g} in./min", 1.9, 0.7)
    ax.text(8.0, 2.6, "Exhibit B-2,\nfill passes", ha="center", va="center",
            fontsize=LABEL_SIZE)
    top = HI_V * HI_A * 60
    bot = HI_S * 1000
    ax.text(0, 1.55, f"= ({HI_V} x {HI_A} x 60) / ({HI_S:g} x 1,000) = {top:,} / "
            f"{bot:,.0f} = {hi:.1f} kJ/in.", ha="left", va="center", fontsize=LABEL_SIZE + 1.5,
            fontweight="bold")
    ax.text(0, 0.8, f"WPS-01 maximum is {WPS01_MAX_HI:g} kJ/in. (Exhibit B-1):  {hi:.1f} is "
            f"{'not more than' if hi <= WPS01_MAX_HI else 'MORE than'} the maximum -> "
            f"{'acceptable' if hi <= WPS01_MAX_HI else 'not acceptable'}.",
            ha="left", va="center", fontsize=LABEL_SIZE + 0.5)
    ax.text(0, 0.2, "Slower travel or more amps/volts = more heat input.", ha="left",
            va="center", fontsize=LABEL_SIZE, fontstyle="italic")
    arrow(ax, (1.2, 2.25), (1.2, 1.8))
    arrow(ax, (3.2, 2.25), (3.2, 1.8))
    arrow(ax, (5.2, 2.25), (5.2, 1.8))
    ax.set_xlim(-0.1, 9.3)
    ax.set_ylim(-0.1, 4.9)
    clean(ax)
    save(fig, "ch10-heat-input")
    return hi


def main():
    preheat_location()
    temp_crayon()
    speed = travel_speed()
    amp_volt_check()
    hi = heat_input_fig()
    assert abs(hi - 36.0) < 1e-9, hi
    assert abs(speed - 5.0) < 1e-9, speed
    print(f"ok: 5 figures; heat input {hi:.1f} kJ/in., travel {speed:.1f} in./min")


if __name__ == "__main__":
    main()
