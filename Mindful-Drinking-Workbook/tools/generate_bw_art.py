"""
Generate B&W interior art for The Mindful Drinking Workbook.

Produces 13 print-ready assets as transparent PNGs:
  - 9 chapter divider ornaments  (illustrations/ch{1-9}-divider.png)
  - 4 teaching infographics      (illustrations/infographic-*.png)

Why programmatic instead of AI: these are functional/geometric — crisp
vector-like lines and perfectly legible labels matter more than artistic
flourish. PIL renders them cleanly and identically every run.

NOT generated here (deliberate):
  - 12 mocktail line drawings — redundant with the 16-page color photo insert
  - ~20 workbook visual elements — the manuscript already implements these as
    markdown tables, which reflow correctly on Kindle (images do not)

Usage:
    python3 tools/generate_bw_art.py
"""

import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PROJECT_ROOT = Path(__file__).parent.parent
ILLUS = PROJECT_ROOT / "illustrations"
FONT_DIR = Path("/home/development1/Desktop/kbp/fonts")

INK = (45, 45, 45, 255)        # near-black
TRANSPARENT = (255, 255, 255, 0)
SS = 3                          # supersample factor for smooth lines


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size)


def new_canvas(w: int, h: int) -> tuple:
    """Supersampled transparent canvas + draw handle."""
    img = Image.new("RGBA", (w * SS, h * SS), TRANSPARENT)
    return img, ImageDraw.Draw(img)


def finish(img: Image.Image, w: int, h: int, path: Path) -> None:
    img.resize((w, h), Image.LANCZOS).save(path, "PNG")
    print(f"  wrote {path.name}")


def center_text(draw, cx, cy, text, fnt, fill=INK):
    tb = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (tb[2] - tb[0]) / 2 - tb[0],
               cy - (tb[3] - tb[1]) / 2 - tb[1]), text, font=fnt, fill=fill)


# --------------------------------------------------------------------------
# Chapter dividers — thin horizontal rule broken by a central motif.
# Consistent house style; the motif changes per chapter.
# --------------------------------------------------------------------------

DIV_W, DIV_H = 1500, 220


def divider(n: int, motif) -> None:
    img, d = new_canvas(DIV_W, DIV_H)
    cx, cy = DIV_W * SS // 2, DIV_H * SS // 2
    gap = 90 * SS                      # half-gap left for the motif
    rule_len = 480 * SS
    lw = 3 * SS
    # left + right rules
    d.line([(cx - gap - rule_len, cy), (cx - gap, cy)], fill=INK, width=lw)
    d.line([(cx + gap, cy), (cx + gap + rule_len, cy)], fill=INK, width=lw)
    # small end dots
    r = 7 * SS
    for ex in (cx - gap - rule_len, cx + gap + rule_len):
        d.ellipse([ex - r, cy - r, ex + r, cy + r], fill=INK)
    motif(d, cx, cy)
    finish(img, DIV_W, DIV_H, ILLUS / f"ch{n}-divider.png")


def motif_star(d, cx, cy):
    # 4-point sparkle
    s = 46 * SS
    d.polygon([(cx, cy - s), (cx + s * 0.28, cy - s * 0.28),
               (cx + s, cy), (cx + s * 0.28, cy + s * 0.28),
               (cx, cy + s), (cx - s * 0.28, cy + s * 0.28),
               (cx - s, cy), (cx - s * 0.28, cy - s * 0.28)], fill=INK)


def motif_three_dots(d, cx, cy):
    r = 12 * SS
    for dx in (-50 * SS, 0, 50 * SS):
        d.ellipse([cx + dx - r, cy - r, cx + dx + r, cy + r], fill=INK)


def motif_diamond(d, cx, cy):
    s = 42 * SS
    d.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)],
              outline=INK, width=3 * SS)
    d.polygon([(cx, cy - s * 0.45), (cx + s * 0.45, cy),
               (cx, cy + s * 0.45), (cx - s * 0.45, cy)], fill=INK)


def motif_leaf(d, cx, cy):
    s = 48 * SS
    d.polygon([(cx, cy - s), (cx + s * 0.55, cy), (cx, cy + s),
               (cx - s * 0.55, cy)], outline=INK, width=3 * SS)
    d.line([(cx, cy - s * 0.8), (cx, cy + s * 0.8)], fill=INK, width=2 * SS)


def motif_open_circle(d, cx, cy):
    r = 42 * SS
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=3 * SS)
    rr = 12 * SS
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=INK)


def motif_wave(d, cx, cy):
    pts = []
    for i in range(-60, 61):
        x = cx + i * SS
        y = cy + math.sin(i / 60 * math.pi * 2) * 22 * SS
        pts.append((x, y))
    d.line(pts, fill=INK, width=3 * SS, joint="curve")


def motif_triangle(d, cx, cy):
    s = 44 * SS
    d.polygon([(cx, cy - s), (cx + s * 0.88, cy + s * 0.5),
               (cx - s * 0.88, cy + s * 0.5)], outline=INK, width=3 * SS)


def motif_sun(d, cx, cy):
    r = 34 * SS
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=INK, width=3 * SS)
    d.line([(cx - 70 * SS, cy), (cx + 70 * SS, cy)], fill=INK, width=3 * SS)
    for ang in (210, 240, 270, 300, 330):
        a = math.radians(ang)
        d.line([(cx + math.cos(a) * r * 1.3, cy + math.sin(a) * r * 1.3),
                (cx + math.cos(a) * r * 1.7, cy + math.sin(a) * r * 1.7)],
               fill=INK, width=3 * SS)


def motif_plus(d, cx, cy):
    s = 40 * SS
    d.line([(cx - s, cy), (cx + s, cy)], fill=INK, width=4 * SS)
    d.line([(cx, cy - s), (cx, cy + s)], fill=INK, width=4 * SS)


def build_dividers() -> None:
    motifs = [motif_star, motif_three_dots, motif_diamond, motif_leaf,
              motif_open_circle, motif_wave, motif_triangle, motif_plus,
              motif_sun]
    for i, m in enumerate(motifs, start=1):
        divider(i, m)


# --------------------------------------------------------------------------
# Infographic 1 — Urge curve over 30 minutes
# --------------------------------------------------------------------------

def build_urge_curve() -> None:
    W, H = 1600, 950
    img, d = new_canvas(W, H)
    f_lab = font("Montserrat-Medium.ttf", 30 * SS)
    f_note = font("Montserrat-Italic.ttf", 26 * SS)

    ox, oy = 200 * SS, 720 * SS        # origin
    ax_w, ax_h = 1200 * SS, 560 * SS
    # axes
    d.line([(ox, oy), (ox + ax_w, oy)], fill=INK, width=3 * SS)
    d.line([(ox, oy), (ox, oy - ax_h)], fill=INK, width=3 * SS)
    # x ticks 0,10,20,30
    for i, label in enumerate(("0", "10", "20", "30")):
        x = ox + ax_w * i / 3
        d.line([(x, oy), (x, oy + 12 * SS)], fill=INK, width=3 * SS)
        center_text(d, x, oy + 40 * SS, label, f_lab)
    center_text(d, ox + ax_w / 2, oy + 100 * SS, "Time (minutes)", f_lab)
    # y label
    yl = Image.new("RGBA", (520 * SS, 50 * SS), TRANSPARENT)
    ImageDraw.Draw(yl).text((0, 0), "Urge intensity", font=f_lab, fill=INK)
    img.alpha_composite(yl.rotate(90, expand=True), (40 * SS, int(oy - ax_h / 2 - 160 * SS)))
    # curve: rises to peak ~minute 9, decays toward 30
    pts = []
    for t in range(0, 301):
        tm = t / 10.0
        # skewed bell: fast rise, slow decay
        val = math.exp(-((tm - 9) ** 2) / (2 * 5.5 ** 2)) if tm >= 9 else \
            math.exp(-((tm - 9) ** 2) / (2 * 3.2 ** 2))
        x = ox + ax_w * tm / 30
        y = oy - ax_h * val * 0.92
        pts.append((x, y))
    d.line(pts, fill=INK, width=5 * SS, joint="curve")
    # peak marker + note
    px, py = pts[90]
    d.ellipse([px - 9 * SS, py - 9 * SS, px + 9 * SS, py + 9 * SS], fill=INK)
    center_text(d, px + 250 * SS, py + 10 * SS,
                "Peak — do not decide here", f_note)
    center_text(d, ox + ax_w - 230 * SS, oy - ax_h * 0.42,
                "Most urges pass by minute 25", f_note)
    finish(img, W, H, ILLUS / "infographic-urge-curve.png")


# --------------------------------------------------------------------------
# Infographic 2 — HALT 2x2 diagnostic
# --------------------------------------------------------------------------

def build_halt() -> None:
    S = 1200
    img, d = new_canvas(S, S)
    f_word = font("Montserrat-Bold.ttf", 64 * SS)
    f_q = font("Montserrat-Italic.ttf", 34 * SS)
    m = 80 * SS
    box = S * SS - 2 * m
    d.rectangle([m, m, m + box, m + box], outline=INK, width=4 * SS)
    d.line([(m + box / 2, m), (m + box / 2, m + box)], fill=INK, width=4 * SS)
    d.line([(m, m + box / 2), (m + box, m + box / 2)], fill=INK, width=4 * SS)
    cells = [
        ("HUNGRY", "When did I last eat?"),
        ("ANGRY", "What's stirred up?"),
        ("LONELY", "Who haven't I talked to?"),
        ("TIRED", "When did I last rest?"),
    ]
    centers = [(m + box / 4, m + box / 4), (m + 3 * box / 4, m + box / 4),
               (m + box / 4, m + 3 * box / 4), (m + 3 * box / 4, m + 3 * box / 4)]
    for (word, q), (cx, cy) in zip(cells, centers):
        center_text(d, cx, cy - 26 * SS, word, f_word)
        center_text(d, cx, cy + 46 * SS, q, f_q)
    finish(img, S, S, ILLUS / "infographic-halt.png")


# --------------------------------------------------------------------------
# Infographic 3 — Habit loop (cue -> routine -> reward)
# --------------------------------------------------------------------------

def build_habit_loop() -> None:
    S = 1200
    img, d = new_canvas(S, S)
    f_node = font("Montserrat-Bold.ttf", 46 * SS)
    f_ex = font("Montserrat-Italic.ttf", 28 * SS)
    f_mid = font("Montserrat-Italic.ttf", 30 * SS)
    cx, cy = S * SS // 2, S * SS // 2
    R = 340 * SS                       # loop radius
    nr = 150 * SS                      # node radius
    nodes = [
        (-90, "CUE", "5 PM, kitchen,\nend of work"),
        (30, "ROUTINE", "Pour and drink"),
        (150, "REWARD", "Relief, taste,\ntransition"),
    ]
    pos = []
    for ang, _, _ in nodes:
        a = math.radians(ang)
        pos.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    # connecting arcs with arrowheads
    for i in range(3):
        x1, y1 = pos[i]
        x2, y2 = pos[(i + 1) % 3]
        # shorten to node edges
        ang = math.atan2(y2 - y1, x2 - x1)
        sx, sy = x1 + nr * math.cos(ang), y1 + nr * math.sin(ang)
        ex, ey = x2 - nr * math.cos(ang), y2 - nr * math.sin(ang)
        d.line([(sx, sy), (ex, ey)], fill=INK, width=4 * SS)
        # arrowhead
        ah = 26 * SS
        d.polygon([(ex, ey),
                   (ex - ah * math.cos(ang - 0.4), ey - ah * math.sin(ang - 0.4)),
                   (ex - ah * math.cos(ang + 0.4), ey - ah * math.sin(ang + 0.4))],
                  fill=INK)
    # nodes
    for (ang, label, ex), (x, y) in zip(nodes, pos):
        d.ellipse([x - nr, y - nr, x + nr, y + nr], outline=INK, width=4 * SS)
        center_text(d, x, y - 24 * SS, label, f_node)
        ey = y + 44 * SS
        for line in ex.split("\n"):
            center_text(d, x, ey, line, f_ex)
            ey += 38 * SS
    # center note
    for i, line in enumerate(["Most drinking is", "habit loop,", "not decision"]):
        center_text(d, cx, cy - 40 * SS + i * 42 * SS, line, f_mid)
    finish(img, S, S, ILLUS / "infographic-habit-loop.png")


# --------------------------------------------------------------------------
# Infographic 4 — Alcohol's effects (simple body silhouette + callouts)
# --------------------------------------------------------------------------

def build_alcohol_effects() -> None:
    """Body silhouette on the left; all six effect labels stacked on the
    right with clean connector lines. Single-side callouts avoid the
    label/anchor collisions that two-side layouts cause."""
    W, H = 1340, 1400
    img, d = new_canvas(W, H)
    f_lab = font("Montserrat-Bold.ttf", 32 * SS)
    f_cap = font("Montserrat-Medium.ttf", 25 * SS)

    # Body, left third of canvas
    bx = 360 * SS
    head_r = 92 * SS
    head_cy = 200 * SS
    d.ellipse([bx - head_r, head_cy - head_r, bx + head_r, head_cy + head_r],
              outline=INK, width=4 * SS)
    ty = head_cy + head_r + 28 * SS
    d.line([(bx - 38 * SS, head_cy + head_r), (bx - 38 * SS, ty)], fill=INK, width=4 * SS)
    d.line([(bx + 38 * SS, head_cy + head_r), (bx + 38 * SS, ty)], fill=INK, width=4 * SS)
    torso_w = 190 * SS
    torso_h = 720 * SS
    d.rounded_rectangle([bx - torso_w, ty, bx + torso_w, ty + torso_h],
                        radius=85 * SS, outline=INK, width=4 * SS)

    # Anchor points on the body, paired with stacked label rows on the right.
    body_anchors = [
        (bx + 5 * SS, head_cy),               # Brain  -> head
        (bx + torso_w, ty + 70 * SS),         # Heart  -> upper torso
        (bx + torso_w, ty + 230 * SS),        # Stomach
        (bx + torso_w, ty + 390 * SS),        # Liver
        (bx + torso_w, ty + 540 * SS),        # Sleep
        (bx + torso_w, ty + 660 * SS),        # Anxiety
    ]
    rows = [
        ("Brain", "1st drink calms alarm; 2nd dims decisions"),
        ("Heart", "Resting rate +5-10 bpm"),
        ("Stomach", "Irritation, inflammation"),
        ("Liver", "Processes ~1 drink/hour"),
        ("Sleep", "REM reduced 30-40%"),
        ("Anxiety", "Baseline rises with regular use"),
    ]
    label_x = 760 * SS
    row_y0 = 150 * SS
    row_step = 195 * SS
    for i, ((ax, ay), (label, cap)) in enumerate(zip(body_anchors, rows)):
        ly = row_y0 + i * row_step
        # connector: body anchor -> elbow -> label row
        elbow_x = label_x - 60 * SS
        d.line([(ax, ay), (elbow_x, ay)], fill=INK, width=3 * SS)
        d.line([(elbow_x, ay), (elbow_x, ly + 18 * SS)], fill=INK, width=3 * SS)
        d.line([(elbow_x, ly + 18 * SS), (label_x - 16 * SS, ly + 18 * SS)],
               fill=INK, width=3 * SS)
        d.ellipse([ax - 8 * SS, ay - 8 * SS, ax + 8 * SS, ay + 8 * SS], fill=INK)
        d.text((label_x, ly - 22 * SS), label, font=f_lab, fill=INK)
        d.text((label_x, ly + 30 * SS), cap, font=f_cap, fill=INK)
    finish(img, W, H, ILLUS / "infographic-alcohol-effects.png")


def main() -> int:
    ILLUS.mkdir(exist_ok=True)
    print("Chapter dividers...")
    build_dividers()
    print("Infographics...")
    build_urge_curve()
    build_halt()
    build_habit_loop()
    build_alcohol_effects()
    print("Done. 13 B&W assets written to illustrations/.")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
