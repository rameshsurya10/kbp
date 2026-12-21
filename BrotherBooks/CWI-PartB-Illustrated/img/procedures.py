"""Chapter 2 teaching figures: how WPS, PQR and welder record connect; the
PQR-supports-WPS checklist; the production heat input check.

Every value comes from PS-1 (Appendix A) and Exhibits B-1, B-2, B-4 (Appendix B).
Axes are laid out in inches (one data unit = one printed inch) so text sizes and
spacing can be judged directly.

Run:  python3 img/procedures.py   ->  images/diagrams/ch02-*.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

from drill_kit import LABEL_SIZE, arrow
from style import save

TEACH_W = 6.6
SHADE = "#e6e6e6"
DARK = "#bdbdbd"
LINE_H = 0.19          # in. between text lines at 9 pt
HEAD_H = 0.30          # in. for a card's title band

# ---- Exhibit / PS-1 values (single source for every number drawn) ----------
PQR_T = 3 / 8                      # PQR-01 test plate, in.
PQR_PREHEAT = 60                   # degF, PQR-01
WPS_PREHEAT = 50                   # degF, WPS-01 minimum
PREHEAT_DROP_MAX = 25              # degF, PS-1 10.2(e)
G1_MIN_TS = 58_000                 # psi, PS-1 8.1
TENSION = {"T-1": (19_400, 0.750, 0.375), "T-2": (18_900, 0.750, 0.375)}  # lb, in., in.
BEND_SINGLE_MAX = 4                # 1/8 in. in 32nds, PS-1 7.2(a)
BEND_TOTAL_MAX = 12                # 3/8 in. in 32nds, PS-1 7.2(b)
B4_DISCONTINUITIES = (2, 3)        # 1/16 in. and 3/32 in. in 32nds
FILL_RANGES = {"amps": (110, 150), "volts": (22, 26), "travel": (4, 8)}  # WPS-01
HI_MAX = 45                        # kJ/in., WPS-01
READING = {"amps": 145, "volts": 25, "travel": 4.5}                      # worked example 3


def heat_input(volts, amps, travel):
    """PS-1 10.4, kJ/in."""
    return volts * amps * 60 / (travel * 1000)


def canvas(h):
    fig = plt.figure(figsize=(TEACH_W, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, TEACH_W)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def card(ax, x, top, w, title, question, lines):
    """Document card: bold title band, italic question band, then body lines."""
    h = HEAD_H * 2 + LINE_H * len(lines) + 0.12
    ax.add_patch(Rectangle((x, top - h), w, h, fc="white", ec="black", lw=1.2))
    ax.add_patch(Rectangle((x, top - HEAD_H), w, HEAD_H, fc=DARK, ec="black", lw=1.2))
    ax.add_patch(Rectangle((x, top - 2 * HEAD_H), w, HEAD_H, fc=SHADE, ec="black", lw=0.8))
    ax.text(x + w / 2, top - HEAD_H / 2, title, ha="center", va="center",
            fontsize=LABEL_SIZE + 1, fontweight="bold")
    ax.text(x + w / 2, top - 1.5 * HEAD_H, question, ha="center", va="center",
            fontsize=LABEL_SIZE + 0.5, fontstyle="italic")
    for i, line in enumerate(lines):
        ax.text(x + 0.1, top - 2 * HEAD_H - 0.16 - i * LINE_H, line, ha="left",
                va="center", fontsize=LABEL_SIZE)
    return top - h


def documents():
    """Figure 2-1: PQR-01 supports WPS-01; WPS-01 used by W-14 (record B-4)."""
    fig, ax = canvas(4.15)
    w = 2.75
    lx, rx = 0.05, TEACH_W - 0.05 - w
    top1 = 4.1
    card(ax, lx, top1, w, "PQR-01  (Exhibit B-2)", "Was the procedure proven?",
         ["One real test weld, actual values:",
          "SMAW, E7018, A36 (G1), 3/8 in., 3G",
          "Fill: 125 A, 24 V, 5.0 in./min",
          "Tension T-1, T-2: pass (PS-1 8)",
          "Bends B-1 to B-4: pass (PS-1 7)"])
    wps_bottom = card(ax, rx, top1, w, "WPS-01  (Exhibit B-1)", "What settings to use?",
                      ["Production ranges, not one value:",
                       "SMAW, E7018, DCEP, group G1",
                       "1/8 in. to 3/4 in.; F, H, V uphill",
                       "Fill: 110\u2013150 A, 22\u201326 V, 4\u20138 in./min",
                       "Max heat input 45 kJ/in."])
    mid1 = top1 - 0.95
    arrow(ax, (lx + w + 0.05, mid1), (rx - 0.05, mid1))
    ax.text(TEACH_W / 2, mid1 + 0.08, "supports", ha="center", va="bottom",
            fontsize=LABEL_SIZE, fontstyle="italic")
    ax.text(TEACH_W / 2, mid1 - 0.08, "(PS-1 10.1)", ha="center", va="top",
            fontsize=LABEL_SIZE)

    top2 = wps_bottom - 0.45
    arrow(ax, (rx + w / 2, wps_bottom - 0.03), (rx + w / 2, top2 + 0.03))
    ax.text(rx + w / 2 + 0.1, (wps_bottom + top2) / 2, "used by", ha="left",
            va="center", fontsize=LABEL_SIZE, fontstyle="italic")
    card(ax, rx, top2, w, "Welder W-14  (Exhibit B-4)", "Is this welder allowed?",
         ["Own test: SMAW, 3G, 3/8 in., E7018",
          "Positions: F, H, V (not overhead)",
          "Thickness: 1/8 in. to 3/4 in.",
          "Filler: E7018 only",
          "Continuity: SMAW used within 6 mo."])

    # summary box, bottom left
    sx, sw, sh = lx, w, 1.5
    sy = top2 - sh - 0.05
    ax.add_patch(FancyBboxPatch((sx, sy), sw, sh, boxstyle="round,pad=0.02,rounding_size=0.1",
                                fc=SHADE, ec="black", lw=1.0))
    rows = ["A production weld is in order",
            "only when ALL three line up:",
            "1. Made to a WPS that covers it",
            "2. WPS supported by its PQR",
            "3. Welder qualified for process,",
            "    position, thickness, filler",
            "    \u2013 and still current"]
    for i, r in enumerate(rows):
        ax.text(sx + 0.12, sy + sh - 0.17 - i * LINE_H, r, ha="left", va="center",
                fontsize=LABEL_SIZE, fontweight="bold" if i < 2 else "normal")
    save(fig, "ch02-wps-pqr-welder")


def _step(ax, x, top, w, h, title, detail, verdict="YES"):
    ax.add_patch(FancyBboxPatch((x, top - h), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="white", ec="black", lw=1.1))
    tw = 0.5
    ax.add_patch(Rectangle((x + w - tw - 0.06, top - h + 0.1), tw, h - 0.2, fc=DARK,
                           ec="black", lw=0.8))
    ax.text(x + w - tw / 2 - 0.06, top - h / 2, verdict, ha="center", va="center",
            fontsize=LABEL_SIZE, fontweight="bold")
    ax.text(x + 0.1, top - 0.17, title, ha="left", va="center", fontsize=LABEL_SIZE,
            fontweight="bold")
    for i, d in enumerate(detail):
        ax.text(x + 0.1, top - 0.17 - (i + 1) * LINE_H, d, ha="left", va="center",
                fontsize=LABEL_SIZE)


def support_check():
    """Figure 2-2: does PQR-01 support WPS-01? Eight checks in PS-1 order."""
    ts = {k: int(round(load / (wd * th), -1)) for k, (load, wd, th) in TENSION.items()}
    assert all(v >= G1_MIN_TS for v in ts.values())
    assert max(B4_DISCONTINUITIES) <= BEND_SINGLE_MAX
    assert sum(B4_DISCONTINUITIES) <= BEND_TOTAL_MAX
    assert PQR_PREHEAT - WPS_PREHEAT <= PREHEAT_DROP_MAX
    two_t = 2 * PQR_T
    assert two_t == 0.75
    steps = [
        ("1. Process  (10.2a)", ["WPS: SMAW    PQR: SMAW"]),
        ("2. Filler classification  (10.2b)", ["WPS: E7018    PQR: E7018"]),
        ("3. Base metal group  (10.2c)", ["WPS: G1    PQR: A36 = G1"]),
        ("4. Shielding gas  (10.2d)", ["None on either (SMAW)"]),
        ("5. Preheat  (10.2e)", [f"WPS {WPS_PREHEAT}\u00b0F is {PQR_PREHEAT - WPS_PREHEAT}\u00b0F "
                                 f"below PQR {PQR_PREHEAT}\u00b0F",
                                 f"(limit: not more than {PREHEAT_DROP_MAX}\u00b0F)"]),
        ("6. Thickness  (10.2f)", ["T = 3/8 in., so 1/8 in. to 2T = 3/4 in.",
                                   "WPS: 1/8 in. to 3/4 in."]),
        ("7. Tension  (PS-1 8)", [f"G1 minimum {G1_MIN_TS:,} psi",
                                  f"T-1 {ts['T-1']:,} psi, T-2 {ts['T-2']:,} psi"]),
        ("8. Bends  (PS-1 7)", ["None over 1/8 in.; total \u2264 3/8 in.",
                                "(worst, B-4: 1/16 + 3/32 = 5/32 in.)"]),
    ]
    fig, ax = canvas(4.45)
    w, h, gap = 3.1, 0.74, 0.2
    cols = (0.05, TEACH_W - 0.05 - w)
    top0 = 4.4
    for i, (title, detail) in enumerate(steps):
        c, r = divmod(i, 4)
        x, top = cols[c], top0 - r * (h + gap)
        _step(ax, x, top, w, h, title, detail)
        if r < 3:
            arrow(ax, (x + w / 2 - 0.4, top - h - 0.02), (x + w / 2 - 0.4, top - h - gap + 0.02))
    # column 1 bottom -> column 2 top
    y_low = top0 - 3 * (h + gap) - h
    # routed up the gap between the columns so it never crosses a box
    x_gap = (cols[0] + w + cols[1]) / 2
    y4, y5 = y_low + h / 2, top0 - h / 2
    ax.plot([cols[0] + w + 0.02, x_gap, x_gap], [y4, y4, y5], color="black", lw=1.0)
    arrow(ax, (x_gap, y5), (cols[1] - 0.02, y5))
    # result
    ry = y_low - 0.7
    ax.add_patch(FancyBboxPatch((cols[0] + 2.0, ry), TEACH_W - 0.1 - 2.0, 0.48,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=SHADE, ec="black", lw=1.2))
    ax.text(cols[0] + 2.12, ry + 0.33, "All eight YES: PQR-01 supports WPS-01.",
            ha="left", va="center", fontsize=LABEL_SIZE, fontweight="bold")
    ax.text(cols[0] + 2.12, ry + 0.13, "Any NO: it does not \u2013 a new PQR (or WPS) is needed.",
            ha="left", va="center", fontsize=LABEL_SIZE)
    arrow(ax, (cols[1] + w / 2 - 0.4, y_low - 0.02), (cols[1] + w / 2 - 0.4, ry + 0.5))
    save(fig, "ch02-pqr-support-check")


def heat_input_check():
    """Figure 2-3: production fill pass on WPS-01, in every range but over max heat input."""
    v, a, s = READING["volts"], READING["amps"], READING["travel"]
    hi = heat_input(v, a, s)
    assert round(hi, 1) == 48.3 and hi > HI_MAX
    for key, (lo, hi_lim) in FILL_RANGES.items():
        assert lo <= READING[key] <= hi_lim

    def ok(key):
        lo, up = FILL_RANGES[key]
        return "YES" if lo <= READING[key] <= up else "NO"

    fig, ax = canvas(3.9)
    # reading box
    ax.add_patch(FancyBboxPatch((TEACH_W / 2 - 2.2, 3.3), 4.4, 0.5, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=SHADE, ec="black", lw=1.1))
    ax.text(TEACH_W / 2, 3.55, f"Fill pass on WPS-01 reads  {a} A,  {v} V,  {s} in./min",
            ha="center", va="center", fontsize=LABEL_SIZE + 0.5, fontweight="bold")
    am, vo, tr = FILL_RANGES["amps"], FILL_RANGES["volts"], FILL_RANGES["travel"]
    checks = [
        ("Amps in range?", f"WPS: {am[0]}\u2013{am[1]} A", f"Read: {a} A", ok("amps")),
        ("Volts in range?", f"WPS: {vo[0]}\u2013{vo[1]} V", f"Read: {v} V", ok("volts")),
        ("Travel in range?", f"WPS: {tr[0]}\u2013{tr[1]} in./min", f"Read: {s} in./min", ok("travel")),
        ("Heat input \u2264 max?", f"WPS max: {HI_MAX} kJ/in.", f"Calc: {hi:.1f} kJ/in.",
         "YES" if hi <= HI_MAX else "NO"),
    ]
    bw, gap, top, bh = 1.5, 0.17, 2.95, 1.12
    for i, (q, lim, rd, verdict) in enumerate(checks):
        x = 0.03 + i * (bw + gap)
        fill = "white" if verdict == "YES" else SHADE
        ax.add_patch(FancyBboxPatch((x, top - bh), bw, bh, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    fc=fill, ec="black", lw=1.4 if verdict == "NO" else 1.0))
        ax.text(x + bw / 2, top - 0.17, q, ha="center", va="center", fontsize=LABEL_SIZE,
                fontweight="bold")
        ax.text(x + bw / 2, top - 0.40, lim, ha="center", va="center", fontsize=LABEL_SIZE)
        ax.text(x + bw / 2, top - 0.60, rd, ha="center", va="center", fontsize=LABEL_SIZE)
        ax.add_patch(Rectangle((x + bw / 2 - 0.3, top - bh + 0.08), 0.6, 0.27,
                               fc="black" if verdict == "NO" else DARK, ec="black", lw=0.8))
        ax.text(x + bw / 2, top - bh + 0.215, verdict, ha="center", va="center",
                fontsize=LABEL_SIZE + 0.5, fontweight="bold",
                color="white" if verdict == "NO" else "black")
        arrow(ax, (TEACH_W / 2, 3.28), (x + bw / 2, top + 0.03))
        if i < 3:
            arrow(ax, (x + bw + 0.01, top - bh / 2), (x + bw + gap - 0.01, top - bh / 2))
    ax.text(0.05, 1.62, "Ranges: PS-1 10.3", ha="left", va="center", fontsize=LABEL_SIZE,
            fontstyle="italic")
    # calculation and verdict
    ax.add_patch(Rectangle((0.05, 0.62), TEACH_W - 0.1, 0.82, fc="white", ec="black", lw=1.0))
    ax.text(0.17, 1.25, "Heat input (PS-1 10.4) = (volts \u00d7 amps \u00d7 60) \u00f7 "
            "(travel in./min \u00d7 1,000)", ha="left", va="center", fontsize=LABEL_SIZE)
    top_line, bottom_line = v * a * 60, s * 1000
    ax.text(0.17, 0.97, f"= ({v} \u00d7 {a} \u00d7 60) \u00f7 ({s} \u00d7 1,000) = "
            f"{top_line:,.0f} \u00f7 {bottom_line:,.0f} = {hi:.1f} kJ/in.  >  {HI_MAX}",
            ha="left", va="center", fontsize=LABEL_SIZE, fontweight="bold")
    ax.text(0.17, 0.74, "Slow travel (4.5 in./min) pushed heat input up without touching the machine.",
            ha="left", va="center", fontsize=LABEL_SIZE, fontstyle="italic")
    ax.add_patch(Rectangle((0.05, 0.05), TEACH_W - 0.1, 0.45, fc="black", ec="black"))
    ax.text(TEACH_W / 2, 0.275, "REJECT (PS-1 10.3): every reading is in range, "
            "but heat input is over the WPS maximum.", ha="center", va="center",
            fontsize=LABEL_SIZE, fontweight="bold", color="white")
    save(fig, "ch02-heat-input-check")


if __name__ == "__main__":
    documents()
    support_check()
    heat_input_check()
