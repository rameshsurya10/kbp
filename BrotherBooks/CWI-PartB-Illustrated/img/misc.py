"""Small teaching figures: ch00 (Part B flow, study plan), ch01 (spec anatomy),
ch03 (electrode classification), ch11 (NCR flow).

Run:  python3 img/misc.py   ->  images/diagrams/ch00-*, ch01-*, ch03-*, ch11-*.png
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from drill_kit import LABEL_SIZE, arrow, box, write_answers
from style import clean, save

TEACH_W = 6.8
SHADE = "#e6e6e6"


def partb_flow():
    fig, ax = plt.subplots(figsize=(TEACH_W, 3.4))
    w, h = 2.2, 1.0
    box(ax, (1.3, 3.0), "Plastic weld\nreplica", w, h)
    box(ax, (1.3, 1.6), "Tool from\nthe kit", w, h)
    box(ax, (1.3, 0.2), "Spec book +\nexhibits", w, h)
    box(ax, (4.4, 2.3), "MEASURE\n(a value with\nits units)", w, 1.2)
    box(ax, (4.4, 0.2), "FIND THE\nCLAUSE\n(the limit)", w, 1.2)
    box(ax, (7.4, 1.25), "COMPARE\nand pick the\nanswer", w, 1.2, fill=SHADE, bold=True)
    arrow(ax, (2.4, 3.0), (3.3, 2.5))
    arrow(ax, (2.4, 1.6), (3.3, 2.1))
    arrow(ax, (2.4, 0.2), (3.3, 0.2))
    arrow(ax, (5.5, 2.3), (6.3, 1.6))
    arrow(ax, (5.5, 0.2), (6.3, 0.9))
    ax.text(0.2, -0.75, "Each Part B station: read the replica with the right tool, look up "
            "the limit, decide.", ha="left", va="top", fontsize=LABEL_SIZE + 0.5)
    ax.set_xlim(0, 8.7)
    ax.set_ylim(-1.15, 3.7)
    clean(ax)
    save(fig, "ch00-partb-flow")


STUDY_PLAN = [
    ("Week 1", ["Ch 0-1\nPart B basics;\nreading PS-1",
                "Ch 2\nWPS, PQR,\nwelder records",
                "Ch 3-4\nmaterials,\nfit-up",
                "Review misses;\nre-read PS-1\nSec. 1-5"]),
    ("Week 2", ["Ch 5\nthe tool kit\n(gauge drills)",
                "Ch 6-7\nfillet, groove,\npipe replicas",
                "Ch 8-9\ndiscontinuities,\nbend tests",
                "Redo every\ndrill you\nmissed"]),
    ("Week 3", ["Ch 10-11\nin-process,\nreports, NCRs",
                "Practice\nExam 1\n(timed)",
                "Review Exam 1;\nfix weak\nchapters",
                "Practice\nExam 2 (timed)\n+ final review"]),
]
PLAN_COLS = ["Days 1-2", "Days 3-4", "Days 5-6", "Day 7"]


def study_plan():
    fig, ax = plt.subplots(figsize=(TEACH_W, 3.6))
    cw, rh, x0 = 1.6, 0.95, 0.85
    for j, col in enumerate(PLAN_COLS):
        ax.text(x0 + cw * j + cw / 2, 3 * rh + 0.12, col, ha="center", va="bottom",
                fontsize=LABEL_SIZE + 0.5, fontweight="bold")
    for i, (week, cells) in enumerate(STUDY_PLAN):
        y = (2 - i) * rh
        ax.text(x0 - 0.1, y + rh / 2, week, ha="right", va="center",
                fontsize=LABEL_SIZE + 0.5, fontweight="bold")
        for j, txt in enumerate(cells):
            fill = SHADE if j == len(cells) - 1 else "white"
            ax.add_patch(Rectangle((x0 + cw * j, y), cw, rh, fc=fill, ec="black", lw=0.9))
            ax.text(x0 + cw * j + cw / 2, y + rh / 2, txt, ha="center", va="center",
                    fontsize=LABEL_SIZE, linespacing=1.1)
    ax.text(x0, -0.15, "About 1-2 hours a day. Shaded = review day.\nKeep PS-1 open "
            "whenever you answer a question.", ha="left", va="top", fontsize=LABEL_SIZE)
    ax.set_xlim(0, x0 + cw * 4 + 0.1)
    ax.set_ylim(-0.75, 3 * rh + 0.45)
    clean(ax)
    save(fig, "ch00-study-plan")


SPEC_PARTS = [
    ("Scope", "what the spec covers", "Sec. 1"),
    ("Definitions", "words with a special meaning", "Sec. 2"),
    ("Materials", "base metal, filler metal, storage", "Sec. 3"),
    ("Fit-up", "joint prep, tolerances, preheat", "Sec. 4-5"),
    ("Workmanship", "visual acceptance limits", "Sec. 6"),
    ("Test acceptance", "bend and tension results", "Sec. 7-8"),
    ("Qualification", "welders and procedures", "Sec. 9-10"),
    ("Records", "reports and NCRs", "Sec. 11"),
]


def spec_anatomy():
    fig, ax = plt.subplots(figsize=(TEACH_W, 4.7))
    w, h, gap = 2.0, 0.36, 0.6
    for k, (name, what, where) in enumerate(SPEC_PARTS):
        y = (len(SPEC_PARTS) - 1 - k) * gap
        hot = name in ("Workmanship", "Test acceptance")
        box(ax, (1.2, y), name, w, h, fill=SHADE if hot else "white", bold=hot,
            size=LABEL_SIZE)
        ax.text(2.45, y, what, ha="left", va="center", fontsize=LABEL_SIZE)
        ax.text(6.9, y, f"PS-1 {where}", ha="right", va="center", fontsize=LABEL_SIZE,
                fontstyle="italic")
        if k:
            arrow(ax, (1.2, y + gap - h / 2), (1.2, y + h / 2))
    ax.text(0.2, -0.45, "Most Part B questions land in the shaded parts: the acceptance "
            "criteria.\nLearn where each part lives so you can find a clause in seconds.",
            ha="left", va="top", fontsize=LABEL_SIZE)
    ax.set_xlim(0, 7.0)
    ax.set_ylim(-1.15, (len(SPEC_PARTS) - 1) * gap + 0.35)
    clean(ax)
    save(fig, "ch01-spec-anatomy")


# (characters, meaning) - left to right
E7018 = [("E", "electrode"),
         ("70", "70 ksi min.\ntensile\nstrength"),
         ("1", "all\npositions"),
         ("8", "low-hydrogen\npotassium,\niron powder;\nAC or DCEP")]
E71T1C = [("E", "electrode"),
          ("7", "70 ksi min.\ntensile\n(x 10 ksi)"),
          ("1", "all positions\n(0 = flat and\nhoriz. only)"),
          ("T", "tubular\n(flux cored)"),
          ("-1", "usability\ndesignator"),
          ("C", "shielding\ngas:\n100% CO2")]
CLASS_STEP = 1.55


def _classification(ax, y, parts, title):
    ax.text(-0.1, y + 1.45, title, ha="left", va="bottom", fontsize=LABEL_SIZE + 1,
            fontweight="bold")
    for k, (chars, meaning) in enumerate(parts):
        cx = 0.4 + k * CLASS_STEP
        ax.add_patch(Rectangle((cx - 0.5, y), 1.0, 0.75, fc=SHADE if k % 2 else "white",
                               ec="black", lw=1.0))
        ax.text(cx, y + 0.37, chars, ha="center", va="center", fontsize=LABEL_SIZE + 5,
                fontweight="bold")
        ax.plot([cx, cx], [y, y - 0.2], color="black", lw=0.8)
        ax.text(cx, y - 0.25, meaning, ha="center", va="top", fontsize=LABEL_SIZE,
                linespacing=1.05)


def electrode_class():
    fig, ax = plt.subplots(figsize=(TEACH_W, 4.8))
    y1 = 3.9
    _classification(ax, y1, E7018, "SMAW electrode  E7018  (AWS A5.1)")
    xa, xb = 0.4 + 2 * CLASS_STEP - 0.5, 0.4 + 3 * CLASS_STEP + 0.5
    ax.plot([xa, xa, xb, xb], [y1 + 0.82, y1 + 0.95, y1 + 0.95, y1 + 0.82], color="black",
            lw=0.8)
    ax.text(xb + 0.15, y1 + 0.9, "last two digits (here 18) are read\ntogether: "
            "positions + coating/current", ha="left", va="center", fontsize=LABEL_SIZE,
            fontstyle="italic")
    _classification(ax, 0.75, E71T1C, "FCAW electrode  E71T-1C  (AWS A5.20)")
    ax.set_xlim(-0.2, 0.4 + 5 * CLASS_STEP + 0.85)
    ax.set_ylim(-0.9, y1 + 1.8)
    clean(ax)
    save(fig, "ch03-electrode-class")


def ncr_flow():
    fig, ax = plt.subplots(figsize=(TEACH_W, 3.9))
    w, h = 2.0, 0.95
    pts = [(1.2, 3.0, "REJECT\n(clause + measured\nvalue recorded)", SHADE),
           (3.6, 3.0, "MARK the weld\nat the defect\n(PS-1 11.2)", "white"),
           (6.0, 3.0, "List it on an\nNCR\n(PS-1 11.2)", "white"),
           (6.0, 1.3, "Disposition and\nREPAIR\n(approved method)", "white"),
           (3.6, 1.3, "RE-INSPECT to the\nsame criteria\n(PS-1 11.3)", "white"),
           (1.2, 1.3, "ACCEPT: record\nresult, close\nthe NCR", SHADE)]
    for x, y, t, f in pts:
        box(ax, (x, y), t, w, h, fill=f, size=LABEL_SIZE)
    arrow(ax, (2.2, 3.0), (2.6, 3.0))
    arrow(ax, (4.6, 3.0), (5.0, 3.0))
    arrow(ax, (6.0, 2.52), (6.0, 1.78))
    arrow(ax, (5.0, 1.3), (4.6, 1.3))
    arrow(ax, (2.6, 1.3), (2.2, 1.3))
    ax.text(2.4, 1.85, "passes", ha="center", va="bottom", fontsize=LABEL_SIZE,
            fontstyle="italic")
    ax.annotate("", xy=(6.0, 0.82), xytext=(3.6, 0.82),
                arrowprops={"arrowstyle": "-|>", "lw": 1.0, "color": "black",
                            "connectionstyle": "arc,angleA=-90,angleB=-90,armA=18,armB=18,rad=4"})
    ax.text(4.8, 0.6, "fails again -> repair again", ha="center", va="top",
            fontsize=LABEL_SIZE, fontstyle="italic")
    ax.set_xlim(0, 7.2)
    ax.set_ylim(-0.2, 3.7)
    clean(ax)
    save(fig, "ch11-ncr-flow")


def main():
    partb_flow()
    study_plan()
    spec_anatomy()
    electrode_class()
    ncr_flow()
    write_answers("ch03-electrode-class-notes", {"ch03-electrode-class.png": {
        "shows": "E7018 (AWS A5.1) and E71T-1C (AWS A5.20) classification breakdown",
        "reading": "E7018: E electrode, 70 = 70 ksi min tensile, 1 = all positions, 18 read "
                   "together = low-hydrogen potassium coating with iron powder, AC or DCEP. "
                   "E71T-1C: E electrode, 7 = 70 ksi min tensile, 1 = all positions "
                   "(0 = flat and horizontal), T = tubular, -1 = usability designator, "
                   "C = 100% CO2 shielding.",
        "ps1": "n/a (PS-1 3.2 lists both as approved filler metals)",
        "notes": "Facts are standard A5.1/A5.20 meanings. AWS A5.36 now classifies FCAW "
                 "electrodes with a longer open designation (e.g. E71T1-C1A0-CS1); the "
                 "figure uses the familiar A5.20 form, matching Exhibit B-3. No [VERIFY] "
                 "items."}})
    print("ok: 5 figures + ch03 notes")


if __name__ == "__main__":
    main()
