#!/usr/bin/env python3
"""Draw the EA3-2026 figures F1-F6 as original black-and-white SVG line art.

The Fig helper API (Fig, wrap, box_height, stack, decision, down, example, footer, ...)
is ported unchanged from EA2-2026 figures/build_svgs.py (itself from EA1-2026 and EPA608
Book 1); only the six figures below are new (2026-11-25), as planned in PLAN.md section 5:
F1 practice rights (Ch2), F2 Form 2848 vs Form 8821 (Ch6), F3 the three statutes of
limitations (Ch8), F4 CDP hearing vs Collection Appeals Program (Ch9), F5 from examination
to the Tax Court (Ch11), F6 the e-file signature, acknowledgment and reject flow (Ch13).
Nothing is copied or traced from IRS forms, IRS publication art, PSI material or any prep
vendor's art, no form or notice facsimile is drawn (forms are named in words), and no
Part 1 or Part 2 figure is reused. Every SVG has a viewBox 468 units wide and is placed
at 6.5 in (468 / 72), so a font size of N in this file prints at N pt. The floor is 7 pt
(MIN_PT); this script refuses to write a label below it, a label that leaves the canvas,
or two labels whose boxes overlap. Meaning is never carried by tone alone.

No dollar figure is printed in any of the six figures. Time periods are printed only
where a STATUTORY or FINAL row of tools/refcache/KEY-FACTS-2026-PROCEDURE.md, or the
chapter's own cached source, states them; the facts printed in each figure are logged,
with their sources, in figures/SOURCES.md and as an XML comment at the top of each SVG.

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
               f'<!-- {self.desc} Original illustration by the author (EA3-2026, figures/build_svgs.py). -->'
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



# ---- decision-path helper for F5 and F6 ----------------------------------------
QX, QW, OX, OW = 14, 262, 314, 140


def decision(g, y, qhead, qbody, out_head, out_body, yes="Yes"):
    """A square question box at the left and a rounded result box at the right joined by a
    labelled arrow. Both boxes share one height so the arrow is level. Returns the y of
    the bottom edge."""
    h = max(box_height(qhead, qbody, QW, body_size=SMALL),
            box_height(out_head, out_body, OW, body_size=SMALL))
    g.box(QX, y, QW, h, head=qhead, body=qbody, body_size=SMALL, align="start")
    g.box(OX, y, OW, h, head=out_head, body=out_body, body_size=SMALL, sw=1.8, rx=7, fill=PALE)
    cy = y + h / 2
    g.arrow(QX + QW, cy, OX, cy, sw=1.2, head=5)
    g.text((QX + QW + OX) / 2, cy - 4, yes, BODY, bold=True, anchor="middle")
    return y + h


def down(g, y, label="No", length=22):
    """A down arrow under the question column with its label. Returns the new y."""
    g.arrow(QX + QW / 2, y, QX + QW / 2, y + length, sw=1.2, head=5)
    g.text(QX + QW / 2 + 6, y + length * 0.64, label, BODY, bold=True)
    return y + length


def example(g, y, head, body):
    """A dashed worked-example box across the page. Returns the y of its bottom edge."""
    h = box_height(head, body, W - 28, body_size=SMALL)
    g.box(14, y, W - 28, h, head=head, body=body, body_size=SMALL, dash="4 2", align="start")
    return y + h


def footer(g, y, s):
    y = g.para(14, y, s, W - 28, size=SMALL, italic=True)
    g.h = math.ceil(y - SMALL * LH + 8)
    g.save()


# ----------------------------------------------------------------------------


# ---- extra layout helpers for EA3-2026 ------------------------------------------
def vbox(g, x, y, w, head, body, size=SMALL, **kw):
    """A box sized to its text; returns its bottom edge."""
    h = box_height(head, body, w, body_size=size)
    g.box(x, y, w, h, head=head, body=body, body_size=size, align="start", **kw)
    return y + h


def varrow(g, x, y, length=12):
    g.arrow(x, y, x, y + length, sw=1.1, head=4.5)
    return y + length


def tick_mark(g, x, y, size=5.0):
    """A drawn check mark (shape, not tone) with its lower point near (x, y)."""
    g.polyline([(x - size * 0.55, y - size * 0.45), (x - size * 0.1, y), (x + size * 0.7, y - size)],
               sw=1.4)


def cross_mark(g, x, y, size=4.0):
    g.line(x - size / 2, y - size, x + size / 2, y, sw=1.3)
    g.line(x - size / 2, y, x + size / 2, y - size, sw=1.3)


# ----------------------------------------------------------------------------
# F1  Who may practice before the IRS, and how far (Ch2)
# ----------------------------------------------------------------------------
def f01():
    g = Fig("f01-practice-rights.svg", 400,
            "Figure F1: who may represent taxpayers before the IRS and how far the right reaches. "
            "Attorneys, CPAs and enrolled agents have unlimited rights; enrolled actuaries and "
            "enrolled retirement plan agents are limited to retirement plan matters; an Annual "
            "Filing Season Program record holder may represent only in examinations of returns "
            "the holder prepared and signed; a PTIN holder with neither may only prepare returns.")
    g.note("Attorneys and CPAs, written declaration: cfr31_10_3 (a), (b); definitions cfr31_10_2 "
           "(a)(1), (a)(2). Enrolled agents: cfr31_10_3 (c); unlimited rights: irs_afsp. Enrolled "
           "actuaries: cfr31_10_3 (d)(1)-(2). Enrolled retirement plan agents: cfr31_10_3 (e)(2). "
           "Same Circular 230 duties: cfr31_10_3 (d)(3), (e)(3). AFSP record holders, limited "
           "representation: rp_2014_42 (6.01); irs_afsp. PTIN holders without a credential or "
           "record: rp_2014_42 (6.02). Limited practice: cfr31_10_7 (c)(1). No dollar figures or dates.")
    LX, LW, CX, CW, GAP = 14, 100, 122, 332, 6
    bands = [
        ("Unlimited", "Any tax matter, before any IRS function", None, [
            ("Attorney", "In good standing with a state's highest-court bar; files a written declaration"),
            ("CPA", "Qualified to practice as a CPA in a state; files a written declaration"),
            ("Enrolled agent", "Enrolled under Circular 230 and in active status"),
        ]),
        ("Limited by subject", "Retirement plan matters only", None, [
            ("Enrolled actuary", "Only issues under the retirement plan Code sections Circular 230 "
             "lists, after a written declaration"),
            ("Enrolled retirement plan agent", "Only the listed Employee Plans programs and the "
             "5300 and 5500 series forms"),
        ]),
        ("Limited by return and forum", "Examinations of the holder's own returns", "4 2", [
            ("Annual Filing Season Program record holder",
             "Only an examination of a return or refund claim the holder prepared and signed, with "
             "a valid record for that year and the current year; before revenue agents, customer "
             "service staff and the Taxpayer Advocate Service, never Appeals, revenue officers or "
             "Counsel"),
        ]),
        ("No representation", "Return preparation only", "1.5 1.5", [
            ("PTIN holder with no credential or record",
             "May prepare returns for pay but may not represent the client before the IRS"),
        ]),
    ]
    y = 8
    for i, (lhead, lbody, dash, items) in enumerate(bands):
        n = len(items)
        iw = (CW - GAP * (n - 1)) / n
        h = max([box_height(lhead, lbody, LW, body_size=SMALL)]
                + [box_height(hd, bd, iw, body_size=SMALL) for hd, bd in items])
        g.box(LX, y, LW, h, head=lhead, body=lbody, body_size=SMALL, fill=PALE, rx=5,
              sw=1.8 if i == 0 else 0.8)
        for k, (hd, bd) in enumerate(items):
            g.box(CX + k * (iw + GAP), y, iw, h, head=hd, body=bd, body_size=SMALL, align="start",
                  sw=1.8 if i == 0 else 0.8, dash=dash)
        y += h
        if i < len(bands) - 1:
            g.arrow(LX + LW / 2, y, LX + LW / 2, y + 14, sw=1.1, head=4.5)
            g.text(LX + LW / 2 + 6, y + 10, "narrower", SMALL, italic=True)
            y += 14
    y += 16
    footer(g, y, "Read the bands from the top down: the right to represent narrows at each step. "
           "Every practitioner, whatever the scope, is bound by Circular 230. Some people may also "
           "appear in a limited role without being practitioners, such as for themselves, an "
           "immediate family member or their full-time employer.")


# ----------------------------------------------------------------------------
# F2  Form 2848 vs Form 8821 (Ch6)
# ----------------------------------------------------------------------------
def f02():
    g = Fig("f02-2848-vs-8821.svg", 400,
            "Figure F2: what Form 2848 (power of attorney) and Form 8821 (tax information "
            "authorization) let the named person do, row by row, with a drawn check mark for yes "
            "and a cross for no.")
    g.note("Form 2848 named representatives and default authority: i2848 (Line 2; Authority "
           "Granted); line 5a extra acts and line 5b withheld acts: f2848 (lines 5a, 5b); line 6 "
           "retention: f2848 (line 6), cfr26_601_505 (a)(1). Form 8821 purpose and limits: i8821 "
           "(Purpose of Form); line 5 retention: i8821 (Line 5). Filing Form 2848 does not revoke "
           "Form 8821: i2848 (Line 6). CAF records powers of attorney and tax information "
           "authorizations for matters tied to a tax period: cfr26_601_506 (d)(1), (d)(3)(i). "
           "No refund check endorsement: i2848 (Authority Granted); i8821 (Purpose of Form). "
           "Not a form facsimile: no form layout or line art is drawn.")
    QX_, QW_, AX, AW, BX, BW = 14, 196, 214, 122, 340, 114
    hh = 30
    g.rect(QX_, 8, QW_, hh, fill=WHITE)
    g.text(QX_ + 6, 8 + 19, "What the named person may do", HEAD, bold=True)
    g.box(AX, 8, AW, hh, head="Form 2848", body="Power of attorney", body_size=SMALL, fill=PALE, sw=1.4)
    g.box(BX, 8, BW, hh, head="Form 8821", body="Tax information authorization", body_size=SMALL,
          fill=PALE, sw=1.4)
    rows = [
        ("Who may be named", ("", "Individuals eligible to practice"), ("", "Any individual or entity")),
        ("See and receive the client's confidential tax information", ("Y", "Yes"), ("Y", "Yes")),
        ("Speak for the client and argue a position", ("Y", "Yes"), ("N", "No")),
        ("Sign agreements, consents and waivers", ("Y", "Yes, unless line 5b withholds it"), ("N", "No")),
        ("Substitute or add a representative", ("Y", "Only if line 5a grants it"), ("N", "No")),
        ("Recorded on the CAF for matters tied to a tax period", ("Y", "Yes"), ("Y", "Yes")),
        ("A new form revokes earlier ones of the same type for the same matters",
         ("Y", "Yes, unless line 6 keeps them"), ("Y", "Yes, unless line 5 keeps them")),
        ("Endorse or cash a refund check", ("N", "Never"), ("N", "Never")),
    ]
    y = 8 + hh
    for q, a, b in rows:
        ql = wrap(q, BODY, QW_ - 12)
        al = wrap(a[1], SMALL, AW - (24 if a[0] else 12))
        bl = wrap(b[1], SMALL, BW - (24 if b[0] else 12))
        h = max(len(ql) * BODY * LH, len(al) * SMALL * LH, len(bl) * SMALL * LH) + 10
        g.rect(QX_, y, QW_, h)
        g.rect(AX, y, AW, h)
        g.rect(BX, y, BW, h)
        text_block(g, QX_ + 6, y + h / 2, ql, BODY)
        for (mark, txt), (cx, cw), lines in (((a[0], a[1]), (AX, AW), al), ((b[0], b[1]), (BX, BW), bl)):
            tx = cx + 6
            if mark == "Y":
                tick_mark(g, cx + 9, y + h / 2 + 2.5)
                tx = cx + 18
            elif mark == "N":
                cross_mark(g, cx + 9, y + h / 2 + 2)
                tx = cx + 18
            text_block(g, tx, y + h / 2, lines, SMALL)
        y += h
    y += 16
    footer(g, y, "A check mark means yes and a cross means no. Filing a Form 2848 never revokes a "
           "Form 8821, and a CAF number identifies a representative without being permission "
           "to practice.")


# ----------------------------------------------------------------------------
# F3  The three statutes of limitations on one timeline (Ch8)
# ----------------------------------------------------------------------------
def f03():
    g = Fig("f03-three-statutes.svg", 400,
            "Figure F3: the assessment, refund and collection statutes of limitations on one "
            "timeline measured in years from the filing of a timely return: 3 years to assess "
            "(6 for a large omission, no limit for fraud or no return), 3 years from filing or "
            "2 from payment to claim a refund, and 10 years from assessment to collect.")
    g.note("Assessment 3 years after filing, early return deemed filed on the due date: usc26_6501 "
           "(a), (b)(1). Omission over 25 percent of gross income stated, 6 years: usc26_6501 "
           "(e)(1)(A). False or fraudulent return, no return: any time: usc26_6501 (c)(1), (c)(3). "
           "Collection 10 years after assessment: usc26_6502 (a)(1); suspensions: usc26_6503 (a), "
           "(c), (h); usc26_6330 (e)(1). Refund claim 3 years from filing or 2 years from payment, "
           "lookback: usc26_6511 (a), (b)(2). KEY-FACTS-2026-PROCEDURE section 3 (STATUTORY). "
           "No dollar figures; no calendar dates (the axis counts years from filing).")
    X0, X1, YEARS = 30, 444, 11
    sx = lambda yr: X0 + (X1 - X0) * yr / YEARS
    y = 14
    g.text(X0, y, "Years after a timely return is filed (assessment of the tax shown assumed at filing)",
           SMALL, italic=True)
    y += 10
    BAR = 16

    def row(y, title, who):
        g.text(X0, y + 9, title, HEAD, bold=True)
        g.text(X1, y + 9, who, SMALL, italic=True, anchor="end")
        return y + 15

    # assessment
    y = row(y, "Assessment statute", "the IRS's time to assess")
    g.rect(sx(0), y, sx(3) - sx(0), BAR, fill=PALE, sw=1.4)
    g.text(sx(0) + 4, y + 11, "3 years after filing (ASED)", BODY, bold=True)
    g.rect(sx(3), y, sx(6) - sx(3), BAR, fill=WHITE, sw=1.0, dash="4 2")
    g.text(sx(3) + 4, y + 11, "to 6 years", BODY)
    g.arrow(sx(6), y + BAR / 2, sx(8.6), y + BAR / 2, sw=1.0, head=4.5, dash="1.5 2")
    g.text(sx(8.7), y + 11, "no limit", BODY, bold=True)
    y += BAR + 4
    y = g.para(sx(0), y + 8, "Dashed: omitted gross income over 25 percent of the gross income "
               "stated on the return. Arrow: a false or fraudulent return, or no return at all, "
               "can be assessed at any time.", X1 - X0, size=SMALL) + 6
    # refund
    y = row(y, "Refund statute", "the taxpayer's time to claim")
    g.hatch_rect(sx(0), y, sx(3) - sx(0), BAR, sw=1.4)
    g.text(sx(3) + 4, y + 11, "3 years after filing, or 2 years after payment if later (RSED)",
           BODY, bold=True)
    y += BAR + 4
    y = g.para(sx(0), y + 8, "Amount limit: a claim inside the 3 years recovers tax paid in the "
               "3 years before it, plus any filing extension; a later claim recovers only tax "
               "paid in the 2 years before it.", X1 - X0, size=SMALL) + 6
    # collection
    y = row(y, "Collection statute", "the IRS's time to collect")
    g.rect(sx(0), y, sx(10) - sx(0), BAR, fill=WHITE, sw=1.8)
    g.text(sx(0) + 4, y + 11, "10 years after each assessment (CSED)", BODY, bold=True)
    y += BAR + 4
    y = g.para(sx(0), y + 8, "Each assessment starts its own 10 years. The clock is suspended in "
               "listed cases, such as a timely collection due process hearing, a bankruptcy "
               "case or a pending notice of deficiency, so the real end date is often later.",
               X1 - X0, size=SMALL) + 8
    # axis
    g.line(sx(0), y, sx(YEARS), y, sw=1.0)
    for yr in range(0, YEARS + 1):
        g.line(sx(yr), y - 3, sx(yr), y + 3, sw=0.7)
    for yr, lab in ((0, "Filed"), (3, "3"), (6, "6"), (10, "10")):
        g.text(sx(yr), y + 13, lab, SMALL, bold=True, anchor="middle")
    g.text(sx(YEARS), y + 13, "years", SMALL, italic=True, anchor="end")
    y += 30
    footer(g, y, "Gray fill marks the IRS's assessment window, hatching the refund window and the "
           "heavy outline the collection window; each bar is also labeled. A late return starts "
           "the assessment and refund clocks on the day it is actually filed.")


# ----------------------------------------------------------------------------
# F4  Collection due process vs the Collection Appeals Program (Ch9)
# ----------------------------------------------------------------------------
def f04():
    g = Fig("f04-collection-appeals.svg", 400,
            "Figure F4: the two routes to Appeals in a collection case. Left, a collection due "
            "process hearing after a lien or levy notice, ending in a notice of determination "
            "that can go to the Tax Court; below it, the equivalent hearing for a missed window. "
            "Right, the Collection Appeals Program, faster and broader but with no court review.")
    g.note("Lien notice within 5 business days and the 30-day window after it: usc26_6320 (a)(2), "
           "(a)(3)(B). Levy notice at least 30 days before the levy and the 30-day request period: "
           "usc26_6330 (a)(2), (a)(3)(B); usc26_6331 (d)(2). Form 12153: p1660. Impartial officer, "
           "issues, liability challenge: usc26_6330 (b)(3), (c)(2). Suspension: usc26_6330 (e)(1). "
           "Tax Court within 30 days: usc26_6330 (d)(1). Equivalent hearing within one year, "
           "decision letter, no Tax Court review: cfr26_301_6330_1 (i). CAP actions, manager "
           "conference, Form 9423 timing, binding decision, no judicial review: f9423 "
           "(Instructions); p1660 (Collection Appeals Program). No dollar figures.")
    LX, LW, RX, RW = 14, 238, 264, 190
    y0 = 8
    g.box(LX, y0, LW, 22, head="Collection due process (CDP)", fill=PALE, sw=1.4)
    g.box(RX, y0, RW, 22, head="Collection Appeals Program (CAP)", fill=PALE, sw=1.4)
    yl = yr = y0 + 22
    yl = varrow(g, LX + LW / 2, yl)
    yl = vbox(g, LX, yl, LW, "1. A CDP notice arrives",
              "Lien: the IRS files the notice of federal tax lien and notifies the taxpayer within "
              "5 business days. Levy: the notice of intent to levy comes at least 30 days before "
              "the levy.")
    yl = varrow(g, LX + LW / 2, yl)
    yl = vbox(g, LX, yl, LW, "2. Request a hearing on Form 12153",
              "Lien: within the 30-day period that starts the day after the 5-day period. Levy: "
              "within the 30-day period stated in the notice.", sw=1.4)
    yl = varrow(g, LX + LW / 2, yl)
    yl = vbox(g, LX, yl, LW, "3. Hearing with Appeals",
              "An officer with no prior involvement. Levy action and the collection statute are "
              "suspended. The taxpayer may raise collection alternatives and spousal defenses, "
              "and may dispute the liability only if there was no earlier chance to.")
    yl = varrow(g, LX + LW / 2, yl)
    yl = vbox(g, LX, yl, LW, "4. Notice of determination", "Appeals keeps jurisdiction over it.")
    yl = varrow(g, LX + LW / 2, yl)
    yl = vbox(g, LX, yl, LW, "5. Tax Court", "Petition within 30 days of the determination.",
              sw=1.8, rx=7)
    yl += 12
    yl = vbox(g, LX, yl, LW, "Missed the window? Equivalent hearing",
              "A written request within one year (for a levy notice, starting the day after the "
              "notice date). Same issues, but a decision letter, no required pause in collection "
              "and no Tax Court review.", dash="4 2")

    yr = varrow(g, RX + RW / 2, yr)
    yr = vbox(g, RX, yr, RW, "1. A collection action",
              "A lien, levy or seizure, before or after it happens, or an installment agreement "
              "rejected, modified or terminated.")
    yr = varrow(g, RX + RW / 2, yr)
    yr = vbox(g, RX, yr, RW, "2. Conference with the manager",
              "Ask for it first for a lien, levy or seizure; recommended for an installment "
              "agreement.")
    yr = varrow(g, RX + RW / 2, yr)
    yr = vbox(g, RX, yr, RW, "3. Request on Form 9423",
              "Lien, levy or seizure: within a few business days of the conference. Installment "
              "agreement: within 30 calendar days.", sw=1.4)
    yr = varrow(g, RX + RW / 2, yr)
    yr = vbox(g, RX, yr, RW, "4. Appeals decision",
              "Usually quicker than CDP; collection on the disputed action normally waits.")
    yr = varrow(g, RX + RW / 2, yr)
    yr = vbox(g, RX, yr, RW, "5. Binding, no court",
              "The decision binds the taxpayer and the IRS; no court reviews it. The liability "
              "itself cannot be disputed in CAP.", sw=1.8, rx=7)
    y = max(yl, yr) + 16
    footer(g, y, "Heavy outlines mark each route's request form and its final stop. Only the "
           "CDP route leads to a court, and only a request made inside the CDP window keeps it.")


# ----------------------------------------------------------------------------
# F5  From examination to the Tax Court (Ch11)
# ----------------------------------------------------------------------------
def f05():
    g = Fig("f05-exam-to-tax-court.svg", 400,
            "Figure F5: the path of an income tax examination: agreement and assessment, the "
            "30-day letter and a request for Appeals, the notice of deficiency, and the choice "
            "between a Tax Court petition within 90 days and paying and suing for a refund.")
    g.note("Examination outcomes and the report: p3498 (Results of the Examination); irm_4_10_8 "
           "(4.10.8.2.2). 30-day letter and the right to appeal: p3498 (Unagreed); irm_4_10_8 "
           "(4.10.8.12.1). Small case request or formal written protest (the dollar line is "
           "not printed here): p3498 (How To Appeal a Decision); f12203. Appeals independence "
           "and settlement: usc26_7803 (e)(3); irm_8_6_1 (8.6.1.7.2). Notice of deficiency: "
           "usc26_6212 (a), (b)(1). 90 or 150 days, no assessment while a case is pending, "
           "assessment after the period: usc26_6213 (a), (c). Refund route: p5 (Court Actions). "
           "No dollar figures.")
    g.text(QX + QW / 2, 14, "START: the examiner proposes changes", BODY, bold=True, anchor="middle")
    g.arrow(QX + QW / 2, 17, QX + QW / 2, 30, sw=1.2, head=5)
    y = decision(g, 30, "1. Does the client agree with the report?",
                 "The examination report lists the adjustments, any penalties and the corrected "
                 "tax.",
                 "Agreed",
                 "The client signs the report or a waiver; the IRS assesses and bills")
    y = down(g, y, "No: unagreed")
    y = decision(g, y, "2. Answer the 30-day letter?",
                 "Within its 30 days: a small case request or a formal written protest, chosen by "
                 "the amount in dispute for each period.",
                 "Appeals",
                 "Independent of the examiner; settles by weighing the hazards of litigation")
    y = down(g, y, "No answer, or no settlement")
    y = decision(g, y, "3. Petition the Tax Court in time?",
                 "The notice of deficiency (90-day letter) comes before a disputed income tax "
                 "deficiency is assessed: 90 days to petition, 150 if addressed outside the "
                 "United States.",
                 "Tax Court",
                 "No assessment while the case is pending; no need to pay first")
    y = down(g, y)
    ph = box_height("Assessed and billed", "The client can still pay, file a refund claim and then "
                    "sue in a district court or the Court of Federal Claims", 240, body_size=SMALL)
    g.box(QX + QW / 2 - 120, y, 240, ph, head="Assessed and billed",
          body="The client can still pay, file a refund claim and then sue in a district court or "
               "the Court of Federal Claims", body_size=SMALL, sw=1.8, rx=7, fill=PALE)
    y += ph + 16
    footer(g, y, "Square boxes are the client's choices; rounded boxes are where each choice "
           "leads. An Appeals case that does not settle continues to the notice of deficiency.")


# ----------------------------------------------------------------------------
# F6  E-file signatures, acknowledgments and rejects (Ch13)
# ----------------------------------------------------------------------------
def f06():
    g = Fig("f06-efile-signature-flow.svg", 400,
            "Figure F6: an e-filed individual return from signature to acknowledgment: the "
            "taxpayer signs Form 8879, the ERO signs and transmits, an accepted return is filed, "
            "and a rejected return is corrected, the client is told, and the return is "
            "resubmitted in time; the IP PIN is a common reject cause.")
    g.note("Taxpayer PIN signature and Form 8879 before origination; retention 3 years from the "
           "later of the due date or the IRS received date: p1345 (IRS e-file Signature "
           "Authorization (Forms 8878 and 8879)); f8879 (Important Notes for EROs). ERO PIN: "
           "p1345 (Electronic Signatures for EROs). Acknowledgments, accepted return filed, "
           "rejected return not filed, correction without new signatures within the tolerances: "
           "p1345 (Acknowledgments of Transmitted Return Data). Form 8453 within 3 business days "
           "of acceptance: f8453 (When and Where To File). 24-hour client notice, 5 calendar days "
           "electronic, 10 calendar days paper: p1345 (Resubmission of Rejected Tax Returns). IP "
           "PIN six digits, one calendar year, missing or wrong rejects: irs_ip_pin. The signature "
           "tolerances are not printed in the figure (Chapter 13 gives them).")
    cx = QX + QW / 2
    y = vbox(g, QX, 8, QW, "1. The taxpayer reviews and signs",
             "Form 8879 is signed before the ERO originates the return whenever the ERO enters the "
             "taxpayer's PIN. The ERO keeps it 3 years from the later of the due date or the "
             "date the IRS received the return.")
    y = varrow(g, cx, y)
    y = vbox(g, QX, y, QW, "2. The ERO signs and transmits", "The ERO enters its own PIN and "
             "sends the return.")
    y = varrow(g, cx, y)
    y = decision(g, y, "3. Acknowledgment: accepted?",
                 "The IRS acknowledges every transmission; check acknowledgments promptly.",
                 "Filed",
                 "Treated as filed. Mail any Form 8453 within 3 business days of acceptance")
    y = down(g, y, "No: rejected and treated as not filed")
    y = vbox(g, QX, y, QW, "4. Correct the error",
             "Fix the business-rule error and resubmit. Small changes need no new signatures; "
             "larger ones need a new signed Form 8879.")
    y = varrow(g, cx, y)
    y = vbox(g, QX, y, QW, "5. Tell the client if you cannot fix it",
             "Take reasonable steps within 24 hours, giving the business rule and an explanation.")
    y = varrow(g, cx, y)
    top6 = y
    y = vbox(g, QX, y, QW, "6. Resubmit in time",
             "A return first sent by its due date stays timely if resent electronically within 5 "
             "calendar days after the due date, or on paper by the later of the due date or 10 "
             "calendar days after the reject notice, with an explanation.", sw=1.8)
    ih = box_height("IP PIN rejects", "Six digits, a new one each calendar year; a missing or wrong "
                    "IP PIN rejects an e-filed return", OW, body_size=SMALL)
    g.box(OX, top6, OW, ih, head="IP PIN rejects",
          body="Six digits, a new one each calendar year; a missing or wrong IP PIN rejects an "
               "e-filed return", body_size=SMALL, dash="4 2", align="start")
    y = max(y, top6 + ih) + 16
    footer(g, y, "Square boxes are steps; the rounded box is the accepted result. The dashed box is "
           "one frequent cause of a reject, not a step.")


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
