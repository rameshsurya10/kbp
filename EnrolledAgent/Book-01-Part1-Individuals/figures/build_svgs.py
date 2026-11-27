#!/usr/bin/env python3
"""Draw the EA1-2026 figures F1-F6 as original black-and-white SVG line art.

The Fig helper API is ported unchanged from EPA608 Book 1 (itself from CRCST,
CCMA and SIE Book 1). The six figures in PLAN.md section 5 are drawn here
(2026-11-17): F1 filing status, F2 dependents, F3 return flow, F4 capital
netting, F5 AMT, F6 estate tax. Nothing may be copied or traced from IRS forms,
IRS publication art, PSI material or any prep vendor's art; a figure that
shows a form line names the line in words and draws no form facsimile. Every
SVG has a viewBox 468 units wide and is placed at 6.5 in (468 / 72), so a font
size of N in this file prints at N pt. The floor is 7 pt (MIN_PT); this script
refuses to write a label below it, a label that leaves the canvas, or two
labels whose boxes overlap. Meaning is never carried by tone alone.

Dollar figures are printed only where a cached primary source states the 2026
value (tools/refcache/KEY-FACTS-2026.md); the facts printed in each figure are
logged, with their sources, in figures/SOURCES.md and as an XML comment at the
top of each SVG. A value no cached primary source supports is left off.

Usage (from the book root):  python3 figures/build_svgs.py [f01 f02 ...]
"""
import math
import pathlib
import xml.dom.minidom
from xml.sax.saxutils import escape

from PIL import ImageFont

OUT = pathlib.Path(__file__).resolve().parent / "src"
FONT_DIR = "/usr/share/fonts/truetype/liberation/"
FAMILY = "'Liberation Sans', Arial, Helvetica, sans-serif"
W = 468                 # 6.5 in at 72 units per inch (design width, see design-widths.json)
MIN_PT = 7.0            # label floor at the placed width (qa/fig_width_check.py)
BODY = 8.0              # body label size
SMALL = 7.5             # notes and footers
HEAD = 9.0              # box heading size
LH = 1.25               # line height as a multiple of the font size

INK = "#1a1a1a"
DARK = "#4d4d4d"
MID = "#8c8c8c"
LIGHT = "#cfcfcf"
PALE = "#d9d9d9"          # 15% tint: the lightest shade that carries meaning (KDP B&W)
FAINT = "#eeeeee"         # background tone only; never the sole carrier of meaning
WHITE = "#ffffff"

_FONTS = {}


def _font(size, bold=False, italic=False):
    key = (size, bold, italic)
    if key not in _FONTS:
        name = "LiberationSans-" + ("BoldItalic" if bold and italic else "Bold" if bold
                                    else "Italic" if italic else "Regular") + ".ttf"
        _FONTS[key] = ImageFont.truetype(FONT_DIR + name, int(size * 20))
    return _FONTS[key]


def text_width(s, size, bold=False, italic=False):
    return _font(size, bold, italic).getlength(s) / 20.0


def wrap(s, size, width, bold=False):
    """Greedy word wrap; an explicit '\n' forces a break."""
    lines = []
    for chunk in s.split("\n"):
        cur = ""
        for w in chunk.split():
            trial = (cur + " " + w).strip()
            if text_width(trial, size, bold) <= width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    for ln in lines:
        assert text_width(ln, size, bold) <= width + 0.5, f"word too long for {width}: {ln!r}"
    return lines


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def pts(seq):
    return " ".join(f"{f(x)},{f(y)}" for x, y in seq)


class Fig:
    def __init__(self, name, h, desc):
        assert "--" not in desc
        self.name, self.h, self.desc = name, h, desc
        self.parts, self.boxes, self.notes, self.clips = [], [], [], []

    # ---- primitives -------------------------------------------------------
    def add(self, s):
        self.parts.append(s)

    def note(self, s):
        """An XML comment kept in the file (source notes live here)."""
        assert "--" not in s.replace("->", ""), s
        self.notes.append(s)

    def rect(self, x, y, w, h, fill=WHITE, stroke=INK, sw=0.8, dash=None, rx=0):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{f(sw)}"{d}/>')

    def line(self, x1, y1, x2, y2, stroke=INK, sw=0.8, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" '
                 f'stroke="{stroke}" stroke-width="{f(sw)}"{d}/>')

    def poly(self, p, fill=INK, stroke="none", sw=0.8, clip=None):
        c = f' clip-path="url(#{clip})"' if clip else ""
        self.add(f'<polygon points="{pts(p)}" fill="{fill}" stroke="{stroke}" '
                 f'stroke-width="{f(sw)}" stroke-linejoin="round"{c}/>')

    def polyline(self, p, stroke=INK, sw=1.0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<polyline points="{pts(p)}" fill="none" stroke="{stroke}" stroke-width="{f(sw)}" '
                 f'stroke-linejoin="round" stroke-linecap="round"{d}/>')

    def path(self, d, fill="none", stroke=INK, sw=1.0, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{f(sw)}" '
                 f'stroke-linejoin="round" stroke-linecap="round"{da}/>')

    def circle(self, cx, cy, r, fill=WHITE, stroke=INK, sw=0.8):
        self.add(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}" stroke="{stroke}" '
                 f'stroke-width="{f(sw)}"/>')

    def ellipse(self, cx, cy, rx, ry, fill=WHITE, stroke=INK, sw=0.8, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" '
                 f'stroke="{stroke}" stroke-width="{f(sw)}"{d}/>')

    def arrow(self, x1, y1, x2, y2, sw=1.0, head=5.5, dash=None, stroke=INK, both=False):
        """Straight arrow; the head is a filled triangle drawn as a polygon."""
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
        sx, sy = (x1 + head * math.cos(a), y1 + head * math.sin(a)) if both else (x1, y1)
        self.line(sx, sy, bx, by, stroke=stroke, sw=sw, dash=dash)
        px, py = -math.sin(a) * head * 0.45, math.cos(a) * head * 0.45
        self.poly([(x2, y2), (bx + px, by + py), (bx - px, by - py)], fill=stroke)
        if both:
            self.poly([(x1, y1), (sx + px, sy + py), (sx - px, sy - py)], fill=stroke)

    def arc(self, cx, cy, r, a1, a2, sw=0.8, stroke=INK):
        """Circular arc from angle a1 to a2 (degrees, SVG y-down), drawn counter-clockwise on screen."""
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        x2, y2 = cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2))
        large = 1 if abs(a2 - a1) > 180 else 0
        sweep = 1 if a2 > a1 else 0
        self.path(f"M{f(x1)},{f(y1)} A{f(r)},{f(r)} 0 {large} {sweep} {f(x2)},{f(y2)}", sw=sw, stroke=stroke)

    def text(self, x, y, s, size=BODY, bold=False, italic=False, anchor="start", fill=INK,
             halo=False, rotate=None):
        """One line of text with its baseline at y. Records its box for the checks."""
        assert size >= MIN_PT, f"{self.name}: {s!r} at {size} pt is under the {MIN_PT} pt floor"
        w = text_width(s, size, bold, italic)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        top, bot = y - 0.78 * size, y + 0.24 * size
        if rotate == -90:       # reads bottom to top; (x, y) is the baseline middle point
            box = (x - 0.78 * size, y - w / 2, x + 0.24 * size, y + w / 2)
        else:
            box = (x0, top, x0 + w, bot)
        if halo:
            self.rect(box[0] - 1.5, box[1] - 1, box[2] - box[0] + 3, box[3] - box[1] + 2,
                      fill=WHITE, stroke="none", sw=0)
        self.boxes.append((box, s))
        attrs = ' font-weight="bold"' if bold else ""
        attrs += ' font-style="italic"' if italic else ""
        if rotate == -90:
            self.add(f'<text x="{f(x)}" y="{f(y)}" font-size="{f(size)}" text-anchor="middle" '
                     f'transform="rotate(-90 {f(x)} {f(y)})" fill="{fill}"{attrs}>{escape(s)}</text>')
        else:
            self.add(f'<text x="{f(x)}" y="{f(y)}" font-size="{f(size)}" text-anchor="{anchor}" '
                     f'fill="{fill}"{attrs}>{escape(s)}</text>')
        return box

    def para(self, x, y, s, width, size=BODY, bold=False, italic=False, anchor="start", halo=False):
        """Wrapped text; y is the first baseline. Returns the baseline after the last line."""
        for ln in wrap(s, size, width, bold):
            self.text(x, y, ln, size, bold=bold, italic=italic, anchor=anchor, halo=halo)
            y += size * LH
        return y

    def box(self, x, y, w, h, head=None, body=None, fill=WHITE, stroke=INK, sw=0.8, dash=None,
            align="middle", pad=5, head_size=HEAD, body_size=BODY, valign="middle", rx=0):
        """Rectangle with a bold heading and wrapped body, checked to fit inside it."""
        self.rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, dash=dash, rx=rx)
        inner = w - 2 * pad
        hl = wrap(head, head_size, inner, True) if head else []
        bl = wrap(body, body_size, inner) if body else []
        th = len(hl) * head_size * LH + len(bl) * body_size * LH - (0.25 * (body_size if bl else head_size))
        assert th <= h - 2 * pad + 0.5, f"{self.name}: text overflows box {head or body!r}"
        top = y + pad + ((h - 2 * pad - th) / 2 if valign == "middle" else 0)
        tx = x + w / 2 if align == "middle" else x + pad
        yy = top + 0.78 * (head_size if hl else body_size)
        for ln in hl:
            self.text(tx, yy, ln, head_size, bold=True, anchor=align)
            yy += head_size * LH
        if hl and bl:
            yy += (body_size - head_size) * 0.78
        for ln in bl:
            self.text(tx, yy, ln, body_size, anchor=align)
            yy += body_size * LH

    def hatch_rect(self, x, y, w, h, pattern="hatch", stroke=INK, sw=0.8, dash=None):
        self.rect(x, y, w, h, fill=f"url(#{pattern})", stroke=stroke, sw=sw, dash=dash)

    def badge(self, cx, cy, n, r=7.5, size=8.5):
        """A numbered black disc with white digits (step numbers)."""
        self.circle(cx, cy, r, fill=INK, stroke=INK)
        self.text(cx, cy + 0.36 * size, str(n), size, bold=True, anchor="middle", fill=WHITE)

    def clip_rect(self, cid, x, y, w, h):
        self.clips.append(f'<clipPath id="{cid}"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" '
                          f'height="{f(h)}"/></clipPath>')

    # ---- output -----------------------------------------------------------
    def _check(self):
        for (b, s) in self.boxes:
            assert b[0] >= -0.5 and b[2] <= W + 0.5 and b[1] >= -0.5 and b[3] <= self.h + 0.5, \
                f"{self.name}: label leaves the canvas: {s!r} {b}"
        for i, (a, sa) in enumerate(self.boxes):
            for (b, sb) in self.boxes[i + 1:]:
                if a[0] < b[2] - 0.3 and b[0] < a[2] - 0.3 and a[1] < b[3] - 0.3 and b[1] < a[3] - 0.3:
                    raise AssertionError(f"{self.name}: labels overlap: {sa!r} / {sb!r}")

    def save(self):
        self._check()
        defs = (
            '<defs>'
            '<pattern id="hatch" patternUnits="userSpaceOnUse" width="5" height="5">'
            '<rect width="5" height="5" fill="#ffffff"/>'
            '<path d="M0,5 L5,0 M-1,1 L1,-1 M4,6 L6,4" stroke="#4d4d4d" stroke-width="0.9"/></pattern>'
            '<pattern id="hatchlight" patternUnits="userSpaceOnUse" width="6" height="6">'
            '<rect width="6" height="6" fill="#ffffff"/>'
            '<path d="M0,0 L6,6 M-1,5 L1,7 M5,-1 L7,1" stroke="#8c8c8c" stroke-width="0.7"/></pattern>'
            '<pattern id="cross" patternUnits="userSpaceOnUse" width="5" height="5">'
            '<rect width="5" height="5" fill="#ffffff"/>'
            '<path d="M0,0 L5,5 M5,0 L0,5" stroke="#4d4d4d" stroke-width="0.7"/></pattern>'
            '<pattern id="hlines" patternUnits="userSpaceOnUse" width="8" height="4">'
            '<rect width="8" height="4" fill="#ffffff"/>'
            '<path d="M0,2 L8,2" stroke="#8c8c8c" stroke-width="0.8"/></pattern>'
            '<pattern id="dots" patternUnits="userSpaceOnUse" width="6" height="6">'
            '<rect width="6" height="6" fill="#ffffff"/>'
            '<circle cx="1.5" cy="1.5" r="0.8" fill="#8c8c8c"/><circle cx="4.5" cy="4.5" r="0.8" fill="#8c8c8c"/></pattern>'
            + "".join(self.clips) +
            '</defs>')
        notes = "".join(f"\n<!-- {n} -->" for n in self.notes)
        svg = (f'<?xml version="1.0" encoding="UTF-8"?>\n'
               f'<!-- {self.desc} Original illustration by the author (EA1-2026, figures/build_svgs.py). -->'
               f'{notes}\n'
               f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {f(self.h)}" '
               f'width="{f(W)}pt" height="{f(self.h)}pt" font-family="{FAMILY}">\n'
               f'<title>{escape(self.desc)}</title>\n{defs}\n'
               f'<rect x="0" y="0" width="{W}" height="{f(self.h)}" fill="#ffffff"/>\n'
               + "\n".join(self.parts) + "\n</svg>\n")
        xml.dom.minidom.parseString(svg.encode("utf-8"))      # must be well-formed XML
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / self.name).write_text(svg, encoding="utf-8")
        print(f"wrote {self.name}  {W}x{f(self.h)}  ({len(self.boxes)} labels)")



# ---- shared helpers -----------------------------------------------------------
def label(g, x, y, s, tx, ty, size=BODY, anchor="start", bold=False):
    """A label at (tx, ty) (baseline) with a thin leader line from its nearest edge to the point (x, y)."""
    box = g.text(tx, ty, s, size, anchor=anchor, bold=bold)
    x0, top, x1, bot = box
    if x > x1 + 1:
        lx, ly = x1 + 2, ty - 0.3 * size
    elif x < x0 - 1:
        lx, ly = x0 - 2, ty - 0.3 * size
    else:
        lx, ly = min(max(x, x0), x1), (top - 1 if y < top else bot + 1)
    g.line(lx, ly, x, y, sw=0.5, stroke=DARK)
    g.circle(x, y, 1.2, fill=INK, stroke=INK, sw=0.3)
    return x1 - x0


def dim_v(g, x, y1, y2, s, side="right", size=BODY, bold=True, tick=5):
    """Vertical dimension line with end ticks and a label beside it."""
    g.arrow(x, (y1 + y2) / 2, x, y1, sw=0.7, head=4)
    g.arrow(x, (y1 + y2) / 2, x, y2, sw=0.7, head=4)
    g.line(x - tick, y1, x + tick, y1, sw=0.6)
    g.line(x - tick, y2, x + tick, y2, sw=0.6)
    lines = s.split("\n")
    yy = (y1 + y2) / 2 - (len(lines) - 1) * size * LH / 2 + 0.35 * size
    for ln in lines:
        if side == "right":
            g.text(x + tick + 3, yy, ln, size, bold=bold)
        else:
            g.text(x - tick - 3, yy, ln, size, bold=bold, anchor="end")
        yy += size * LH


# ============================================================================
# F1-F6. Keys and file numbers follow ORDER OF FIRST REFERENCE in the book
# (qa/fig_order_check.py; PLAN.md section 5).
# ============================================================================
def mid_arrow(g, x1, y1, x2, y2, head=6.0):
    """A filled arrowhead at the midpoint of the segment, pointing from 1 to 2."""
    a = math.atan2(y2 - y1, x2 - x1)
    mx, my = (x1 + x2) / 2 + head / 2 * math.cos(a), (y1 + y2) / 2 + head / 2 * math.sin(a)
    bx, by = mx - head * math.cos(a), my - head * math.sin(a)
    px, py = -math.sin(a) * head * 0.45, math.cos(a) * head * 0.45
    g.poly([(mx, my), (bx + px, by + py), (bx - px, by - py)], fill=INK)


def flow(g, points, sw=1.6, dash=None, arrows=True):
    """A connector run with a direction arrowhead on each segment long enough to take one."""
    g.polyline(points, sw=sw, dash=dash)
    if arrows:
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if math.hypot(x2 - x1, y2 - y1) >= 30:
                mid_arrow(g, x1, y1, x2, y2)


# ---- layout helpers shared by F1-F6 -------------------------------------------
OP = 12.0               # size of the operator glyph in a computation stack


def box_height(head, body, w, pad=5, head_size=HEAD, body_size=BODY):
    """Smallest height that Fig.box accepts for this heading and body at width w."""
    inner = w - 2 * pad
    hl = wrap(head, head_size, inner, True) if head else []
    bl = wrap(body, body_size, inner) if body else []
    th = len(hl) * head_size * LH + len(bl) * body_size * LH - 0.25 * (body_size if bl else head_size)
    return th + 2 * pad + 2


def text_block(g, x, cy, lines, size, bold=False, italic=False, anchor="start"):
    """Lines of text centred vertically on cy."""
    block = (len(lines) - 1) * size * LH + size
    y = cy - block / 2 + 0.78 * size
    for ln in lines:
        g.text(x, y, ln, size, bold=bold, italic=italic, anchor=anchor)
        y += size * LH


def stack(g, rows, y, bx=14, bw=178, nx=206, nw=248, gap=10):
    """A computation stack: one box per step (operator cell + bold name), a note beside it,
    and a down arrow between steps. rows = (operator, name, note, is_result).
    A result row has a heavy border and a pale fill AND an '=' operator, so tone never
    carries the meaning alone. Returns the y of the last box's bottom edge."""
    for i, (op, head, note, strong) in enumerate(rows):
        hl = wrap(head, HEAD, bw - 38, True)
        nl = wrap(note, SMALL, nw) if note else []
        hh = (len(hl) - 1) * HEAD * LH + HEAD
        nh = (len(nl) - 1) * SMALL * LH + SMALL if nl else 0
        h = max(hh + 12, nh + 8, 24)
        g.rect(bx, y, bw, h, fill=PALE if strong else WHITE, sw=1.6 if strong else 0.8)
        g.line(bx + 26, y, bx + 26, y + h, sw=0.6)
        if op:
            g.text(bx + 13, y + h / 2 + 0.36 * OP, op, OP, bold=True, anchor="middle")
        text_block(g, bx + 33, y + h / 2, hl, HEAD, bold=True)
        if nl:
            g.line(bx + bw + 1, y + h / 2, nx - 4, y + h / 2, sw=0.5, stroke=DARK, dash="1.5 1.5")
            text_block(g, nx, y + h / 2, nl, SMALL)
        if i < len(rows) - 1:
            g.arrow(bx + bw / 2, y + h, bx + bw / 2, y + h + gap, sw=1.0, head=4.5)
        y += h + gap
    return y - gap


# ----------------------------------------------------------------------------
# F1  Filing-status decision path (Ch2)
# ----------------------------------------------------------------------------
def f01():
    g = Fig("f01-filing-status-decision.svg", 400,
            "Figure F1: a decision path to the 2026 filing status. Three yes-or-no questions lead to "
            "qualifying surviving spouse, married filing jointly or separately, head of household or "
            "single, each with its 2026 standard deduction.")
    g.note("Standard deductions 2026: $32,200 MFJ/QSS, $24,150 HOH, $16,100 single and MFS: "
           "rp_2025_32 section 4.14(1) (KEY-FACTS-2026 section 1, FINAL). QSS tests: usc26_2 (a)(1)-(2). "
           "Married at year end, spouse died during the year: usc26_6013 (a)(2), (d)(1). Considered "
           "unmarried: usc26_2 (c); p501 (rule only). HOH qualifying person and parent rule: "
           "usc26_2 (b)(1)(A)-(B). Choose the lower tax: p501 (rule only).")
    qx, qw, ox, ow = 14, 266, 318, 136
    questions = [
        ("1. Spouse died in 2024 or 2025?",
         "And the taxpayer did not remarry before the end of 2026, could have filed jointly for the "
         "year of death, and kept up the main home of a dependent son, daughter or stepchild for all "
         "of 2026."),
        ("2. Married on December 31, 2026?",
         "A spouse who died during 2026 counts (unless the taxpayer remarried). Answer No if every "
         "\"considered unmarried\" test is met: separate return, over half the home's cost paid, "
         "spouse out of the home for the last 6 months, home of the taxpayer's dependent child for "
         "over half the year."),
        ("3. Kept up a home for a qualifying person?",
         "The taxpayer paid over half the year's cost of the home, and a qualifying person lived there "
         "over half the year. Paying over half the cost of a dependent parent's own home also counts."),
    ]
    outcomes = [
        ("Qualifying surviving spouse", "$32,200 standard deduction; joint brackets"),
        ("Married filing jointly or separately", "Jointly: $32,200. Separately: $16,100 each if neither itemizes"),
        ("Head of household", "$24,150 standard deduction"),
    ]
    g.text(qx + qw / 2, 14, "START", BODY, bold=True, anchor="middle")
    g.arrow(qx + qw / 2, 17, qx + qw / 2, 30, sw=1.2, head=5)
    y = 30
    for (qh_, qb), (oh_, ob) in zip(questions, outcomes):
        qh = box_height(qh_, qb, qw, body_size=SMALL)
        oh = box_height(oh_, ob, ow, body_size=SMALL)
        g.box(qx, y, qw, qh, head=qh_, body=qb, body_size=SMALL, align="start")
        cy = y + qh / 2
        g.box(ox, cy - oh / 2, ow, oh, head=oh_, body=ob, body_size=SMALL, sw=1.8, rx=7, fill=PALE)
        g.arrow(qx + qw, cy, ox, cy, sw=1.2, head=5)
        g.text((qx + qw + ox) / 2, cy - 4, "Yes", BODY, bold=True, anchor="middle")
        y += qh
        g.arrow(qx + qw / 2, y, qx + qw / 2, y + 22, sw=1.2, head=5)
        g.text(qx + qw / 2 + 6, y + 14, "No", BODY, bold=True)
        y += 22
    sh = box_height("Single", "$16,100 standard deduction", ow, body_size=SMALL)
    g.box(qx + qw / 2 - ow / 2, y, ow, sh, head="Single", body="$16,100 standard deduction",
          body_size=SMALL, sw=1.8, rx=7, fill=PALE)
    y += sh + 16
    y = g.para(qx, y, "Rounded boxes are filing statuses; square boxes are questions. When more than one "
               "status fits, the taxpayer may choose the one with the lower tax. Amounts are 2026 "
               "standard deductions before any additional amount for age or blindness.",
               W - 2 * qx, size=SMALL, italic=True)
    g.h = math.ceil(y - SMALL * LH + 8)
    g.save()


RULES3 = ("1. No other taxpayer can claim the client as a dependent.\n2. Generally, the person files "
          "no joint return.\n3. The person is a U.S. citizen or national, or a resident of the United "
          "States, Canada or Mexico.")


# ----------------------------------------------------------------------------
# F2  Qualifying child vs qualifying relative (Ch3)
# ----------------------------------------------------------------------------
def f02():
    g = Fig("f02-qualifying-child-vs-relative.svg", 400,
            "Figure F2: the three rules every dependent must pass, then the qualifying-child tests "
            "beside the qualifying-relative tests, test by test, for 2026.")
    g.note("Every-dependent rules: usc26_152 (b)(1)-(3). Qualifying child: usc26_152 (c)(1)-(3), (f)(1), "
           "(f)(2), (f)(4). Qualifying relative: usc26_152 (d)(1)-(2), (d)(3). Gross income test $5,300 "
           "for 2026: rp_2025_32 section 4.23 (KEY-FACTS-2026 section 1, FINAL).")
    x0 = 14
    gh = box_height("Every dependent first passes three rules",
                    RULES3, W - 2 * x0, body_size=SMALL)
    g.box(x0, 8, W - 2 * x0, gh, head="Every dependent first passes three rules",
          body=RULES3, body_size=SMALL, sw=1.2, align="start")
    y = 8 + gh
    g.arrow(W / 2, y, W / 2, y + 14, sw=1.2, head=5)
    y += 14
    cols = [(x0, 82), (x0 + 82, 179), (x0 + 82 + 179, 179)]
    head = ["Test", "Qualifying child", "Qualifying relative"]
    NONE = None
    rows = [
        ("Relationship",
         "Son, daughter, stepchild, eligible foster child, brother or sister (full, half or step), or a "
         "descendant of any of them",
         "A child or descendant, sibling, parent or ancestor, stepparent, niece, nephew, aunt, uncle or "
         "in-law; anyone else only as a household member all year"),
        ("Residency",
         "Lived with the client over half the year (temporary absences count)",
         "None for the listed relatives; anyone else lives in the home all year"),
        ("Age",
         "Younger than the client and under 19, or a student under 24; any age if permanently and "
         "totally disabled",
         NONE),
        ("Support",
         "The child did not provide over half of his or her own support",
         "The client provided over half of total support (or a multiple support agreement)"),
        ("Gross income",
         NONE,
         "Less than $5,300 for 2026"),
        ("Joint return",
         "Files no joint return, unless it is filed only to claim a refund",
         "The every-dependent rule above applies"),
        ("Not a qualifying child",
         NONE,
         "Not the qualifying child of the client or of any other taxpayer"),
    ]
    pad = 4
    hh = 18
    for (cx, cw), s in zip(cols, head):
        g.rect(cx, y, cw, hh, fill=PALE, sw=1.2)
        g.text(cx + pad, y + 12.5, s, HEAD, bold=True)
    y += hh
    for name, qc, qr in rows:
        cells = [(name, True), (qc, False), (qr, False)]
        lines = []
        for (cx, cw), (s, bold) in zip(cols, cells):
            lines.append(wrap(s if s else "No test", SMALL if not bold else BODY, cw - 2 * pad, bold))
        h = max(((len(l) - 1) * (BODY if i == 0 else SMALL) * LH + (BODY if i == 0 else SMALL))
                for i, l in enumerate(lines)) + 9
        for i, ((cx, cw), (s, bold), ls) in enumerate(zip(cols, cells, lines)):
            g.rect(cx, y, cw, h, fill=FAINT if s is None else WHITE, sw=0.8)
            if s is None:
                text_block(g, cx + cw / 2, y + h / 2, ["No test"], SMALL, italic=True, anchor="middle")
            else:
                text_block(g, cx + pad, y + h / 2, ls, BODY if bold else SMALL, bold=bold)
        y += h
    y += 14
    y = g.para(x0, y, "A qualifying child has no gross income test; a qualifying relative has no age test. "
               "Shaded cells read \"No test.\" Chapter 3 gives the tiebreaker rules for a child two "
               "taxpayers could claim.", W - 2 * x0, size=SMALL, italic=True)
    g.h = math.ceil(y - SMALL * LH + 8)
    g.save()


# ----------------------------------------------------------------------------
# F3  From gross income to refund or balance due (Ch3)
# ----------------------------------------------------------------------------
def f03():
    g = Fig("f03-income-to-taxable-income.svg", 600,
            "Figure F3: the path of an individual return for 2026, from gross income through "
            "adjustments, AGI, deductions including Schedule 1-A and the QBI deduction, taxable income, "
            "tax and credits to the refund or balance due.")
    g.note("FEIE $132,900: rp_2025_32 4.39. Student loan interest $2,500: rp_2025_32 4.29. Educator "
           "$350: rp_2025_32 4.12. Standard deductions $32,200/$24,150/$16,100: rp_2025_32 4.14(1). "
           "Tips $25,000: usc26_224 (b)(1). Overtime $12,500/$25,000: usc26_225 (b). Car-loan interest "
           "$10,000: usc26_163 (h)(4). Senior $6,000: usc26_151 (d)(5)(C). Non-itemizer charity "
           "$1,000/$2,000: usc26_170 (p). Below-AGI deductions allowed with the standard deduction: "
           "usc26_63 (b). Refundable CTC $1,700: rp_2025_32 4.05. AOTC 40 percent refundable: "
           "usc26_25a (i). All KEY-FACTS-2026 FINAL rows. No form facsimile; no line numbers.")
    rows = [
        ("", "Gross income",
         "All income from whatever source; a citizen or resident reports worldwide income. Gifts and "
         "inheritances received are not income.", False),
        ("−", "Exclusions",
         "For example, the foreign earned income exclusion, up to $132,900 for 2026, if elected", False),
        ("−", "Adjustments to income",
         "Deductible half of self-employment tax, traditional IRA, HSA, student loan interest (up to "
         "$2,500), educator expenses (up to $350), self-employed health insurance", False),
        ("=", "Adjusted gross income (AGI)",
         "Most phase-outs are measured from AGI or from a modified AGI", True),
        ("−", "Standard or itemized deductions",
         "Whichever is larger. 2026 standard deduction: $32,200 joint or QSS; $24,150 head of "
         "household; $16,100 single or MFS", False),
        ("−", "QBI deduction and Schedule 1-A deductions",
         "Allowed whether or not the client itemizes. Schedule 1-A: tips (up to $25,000), overtime "
         "premium (up to $12,500; $25,000 joint), car-loan interest (up to $10,000), senior ($6,000 "
         "each, age 65+). A non-itemizer also deducts cash gifts to charity, up to $1,000 ($2,000 "
         "joint).", False),
        ("=", "Taxable income", "", True),
        ("", "Tax",
         "Rate schedule for the filing status; lower rates for qualified dividends and net capital "
         "gain; plus any AMT", False),
        ("−", "Nonrefundable credits",
         "Reduce the tax but stop at zero (for example, the child and dependent care credit)", False),
        ("+", "Other taxes",
         "For example, self-employment tax, the Additional Medicare Tax and the net investment income "
         "tax", False),
        ("=", "Total tax", "", True),
        ("−", "Payments and refundable credits",
         "Withholding, estimated payments, the refundable child tax credit (up to $1,700 per child) "
         "and 40% of the American opportunity credit", False),
        ("=", "Refund or balance due", "", True),
    ]
    y = stack(g, rows, 8)
    y += 16
    y = g.para(14, y, "Read down the left column. Each note on the right gives examples and 2026 amounts; "
               "a heavy box with = is a result line.", W - 28, size=SMALL, italic=True)
    g.h = math.ceil(y - SMALL * LH + 8)
    g.save()


# ----------------------------------------------------------------------------
# F4  Capital gain and loss netting (Ch6)
# ----------------------------------------------------------------------------
def f04():
    g = Fig("f04-capital-gain-netting.svg", 400,
            "Figure F4: netting capital gains and losses in three steps, the three possible results, "
            "the $3,000 loss limit and the carryover, with a worked example.")
    g.note("Short-term means held 1 year or less, long-term more than 1 year: usc26_1222 (1)-(4). "
           "Net capital gain: usc26_1222 (11). Loss limit $3,000 ($1,500 MFS): usc26_1211 (b) "
           "(KEY-FACTS-2026 section 6, FINAL). Carryover, character kept, deducted amount treated as "
           "short-term gain: usc26_1212 (b)(1)-(2). Worked example from Chapter 6.")
    lw, gap = 210, 20
    tops = [("Short-term: held 1 year or less",
             "Short-term gains minus short-term losses = net short-term gain or loss"),
            ("Long-term: held more than 1 year",
             "Long-term gains minus long-term losses = net long-term gain or loss")]
    h1 = max(box_height(a, b, lw) for a, b in tops) + 6
    for i, (a, b) in enumerate(tops):
        x = 14 + i * (lw + gap + 4)
        g.box(x, 10, lw, h1, head=a, body=b, sw=1.0)
        g.badge(x + 10, 10 + 10, i + 1, r=7, size=8)
    y = 10 + h1
    mx = W / 2
    s3w = 300
    s3 = ("Net the two results against each other",
          "Only when one result is a gain and the other a loss. Two gains, or two losses, keep "
          "their own character.")
    h3 = box_height(*s3, s3w) + 4
    y3 = y + 26
    for i in range(2):
        cx = 14 + i * (lw + gap + 4) + lw / 2
        g.polyline([(cx, y), (cx, y + 10), (mx + (-40 if i == 0 else 40), y + 10)], sw=1.0)
        g.arrow(mx + (-40 if i == 0 else 40), y + 10, mx + (-40 if i == 0 else 40), y3, sw=1.0, head=5)
    g.box(mx - s3w / 2, y3, s3w, h3, head=s3[0], body=s3[1], sw=1.0)
    g.badge(mx - s3w / 2 + 10, y3 + 10, 3, r=7, size=8)
    y = y3 + h3
    ow = 140
    outs = [("Net long-term gain", "Above any net short-term loss, it is net capital gain: taxed at the "
                                   "lower capital gain rates"),
            ("Net short-term gain", "Taxed at ordinary income rates"),
            ("Overall net loss", "Deduct up to $3,000 against other income ($1,500 married filing "
                                 "separately)")]
    ho = max(box_height(a, b, ow, body_size=SMALL) for a, b in outs)
    yo = y + 26
    xs = [14, 164, 314]
    g.line(xs[0] + ow / 2, y + 12, xs[2] + ow / 2, y + 12, sw=1.0)
    g.line(mx, y, mx, y + 12, sw=1.0)
    for x, (a, b) in zip(xs, outs):
        g.arrow(x + ow / 2, y + 12, x + ow / 2, yo, sw=1.0, head=5)
        g.box(x, yo, ow, ho, head=a, body=b, body_size=SMALL, sw=1.8, rx=7, fill=PALE)
    y = yo + ho
    cw_ = ow
    cb = ("Carryover", "The unused loss carries forward with no time limit and keeps its short-term or "
                       "long-term character. This year's deduction uses up short-term loss first.")
    hc = box_height(cb[0], cb[1], cw_, body_size=SMALL)
    yc = y + 22
    g.arrow(xs[2] + ow / 2, y, xs[2] + ow / 2, yc, sw=1.0, head=5)
    g.box(xs[2], yc, cw_, hc, head=cb[0], body=cb[1], body_size=SMALL, sw=1.0)
    ew = xs[2] - 14 - 16
    ex = ("Worked example (single, 2026)",
          "Net short-term loss 5,000 and net long-term loss 2,000: two losses, nothing to cross-net. "
          "Together they are a net capital loss of 5,000 + 2,000 = 7,000. Deduct 3,000, taken from the short-term loss first. "
          "Carry to 2027: short-term 5,000 - 3,000 = 2,000, and long-term 2,000.")
    he = max(box_height(ex[0], ex[1], ew, body_size=SMALL), hc)
    g.box(14, yc, ew, he, head=ex[0], body=ex[1], body_size=SMALL, dash="4 2", align="start")
    y = yc + max(he, hc) + 16
    y = g.para(14, y, "Badges 1 to 3 are the netting steps; rounded boxes are the possible results. "
               "Two gains can both occur, each taxed at its own rates.", W - 28, size=SMALL, italic=True)
    g.h = math.ceil(y - SMALL * LH + 8)
    g.save()


# ----------------------------------------------------------------------------
# F5  The AMT computation (Ch10)
# ----------------------------------------------------------------------------
def f05():
    g = Fig("f05-amt-flow.svg", 500,
            "Figure F5: the 2026 alternative minimum tax computation, from regular taxable income "
            "through AMTI, the exemption and its phase-out, and the 26 and 28 percent rates to the "
            "tentative minimum tax compared with the regular tax.")
    g.note("AMT exemption $140,200 / $90,100 / $70,100, phase-out from $1,000,000 / $500,000 / $500,000, "
           "28 percent rate from $244,500 ($122,250 MFS): rp_2025_32 4.10 (KEY-FACTS-2026 section 5, "
           "FINAL). 50 cents per dollar from 2026: pl119_21 70107. Structure: usc26_55 (a), (b)(1), (b)(3). "
           "Adjustments: usc26_56 (b)(1), (b)(3); preference: usc26_57 (a)(5).")
    rows = [
        ("", "Regular taxable income", "The starting point, from the regular return", False),
        ("+", "Adjustments and preferences",
         "For example, state and local taxes deducted, the standard deduction, the spread on an "
         "incentive stock option exercise, private activity bond interest", False),
        ("=", "AMTI", "Alternative minimum taxable income", True),
        ("−", "Exemption, after any phase-out",
         "2026: $140,200 joint or QSS; $90,100 single or head of household; $70,100 MFS. Reduced by "
         "50 cents for each dollar of AMTI over $1,000,000 (joint or QSS) or $500,000 (all others)", False),
        ("=", "Taxable excess", "", True),
        ("×", "26% and 28% rates",
         "26% up to $244,500 of taxable excess ($122,250 MFS), 28% above it. Net capital gain and "
         "qualified dividends keep their lower rates.", False),
        ("=", "Tentative minimum tax", "", True),
        ("−", "Regular tax", "The tax figured on the regular return", False),
        ("=", "AMT", "Owed only when the tentative minimum tax is larger; otherwise the AMT is zero", True),
    ]
    y = stack(g, rows, 8)
    y += 16
    y = g.para(14, y, "A heavy box with = is a result line. The AMT is figured on Form 6251.",
               W - 28, size=SMALL, italic=True)
    g.h = math.ceil(y - SMALL * LH + 8)
    g.save()


# ----------------------------------------------------------------------------
# F6  The estate tax computation (Ch13)
# ----------------------------------------------------------------------------
def f06():
    g = Fig("f06-estate-tax-computation.svg", 500,
            "Figure F6: the federal estate tax computation for a 2026 decedent, from the gross estate "
            "through deductions, the taxable estate, adjusted taxable gifts and the tentative tax to the "
            "applicable credit, with a worked example.")
    g.note("Basic exclusion amount $15,000,000 for 2026: usc26_2010 (c)(3)(A); rp_2025_32 2.14 "
           "(KEY-FACTS-2026 section 8, FINAL). Structure: usc26_2001 (a)-(b); credit: usc26_2010 (a), "
           "(c)(1)-(2), (d). Marital deduction no cap: usc26_2056 (a). Deductions list and gross estate "
           "contents: p559 (rules only). 40 percent top rate: usc26_2001 (c). Worked example from "
           "Chapter 13. No rate-schedule dollar breakpoints printed.")
    rows = [
        ("", "Gross estate",
         "Everything owned, or treated as owned, at death: property, life insurance the decedent "
         "owned, retirement benefits payable to heirs, certain transfers within 3 years of death", False),
        ("−", "Deductions",
         "Funeral costs, debts, the marital deduction (no dollar cap), the charitable deduction, state "
         "death taxes", False),
        ("=", "Taxable estate", "", True),
        ("+", "Adjusted taxable gifts",
         "Taxable gifts made after 1976 that are not already in the gross estate", False),
        ("=", "Tax base", "", True),
        ("×", "Tentative tax",
         "The unified rate schedule applied to the tax base; every dollar above the exclusion is taxed "
         "at 40%", False),
        ("−", "Gift tax payable on lifetime gifts", "Keeps the same dollars from being taxed twice", False),
        ("−", "Applicable (unified) credit",
         "The tax on the applicable exclusion amount: the $15,000,000 basic exclusion for 2026, plus "
         "any DSUE amount from a deceased spouse", False),
        ("=", "Estate tax", "The credit can reduce the tax to zero but never creates a refund", True),
    ]
    y = stack(g, rows, 8)
    y += 14
    ex = ("Worked example (2026 decedent, no lifetime taxable gifts, no DSUE)",
          "Gross estate 19,000,000 - funeral costs and debts 250,000 - marital 3,000,000 - charitable "
          "500,000 = taxable estate 15,250,000. Tax base 15,250,000 - 15,000,000 exclusion = 250,000 "
          "taxed; 0.40 x 250,000 = 100,000 estate tax.")
    he = box_height(ex[0], ex[1], W - 28, body_size=SMALL)
    g.box(14, y, W - 28, he, head=ex[0], body=ex[1], body_size=SMALL, dash="4 2", align="start")
    y += he + 16
    y = g.para(14, y, "A heavy box with = is a result line. Lifetime gifts are added to the base, "
               "never subtracted as a deduction.", W - 28, size=SMALL, italic=True)
    g.h = math.ceil(y - SMALL * LH + 8)
    g.save()


FIGURES = [f01, f02, f03, f04, f05, f06]

if __name__ == "__main__":
    import sys
    failed = []
    for fn in FIGURES:
        if len(sys.argv) > 1 and fn.__name__ not in sys.argv[1:]:
            continue
        try:
            fn()
        except AssertionError as e:
            failed.append(f"{fn.__name__}: {e}")
    for msg in failed:
        print("FAIL", msg)
    sys.exit(1 if failed else 0)
