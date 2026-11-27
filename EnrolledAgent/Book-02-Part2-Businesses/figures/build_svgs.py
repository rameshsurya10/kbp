#!/usr/bin/env python3
"""Draw the EA2-2026 figures F1-F6 as original black-and-white SVG line art.

The Fig helper API (Fig, wrap, box_height, stack, ...) is ported unchanged from
EA1-2026 figures/build_svgs.py (itself from EPA608 Book 1). The six figures in
PLAN.md section 5 are drawn here (2026-11-24): F1 entity classification (Ch2),
F2 partner outside basis (Ch3), F3 S corporation stock and loan basis (Ch5),
F4 cost-recovery order (Ch8), F5 FAI, DNI and the distribution deduction (Ch12),
F6 the rental loss path (Ch13). Nothing is copied or traced from IRS forms, IRS
publication art, PSI material or any prep vendor's art, and no form facsimile is
drawn. Every SVG has a viewBox 468 units wide and is placed at 6.5 in (468 / 72),
so a font size of N in this file prints at N pt. The floor is 7 pt (MIN_PT); this
script refuses to write a label below it, a label that leaves the canvas, or two
labels whose boxes overlap. Meaning is never carried by tone alone.

Dollar figures are printed only where a FINAL or STATUTORY row of
tools/refcache/KEY-FACTS-2026-BUSINESS.md supports them (never a GAP row); the
facts printed in each figure are logged, with their sources, in figures/SOURCES.md
and as an XML comment at the top of each SVG. Worked-example amounts are scenario
data copied from the chapter's own worked example.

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
               f'<!-- {self.desc} Original illustration by the author (EA2-2026, figures/build_svgs.py). -->'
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



# ---- decision-path helper for F1 and F6 ----------------------------------------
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
# F1  Entity classification: per se corporations, defaults, elections (Ch2)
# ----------------------------------------------------------------------------
def f01():
    g = Fig("f01-entity-classification.svg", 400,
            "Figure F1: how a business entity is classified for federal tax purposes. A corporation "
            "under state law is a corporation; any other business entity is an eligible entity whose "
            "default depends on whether it is domestic or foreign and on its number of owners, and "
            "Form 8832 or Form 2553 can change the default.")
    g.note("Eligible entity and elections: cfr26_301_7701_3 (a). Domestic defaults: (b)(1). Foreign "
           "defaults: (b)(2)(i). Form 8832 filing and effective date (75 days back, 12 months ahead): "
           "(c)(1)(i), (c)(1)(iii). 60-month rule: (c)(1)(iv). S election treated as association "
           "election: (c)(1)(v)(C); S election timing: usc26_1362 (b)(1). Corporation rate 21 percent "
           "is not printed. No dollar figures.")
    g.text(QX + QW / 2, 14, "START: a business entity", BODY, bold=True, anchor="middle")
    g.arrow(QX + QW / 2, 17, QX + QW / 2, 30, sw=1.2, head=5)
    y = decision(g, 30, "1. Incorporated under a state or federal statute?",
                 "Such an entity is a corporation from the start and has nothing to elect "
                 "under the check-the-box rules.",
                 "Corporation",
                 "Taxed as a C corporation; may elect S status on Form 2553 if it qualifies")
    y = down(g, y, "No: an eligible entity")
    y = decision(g, y, "2. Is the eligible entity foreign?",
                 "A foreign entity's default turns on whether its members have limited liability.",
                 "Foreign defaults",
                 "Two or more members, one or more without limited liability: partnership. Every "
                 "member with limited liability: association. One owner without limited "
                 "liability: disregarded")
    y = down(g, y, "No: domestic")
    y = decision(g, y, "3. Does it have two or more members?",
                 "A domestic default follows the head count, not the owners' liability.",
                 "Partnership",
                 "Default. Form 8832 may elect association (corporation) status")
    y = down(g, y, "No: one owner")
    dh = box_height("Disregarded entity", "Default. Reported on the owner's return; Form 8832 "
                    "may elect association status", 180, body_size=SMALL)
    g.box(QX + QW / 2 - 90, y, 180, dh, head="Disregarded entity",
          body="Default. Reported on the owner's return; Form 8832 may elect association status",
          body_size=SMALL, sw=1.8, rx=7, fill=PALE)
    y += dh + 14
    y = example(g, y, "Elections that change the default",
                "Form 8832: effective on the date named, which may be no more than 75 days before "
                "or 12 months after filing; after a change, generally no new elective change for "
                "60 months. Form 2553: a timely S election by an eligible entity is treated as also "
                "electing association status, so no separate Form 8832 is needed.")
    y += 16
    footer(g, y, "Square boxes are questions; rounded boxes are classifications. The dashed box "
           "summarizes the election rules taught in Chapter 2.")


# ----------------------------------------------------------------------------
# F2  Partner's outside basis (Ch3)
# ----------------------------------------------------------------------------
def f02():
    g = Fig("f02-partner-outside-basis.svg", 400,
            "Figure F2: a partner's outside basis for the year, from the starting basis through "
            "increases, liability changes and decreases to the basis that limits the partner's share "
            "of loss, with a worked example.")
    g.note("Starting basis: usc26_722; usc26_705 (a). Increases and decreases: usc26_705 (a). "
           "Liabilities as money: usc26_752 (a)-(b). Loss limit and carryforward: usc26_704 (d)(1)-(2). "
           "Order of a distribution and a loss in the same year is left to the K-1 basis worksheet: "
           "p541 (Adjusted Basis), as Chapter 3 says. No dollar figures from tax law; the example is "
           "scenario data.")
    rows = [
        ("", "Starting basis",
         "Money plus the adjusted basis of property contributed, or the basis of an interest that "
         "was bought or inherited", False),
        ("+", "Increases",
         "Distributive share of taxable income and of tax-exempt income; depletion deductions "
         "beyond the property's basis", False),
        ("+", "More partnership debt",
         "An increase in the partner's share of partnership liabilities is treated as a "
         "contribution of money", False),
        ("−", "Decreases",
         "Distributions; a drop in the partner's share of liabilities (treated as a distribution "
         "of money); expenses that are neither deductible nor capital. Basis never goes below zero",
         False),
        ("=", "Basis available for losses", "", True),
        ("−", "Share of partnership loss",
         "Deductible only up to the basis left at the end of the partnership year; the excess "
         "carries forward until basis is restored", False),
        ("=", "Ending outside basis",
         "Used to test next year's distributions and losses and to figure gain or loss on a sale",
         True),
    ]
    y = stack(g, rows, 8)
    y += 14
    y = example(g, y, "Worked example (scenario figures)",
                "Starting basis 10,000 + share of tax-exempt interest 1,000 = 11,000; + increase in "
                "share of partnership debt 6,000 = 17,000. Share of ordinary loss 20,000: 17,000 is "
                "deductible, 20,000 - 17,000 = 3,000 carries forward, and ending basis is 0.")
    y += 16
    footer(g, y, "A heavy box with = is a running result. When one year has both a distribution "
           "and a loss, follow the basis worksheet in the partner's Schedule K-1 instructions for "
           "the exact order. Basis is the first limit; the at-risk and passive activity rules apply "
           "after it.")


# ----------------------------------------------------------------------------
# F3  S corporation stock basis and loan basis (Ch5)
# ----------------------------------------------------------------------------
def f03():
    g = Fig("f03-s-corp-shareholder-basis.svg", 400,
            "Figure F3: the yearly order for an S corporation shareholder's stock basis and loan "
            "basis: income increases, then nontaxable distributions, then losses against stock basis "
            "and then loan basis, with any excess carried forward, and a worked example.")
    g.note("Increases: usc26_1367 (a)(1). Decreases: usc26_1367 (a)(2). Distributions before losses: "
           "usc26_1366 (d)(1)(A); usc26_1368 (d). Loss limit = stock basis + debt owed to the "
           "shareholder: usc26_1366 (d)(1). Carryforward: usc26_1366 (d)(2)(A). Loan basis reduced "
           "and restored by net increase: usc26_1367 (b)(2)(A)-(B). No dollar figures from tax law; "
           "the example is Chapter 5's worked loss year.")
    rows = [
        ("", "Stock basis at the start of the year",
         "Cost of stock bought; for stock received for services, the amount included in income", False),
        ("+", "Income items",
         "Separately stated income (including tax-exempt income), nonseparately computed income, "
         "excess depletion. If loan basis was reduced earlier, a net increase restores loan basis "
         "first", False),
        ("−", "Nontaxable distributions",
         "Tested after the year's income and before the year's losses", False),
        ("=", "Stock basis available for losses", "", True),
        ("−", "Losses and deductions",
         "Absorbed by stock basis first, then by the basis of loans the shareholder made to the "
         "corporation, never below zero. A co-signed bank loan adds no loan basis", False),
        ("=", "Loss carried forward",
         "Any loss neither basis absorbs stays with the same shareholder, with no time limit, and "
         "is treated as incurred again the next year", True),
    ]
    y = stack(g, rows, 8)
    y += 14
    y = example(g, y, "Worked example (Chapter 5, no shareholder loans)",
                "Start 18,000 + long-term capital gain 3,000 = 21,000; + tax-exempt interest 2,000 = "
                "23,000. Cash distribution 15,000 is tax-free: 23,000 - 15,000 = 8,000. Ordinary loss "
                "12,000: 8,000 is deductible, stock basis falls to 0, and 12,000 - 8,000 = 4,000 "
                "carries forward.")
    y += 16
    footer(g, y, "A heavy box with = is a running result. Not shown: nondeductible expenses that "
           "are not capital expenditures, and certain oil and gas depletion, also reduce stock "
           "basis (Chapter 5).")


# ----------------------------------------------------------------------------
# F4  Cost-recovery order: section 179, bonus, MACRS (Ch8)
# ----------------------------------------------------------------------------
def f04():
    g = Fig("f04-cost-recovery-order.svg", 400,
            "Figure F4: the order of cost recovery for an asset placed in service in 2026: section "
            "179 first, then bonus depreciation on what is left, then regular MACRS on the remaining "
            "basis, with the 2026 section 179 limits and a worked example.")
    g.note("Section 179 2026: $2,560,000 limit, $4,090,000 phase-out threshold, $32,000 SUV cap: "
           "rp_2025_32 section 4.24 (KEY-FACTS-2026-BUSINESS section 2, FINAL). Business income limit "
           "and carryforward: usc26_179 (b)(3). Bonus 100 percent for property acquired after "
           "January 19, 2025: usc26_168 (k)(1); pl119_21 section 70301 (FINAL). Election out by "
           "class: usc26_168 (k)(7). Order 179, bonus, MACRS: p946 (Chapter 3, Introduction; rule "
           "only). Section 280F 2026 caps are a GAP and are not printed. Example from Chapter 8.")
    rows = [
        ("", "Cost of the property", "Qualifying property placed in service in 2026", False),
        ("−", "Step 1: Section 179",
         "Elective. 2026 limit $2,560,000, reduced dollar for dollar once section 179 property "
         "placed in service exceeds $4,090,000; SUV cap $32,000. Capped at business taxable "
         "income; the excess carries forward. Cannot create a loss", False),
        ("=", "Basis after section 179", "", True),
        ("−", "Step 2: Bonus depreciation",
         "Section 168(k): 100% of the remaining basis of qualified property acquired after "
         "January 19, 2025. Automatic unless the taxpayer elects out, class by class. No dollar "
         "or income limit; can create a loss", False),
        ("=", "Basis after bonus", "", True),
        ("−", "Step 3: Regular MACRS",
         "The class's recovery period, method and convention applied to the basis still left", False),
        ("=", "Basis left for later years", "", True),
    ]
    y = stack(g, rows, 8)
    y += 14
    y = example(g, y, "Worked example (Chapter 8): a 7-year press acquired in 2026",
                "Cost 300,000; section 179 elected for 100,000; bonus elected out for 7-year "
                "property. MACRS basis 300,000 - 100,000 = 200,000; first-year MACRS 0.1429 x "
                "200,000 = 28,580; 2026 deduction 100,000 + 28,580 = 128,580. Had the business kept "
                "bonus, the remaining 200,000 would also be deducted in 2026.")
    y += 16
    footer(g, y, "A heavy box with = is the basis carried to the next step. Passenger automobiles "
           "are also subject to the section 280F yearly caps; use the current IRS amounts for 2026.")


# ----------------------------------------------------------------------------
# F5  Fiduciary accounting income, DNI, the distribution deduction and K-1 (Ch12)
# ----------------------------------------------------------------------------
def f05():
    g = Fig("f05-dni-flow.svg", 400,
            "Figure F5: fiduciary accounting income beside distributable net income (DNI), the three "
            "jobs DNI does, and how it sets the trust's distribution deduction and what each "
            "beneficiary reports on Schedule K-1 (Form 1041), with a worked example.")
    g.note("FAI: usc26_643 (b). DNI adjustments: usc26_643 (a)(1)-(5). Simple-trust deduction: "
           "usc26_651 (b). Complex trust or estate: usc26_661 (a), (c). Beneficiary inclusion and "
           "character: usc26_652 (b); usc26_662 (a)-(c). No dollar figures from tax law (the "
           "exemption deduction amount is not printed); the example is Chapter 12's simple trust.")
    cw, gap_x = 212, 16
    lx, rx = 14, 14 + cw + gap_x
    left = ("Fiduciary accounting income",
            "Income as the trust instrument and state law define it. It decides what the income "
            "beneficiary is entitled to. Interest, dividends and net rents usually belong to income; "
            "gains on selling trust assets usually go to principal.")
    right = ("Distributable net income (DNI)",
             "A tax measure. Start with the trust's taxable income; add back the distribution "
             "deduction and the exemption deduction; leave out capital gains kept in principal; add "
             "tax-exempt interest net of the expenses allocable to it.")
    h = max(box_height(*left, cw, body_size=SMALL), box_height(*right, cw, body_size=SMALL))
    g.box(lx, 8, cw, h, head=left[0], body=left[1], body_size=SMALL, align="start")
    g.box(rx, 8, cw, h, head=right[0], body=right[1], body_size=SMALL, sw=1.6, align="start")
    y = 8 + h
    g.arrow(rx + cw / 2, y, rx + cw / 2, y + 18, sw=1.2, head=5)
    y += 18
    jobs = ("DNI does three jobs",
            "1. Caps the trust's distribution deduction. 2. Caps what beneficiaries must include. "
            "3. Sets the character of what they receive: each distribution carries a proportionate "
            "slice of each kind of income in DNI.")
    jh = box_height(*jobs, W - 28, body_size=SMALL)
    g.box(14, y, W - 28, jh, head=jobs[0], body=jobs[1], body_size=SMALL, fill=PALE, sw=1.6,
          align="start")
    y += jh
    g.arrow(lx + cw / 2, y, lx + cw / 2, y + 18, sw=1.2, head=5)
    g.arrow(rx + cw / 2, y, rx + cw / 2, y + 18, sw=1.2, head=5)
    y += 18
    trust = ("The trust or estate deducts",
             "Simple trust: the income it must distribute, up to DNI without tax-exempt income. "
             "Complex trust or estate: amounts required plus other amounts paid, credited or "
             "required, up to DNI; the tax-exempt share is not deductible.")
    ben = ("Each beneficiary reports",
           "Its share of DNI from Schedule K-1 (Form 1041), with the same mix of income types, in "
           "the beneficiary's tax year in which the trust's year ends. Tax-exempt interest stays "
           "tax-exempt.")
    h2 = max(box_height(*trust, cw, body_size=SMALL), box_height(*ben, cw, body_size=SMALL))
    g.box(lx, y, cw, h2, head=trust[0], body=trust[1], body_size=SMALL, rx=7, align="start")
    g.box(rx, y, cw, h2, head=ben[0], body=ben[1], body_size=SMALL, rx=7, align="start")
    y += h2 + 14
    y = example(g, y, "Worked example (Chapter 12): a simple trust",
                "Taxable interest 20,000; tax-exempt interest 10,000; a 6,000 gain allocated to "
                "principal; a 3,000 fee charged to income, of which 1,000 relates to the tax-exempt "
                "interest. DNI = 18,000 + 9,000 = 27,000, and fiduciary accounting income is also "
                "27,000. Distribution deduction 27,000 - 9,000 = 18,000. The gain is not in DNI, so "
                "it is taxed to the trust.")
    y += 16
    footer(g, y, "The heavy boxes are the tax measures; DNI never changes what the instrument "
           "entitles a beneficiary to receive.")


# ----------------------------------------------------------------------------
# F6  The rental loss path (Ch13)
# ----------------------------------------------------------------------------
def f06():
    g = Fig("f06-rental-passive-loss.svg", 400,
            "Figure F6: the path of a loss from rental real estate: the personal-use test, the real "
            "estate professional test, active participation and the $25,000 allowance with its "
            "phase-out, and the passive loss result, with a worked example.")
    g.note("Residence test (greater of 14 days or 10 percent of fair-rental days): usc26_280a (d)(1). "
           "Fewer than 15 rental days: usc26_280a (g). Allocation and deduction cap: usc26_280a (e)(1), "
           "(c)(5). Rental passive: usc26_469 (c)(2). Real estate professional: usc26_469 (c)(7)(A)-(B). "
           "Active participation, 10 percent: usc26_469 (i)(6). $25,000 allowance, 50 percent of "
           "modified AGI over $100,000: usc26_469 (i)(1)-(3) (KEY-FACTS-2026-BUSINESS section 3, "
           "STATUTORY, not indexed). Suspended losses released on full disposition: usc26_469 (g)(1). "
           "Example from Chapter 13.")
    g.text(QX + QW / 2, 14, "START: a rental property shows a loss", BODY, bold=True, anchor="middle")
    g.arrow(QX + QW / 2, 17, QX + QW / 2, 30, sw=1.2, head=5)
    y = decision(g, 30, "1. Personal use above the greater of 14 days or 10% of fair-rental days?",
                 "Days used by the owner, family, a co-owner or anyone paying less than a fair "
                 "rental count as personal days.",
                 "Residence rules",
                 "Rented under 15 days: rent left out, no rental expenses. Otherwise expenses are "
                 "split by days and cannot exceed rental income; the excess carries forward")
    y = down(g, y, "No: a rental, generally passive")
    y = decision(g, y, "2. A real estate professional who materially participates?",
                 "More than half of all personal services and more than 750 hours in real property "
                 "businesses, then material participation in the rental itself.",
                 "Not passive",
                 "The loss can offset wages and other nonpassive income")
    y = down(g, y)
    y = decision(g, y, "3. Actively participates?",
                 "Owns at least 10% with the spouse, not as a limited partner, and takes part in "
                 "decisions such as approving tenants, rents and repairs.",
                 "$25,000 allowance",
                 "Up to $25,000 against other income, less 50% of modified AGI over $100,000 "
                 "(none at $150,000); any excess stays passive")
    y = down(g, y)
    ph = box_height("Passive loss", "Offsets only passive income; the rest is suspended and "
                    "carried forward until a fully taxable sale of the entire interest to an "
                    "unrelated party", 220, body_size=SMALL)
    g.box(QX + QW / 2 - 110, y, 220, ph, head="Passive loss",
          body="Offsets only passive income; the rest is suspended and carried forward until a "
               "fully taxable sale of the entire interest to an unrelated party",
          body_size=SMALL, sw=1.8, rx=7, fill=PALE)
    y += ph + 14
    y = example(g, y, "Worked example (Chapter 13): single landlord, active participant",
                "Modified AGI 130,000 and a rental loss of 14,000. 130,000 - 100,000 = 30,000; "
                "0.5 x 30,000 = 15,000; allowance 25,000 - 15,000 = 10,000 deducted; "
                "14,000 - 10,000 = 4,000 suspended and carried forward.")
    y += 16
    footer(g, y, "Square boxes are questions; rounded boxes are results. The $25,000, $100,000 and "
           "$150,000 amounts are written in the Code and are not indexed for inflation.")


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
