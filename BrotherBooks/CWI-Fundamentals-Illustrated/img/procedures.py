"""Chapter 9 — procedure & welder qualification diagrams (concepts only, no code text).

Run:  python3 img/procedures.py   ->  images/diagrams/ch09-*.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

from style import WELD_FILL, save

GRAY = "#e6e6e6"


def _save(fig, name):
    for ax in fig.axes:
        for t in ax.texts:
            t.set_zorder(10)
    save(fig, name)


def _box(ax, x, y, w, h, text, fc="white", bold=False, size=9.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fc, ec="black", lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
            fontweight="bold" if bold else "normal", wrap=True)


def _arrow(ax, a, b):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=13, lw=1.2,
                                 color="black"))


def _frame(ax, w, h):
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_aspect("equal")
    ax.axis("off")


# ------------------------------------------------------------ qualification flow
def qual_flow():
    fig, ax = plt.subplots(figsize=(11, 6.2))
    _frame(ax, 11, 6.2)
    ax.text(2.7, 5.9, "PROCEDURE qualification", ha="center", fontsize=11, fontweight="bold")
    ax.text(8.3, 5.9, "WELDER (performance) qualification", ha="center", fontsize=11,
            fontweight="bold")
    left = [
        "Engineer drafts a\npreliminary WPS",
        "Test coupon is welded;\nthe actual values used\nare recorded",
        "Coupon is tested\n(NDT + mechanical tests\nthe code requires)",
        "PQR: the signed record\nof values used and\ntest results",
    ]
    right = [
        "Welder welds a test coupon\nfollowing a qualified WPS",
        "Coupon is tested\n(visual + bend tests or RT,\nas the code requires)",
        "WPQ: record of what the\nwelder is qualified for\n(process, position, thickness...)",
        "Welder keeps the\nqualification active\nby using the process",
    ]
    ys = [4.55, 3.35, 2.15, 0.95]
    for i, y in enumerate(ys):
        _box(ax, 1.0, y, 3.4, 0.95, left[i], fc=GRAY if i == 3 else "white", bold=i == 3)
        _box(ax, 6.6, y, 3.4, 0.95, right[i], fc=GRAY if i == 2 else "white", bold=i == 2)
        if i < 3:
            _arrow(ax, (2.7, y), (2.7, ys[i + 1] + 0.95))
            _arrow(ax, (8.3, y), (8.3, ys[i + 1] + 0.95))
    # PQR supports the WPS, which the welder then uses
    _box(ax, 4.65, 2.6, 1.7, 1.1, "Qualified WPS\nissued to\nthe shop", fc=GRAY, bold=True,
         size=9)
    _arrow(ax, (4.4, 1.45), (5.5, 2.6))
    _arrow(ax, (6.35, 3.4), (6.6, 4.8))
    ax.text(5.3, 1.75, "PQR supports\nthe WPS", ha="left", va="center", fontsize=8.5,
            style="italic")
    _save(fig, "ch09-qualification-flow")


# ------------------------------------------------------------ WPS / PQR / WPQ cards
def documents():
    fig, ax = plt.subplots(figsize=(11, 3.6))
    _frame(ax, 11, 3.6)
    cards = [
        ("WPS", "Welding Procedure\nSpecification",
         "HOW should this\nweld be made?",
         "Written instructions\nfor the welder.\nGives RANGES of values\n(amps, volts, preheat...)."),
        ("PQR", "Procedure\nQualification Record",
         "DID this procedure\nproduce a sound weld?",
         "Records the ACTUAL\nvalues used on the test\ncoupon and the test\nresults. The test values\nare never changed."),
        ("WPQ", "Welder Performance\nQualification",
         "CAN this welder\nmake this weld?",
         "Records the welder's\ntest and the range\nthey are qualified for."),
    ]
    for i, (code, name, q, body) in enumerate(cards):
        x = 0.4 + i * 3.6
        ax.add_patch(Rectangle((x, 0.2), 3.2, 3.2, fc="white", ec="black", lw=1.4))
        ax.add_patch(Rectangle((x, 2.45), 3.2, 0.95, fc=GRAY, ec="black", lw=1.4))
        ax.text(x + 1.6, 3.05, code, ha="center", va="center", fontsize=15, fontweight="bold")
        ax.text(x + 1.6, 2.65, name.replace("\n", " "), ha="center", va="center", fontsize=8.5)
        ax.text(x + 1.6, 1.95, q, ha="center", va="center", fontsize=10, fontweight="bold")
        ax.text(x + 1.6, 0.9, body, ha="center", va="center", fontsize=9)
    _save(fig, "ch09-wps-pqr-wpq")


# ------------------------------------------------------------ test coupon layout
def coupon():
    fig, ax = plt.subplots(figsize=(10, 5.2))
    _frame(ax, 10, 5.2)
    x0, w, y0, h = 1.0, 8.0, 0.9, 3.4
    strips = [("Discard", 0.9), ("Tensile", 1.0), ("Root\nbend", 0.75), ("Face\nbend", 0.75),
              ("Tensile", 1.0), ("Root\nbend", 0.75), ("Face\nbend", 0.75), ("Discard", 0.9)]
    total = sum(s[1] for s in strips)
    gap = (w - total) / (len(strips) - 1)
    x = x0
    for i, (lab, sw) in enumerate(strips):
        fc = "#d0d0d0" if lab == "Discard" else "white"
        ax.add_patch(Rectangle((x, y0), sw, h, fc=fc, ec="black", lw=1.0, ls="--", zorder=1))
        ax.text(x + sw / 2, y0 + h + 0.3, lab, ha="center", va="bottom", fontsize=9)
        x += sw + gap
    ax.add_patch(Rectangle((x0, y0), w, h, fc="none", ec="black", lw=1.6, zorder=3))
    ax.add_patch(Rectangle((x0, y0 + h / 2 - 0.15), w, 0.3, fc=WELD_FILL, ec="black", lw=1.0,
                           zorder=2))
    ax.annotate("Weld", xy=(x0 + w + 0.05, y0 + h / 2), xytext=(x0 + w + 0.55, y0 + h / 2),
                ha="left", va="center", fontsize=9.5,
                arrowprops={"arrowstyle": "-|>", "lw": 0.9, "color": "black"})
    ax.text(x0 + w / 2, 0.35, "EXAMPLE layout only: the governing code sets which specimens are "
            "taken, how many, and from where.", ha="center", fontsize=8.5, style="italic")
    _save(fig, "ch09-test-coupon")


# ------------------------------------------------------------ blank WPS form
def wps_form():
    fig, ax = plt.subplots(figsize=(10, 7.6))
    _frame(ax, 10, 7.6)
    ax.add_patch(Rectangle((0.2, 0.2), 9.6, 7.2, fc="white", ec="black", lw=1.6))
    ax.text(5.0, 7.05, "WELDING PROCEDURE SPECIFICATION (WPS)", ha="center", fontsize=12,
            fontweight="bold")
    ax.text(5.0, 6.7, "WPS No. ______    Rev. ___    Supporting PQR No(s). ______    "
            "Date ______", ha="center", fontsize=9)
    cells = [
        ((0.4, 4.7, 4.5, 1.8), "JOINT DESIGN",
         "Joint type, groove type,\nroot opening, groove angle,\nbacking (yes / no)\n[sketch]"),
        ((5.1, 4.7, 4.5, 1.8), "BASE METALS",
         "Material specification / grade\nThickness range\nDiameter range (pipe)"),
        ((0.4, 2.9, 2.9, 1.6), "FILLER METALS",
         "AWS specification\nClassification\nSize"),
        ((3.5, 2.9, 2.9, 1.6), "POSITION",
         "Position(s) of the groove\nand fillet\nProgression (up / down)"),
        ((6.6, 2.9, 3.0, 1.6), "PREHEAT / PWHT",
         "Minimum preheat\nMaximum interpass\nPostweld heat treatment"),
        ((0.4, 1.5, 4.5, 1.2), "SHIELDING & ELECTRICAL",
         "Gas, flow rate / flux\nCurrent type and polarity"),
        ((5.1, 1.5, 4.5, 1.2), "TECHNIQUE",
         "Stringer or weave; cleaning;\nback gouging; single or multi-pass"),
    ]
    for (x, y, w, h), head, body in cells:
        ax.add_patch(Rectangle((x, y), w, h, fc="white", ec="black", lw=1.0))
        ax.add_patch(Rectangle((x, y + h - 0.35), w, 0.35, fc=GRAY, ec="black", lw=1.0))
        ax.text(x + 0.1, y + h - 0.175, head, va="center", fontsize=9, fontweight="bold")
        ax.text(x + 0.15, y + (h - 0.35) / 2, body, va="center", fontsize=8.5)
    # pass table
    cols = ["Pass", "Process", "Filler class.", "Dia.", "Amps", "Volts", "Travel speed"]
    xs = [0.4, 1.3, 2.6, 4.2, 5.2, 6.4, 7.6, 9.6]
    for i, c in enumerate(cols):
        ax.add_patch(Rectangle((xs[i], 0.95), xs[i + 1] - xs[i], 0.35, fc=GRAY, ec="black",
                               lw=1.0))
        ax.add_patch(Rectangle((xs[i], 0.4), xs[i + 1] - xs[i], 0.55, fc="white", ec="black",
                               lw=1.0))
        ax.text((xs[i] + xs[i + 1]) / 2, 1.125, c, ha="center", va="center", fontsize=8.5,
                fontweight="bold")
    _save(fig, "ch09-wps-form")


if __name__ == "__main__":
    qual_flow()
    documents()
    coupon()
    wps_form()
    print("ok")
