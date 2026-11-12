#!/usr/bin/env python3
"""Draw the EPA608 Book 1 figures F1-F8 as original black-and-white SVG line art.

The Fig helper API is ported unchanged from CRCST Book 1 (itself from CCMA and
SIE Book 1). All eight figures are drawn (2026-11-12), numbered by first reference
(PLAN.md section 5). Nothing is copied or traced from EPA, ASHRAE, AHRI, UL,
manufacturer or trade-school art; F2 (ASHRAE 34 safety-class grid) prints class
NAMES only, never a copied table. Every SVG has a viewBox 468 units wide and is placed at 6.5 in (468 / 72),
so a font size of N in this file prints at N pt. The floor is 7 pt (MIN_PT);
this script refuses to write a label below it, a label that leaves the canvas,
or two labels whose boxes overlap. Meaning is never carried by tone alone:
every fill or hatch is also named in text (the recovery-cylinder gray/yellow
colors in F6 are LABELED, since the book is B&W). F6 prints no fill percentage
(its fill line reads only "do not overfill — follow the cylinder's rated
capacity") and F8 prints no pressure value.

The facts printed in the figures are logged, with their primary sources
(tools/refcache/, file and line), in figures/SOURCES.md and as an XML comment
at the top of each SVG. A value no cached primary source supports is left off
the figure.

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
               f'<!-- {self.desc} Original illustration by the author (EPA 608 Book 1, figures/build_svgs.py). -->'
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
# F1-F8. Keys and file numbers follow ORDER OF FIRST REFERENCE in the book
# (qa/fig_order_check.py; PLAN.md section 5 maps print numbers to brief IDs).
# ============================================================================
def mid_arrow(g, x1, y1, x2, y2, head=6.0):
    """A filled arrowhead at the midpoint of the segment, pointing from 1 to 2."""
    a = math.atan2(y2 - y1, x2 - x1)
    mx, my = (x1 + x2) / 2 + head / 2 * math.cos(a), (y1 + y2) / 2 + head / 2 * math.sin(a)
    bx, by = mx - head * math.cos(a), my - head * math.sin(a)
    px, py = -math.sin(a) * head * 0.45, math.cos(a) * head * 0.45
    g.poly([(mx, my), (bx + px, by + py), (bx - px, by - py)], fill=INK)


def flow(g, points, sw=1.6, dash=None, arrows=True):
    """A pipe or hose run with a direction arrowhead on each segment long enough to take one."""
    g.polyline(points, sw=sw, dash=dash)
    if arrows:
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if math.hypot(x2 - x1, y2 - y1) >= 30:
                mid_arrow(g, x1, y1, x2, y2)


def valve(g, x, y, vertical=True, s=5):
    """Bow-tie valve symbol centered on (x, y)."""
    if vertical:
        g.poly([(x - s, y - s), (x + s, y - s), (x - s, y + s), (x + s, y + s)], fill=WHITE, stroke=INK, sw=0.8)
        g.poly([(x - s, y - s), (x + s, y - s), (x, y)], fill=WHITE, stroke=INK, sw=0.8)
        g.poly([(x - s, y + s), (x + s, y + s), (x, y)], fill=WHITE, stroke=INK, sw=0.8)
    else:
        g.poly([(x - s, y - s), (x, y), (x - s, y + s)], fill=WHITE, stroke=INK, sw=0.8)
        g.poly([(x + s, y - s), (x, y), (x + s, y + s)], fill=WHITE, stroke=INK, sw=0.8)


def heat_arrows(g, xs, y1, y2):
    for x in xs:
        g.arrow(x, y1, x, y2, sw=1.0, head=5)


# ----------------------------------------------------------------------------
# F1  Ozone-depletion chain (Ch2; brief F5)
# ----------------------------------------------------------------------------
def f01():
    g = Fig("f01-ozone-depletion-chain.svg", 300,
            "Figure F1: how a CFC released at ground level reaches the stratosphere and destroys ozone, "
            "in five steps.")
    g.note("Ozone layer about 9 to 18 miles (15 to 30 km) up; troposphere to about 6 miles (10 km): "
           "oz_basic_science.txt l.26, l.38. ODS stable, do not dissolve in rain; carried up in two to five "
           "years: oz_basic_science.txt l.83 and section II. UV frees chlorine: oz_basic_science.txt ODS "
           "glossary. One chlorine atom can destroy over 100,000 ozone molecules: oz_basic_science.txt l.58.")
    # ---- left panel: the atmosphere ------------------------------------------
    x0, x1 = 14, 200
    strat_top, tropo_top, ground = 26, 140, 252
    g.rect(x0, strat_top, x1 - x0, ground - strat_top, fill=WHITE, sw=0.8)
    g.hatch_rect(x0, 66, x1 - x0, 42, pattern="hatchlight", sw=0)
    g.line(x0, 66, x1, 66, sw=0.6, dash="3 2")
    g.line(x0, 108, x1, 108, sw=0.6, dash="3 2")
    g.line(x0, tropo_top, x1, tropo_top, sw=0.8, dash="5 3")
    g.hatch_rect(x0, ground, x1 - x0, 9, pattern="hatch", sw=0.8)
    g.text(20, 38, "Stratosphere", HEAD, bold=True)
    g.text(20, 84, "Ozone layer", BODY, bold=True, halo=True)
    g.text(20, 95, "about 9 to 18 miles up", SMALL, halo=True)
    g.text(20, 152, "Troposphere", HEAD, bold=True)
    g.text(20, 136, "about 6 miles (10 km) up", SMALL)
    g.text(20, 274, "Ground level", SMALL, italic=True)
    # the leaking unit and the molecule's path
    g.box(24, 226, 64, 26, body="Leaking unit", body_size=SMALL)
    g.polyline([(70, 224), (90, 190), (110, 160), (128, 132), (146, 106)], sw=1.2, dash="4 3")
    g.arrow(128, 132, 148, 103, sw=1.2, head=6)
    # sun and UV
    sx, sy = 182, 40
    g.circle(sx, sy, 7, fill=WHITE, sw=1.0)
    for k in range(8):
        a = math.radians(k * 45)
        g.line(sx + 9 * math.cos(a), sy + 9 * math.sin(a), sx + 13 * math.cos(a), sy + 13 * math.sin(a), sw=0.9)
    g.text(166, 44, "Strong UV", SMALL, anchor="end")
    g.arrow(176, 52, 142, 112, sw=0.9, head=5, dash="2 2")
    # the repeating chlorine loop inside the ozone layer
    cx, cy = 162, 86
    g.circle(cx, cy, 8, fill=WHITE, sw=1.0)
    g.text(cx, cy + 2.8, "Cl", BODY, bold=True, anchor="middle")
    g.arc(cx, cy, 15, -200, 120, sw=1.0)
    ang = math.radians(120)
    ex, ey = cx + 15 * math.cos(ang), cy + 15 * math.sin(ang)
    g.poly([(ex - 4.5, ey + 1.5), (ex + 2.5, ey - 3.5), (ex + 2.5, ey + 4.5)], fill=INK)
    # step badges on the path
    for n, (bx, by) in enumerate([(100, 238), (104, 200), (138, 156), (120, 120), (188, 98)], 1):
        g.badge(bx, by, n, r=6.5, size=7.5)
    # ---- right panel: the five steps -------------------------------------------
    steps = [
        ("Release at ground level", "A system leaks, or someone vents a hose or a cylinder."),
        ("No cleanup down low", "CFCs are very stable: they do not break apart in the lower atmosphere "
                                "or dissolve in rain."),
        ("The slow climb", "Air currents carry the molecule up to the stratosphere, which can take "
                           "two to five years."),
        ("UV breaks it apart", "Strong ultraviolet light splits the molecule and frees a chlorine atom."),
        ("Ozone destroyed, again and again", "The chlorine atom destroys an ozone molecule, is freed, "
                                             "and attacks the next: one atom can destroy more than "
                                             "100,000 ozone molecules."),
    ]
    rx, rw, y = 212, 244, 26
    for n, (head, body) in enumerate(steps, 1):
        lines = wrap(body, SMALL, rw - 36)
        h = 22 + len(lines) * SMALL * LH
        g.rect(rx, y, rw, h, fill=WHITE, sw=0.8, rx=3)
        g.badge(rx + 13, y + 12, n, r=7, size=8)
        g.text(rx + 26, y + 14, head, BODY, bold=True)
        g.para(rx + 26, y + 25, body, rw - 36, size=SMALL)
        y += h + 6
    g.text(234, 292, "Schematic, not to scale. Badge numbers on the left match the steps on the right.",
           SMALL, italic=True, anchor="middle")
    g.save()


# ----------------------------------------------------------------------------
# F2  Safety-class grid, class names only (Ch4; brief F8)
# ----------------------------------------------------------------------------
def f02():
    g = Fig("f02-safety-class-grid.svg", 214,
            "Figure F2: refrigerant safety-class names as a grid of toxicity group (A, B) by "
            "flammability group (1, 2L, 2, 3).")
    g.note("Classification by ASHRAE Standard 34, printed in EPA's SNAP tables: snap_refrigerant_safety.txt "
           "(Toxicity and Flammability of Refrigerants). Class NAMES only; the letter and number meanings follow "
           "the Ch4 teaching (FACT-CHECK, hedged, never keyed). No copied table, no limits or LFL values, no "
           "example refrigerants.")
    gx, gy, cw, chh, rh = 128, 64, 82, 40, 44
    cols = [("1", "No flame propagation"), ("2L", "Lower flammability"), ("2", "Flammable"),
            ("3", "Higher flammability")]
    rows = [("A", "Lower toxicity"), ("B", "Higher toxicity")]
    g.text(gx + 2 * cw, 13, "Flammability group (the number)", HEAD, bold=True, anchor="middle")
    g.arrow(gx + 40, 21, gx + 4 * cw - 40, 21, sw=1.0, head=5)
    g.text(gx + 2 * cw, 33, "flammability increases", SMALL, italic=True, anchor="middle")
    for i, (num, desc) in enumerate(cols):
        x = gx + i * cw
        g.rect(x, gy - chh + 16, cw, chh - 16 + 0.01, fill=FAINT, sw=0.8)
        g.text(x + cw / 2, gy - 12, num, HEAD, bold=True, anchor="middle")
        g.text(x + cw / 2, gy - 3, desc, 7.0, anchor="middle")
    g.text(14, 50, "Toxicity group", HEAD, bold=True)
    g.text(14, 60, "(the letter)", SMALL)
    for j, (let, desc) in enumerate(rows):
        y = gy + j * rh
        g.rect(14, y, gx - 14, rh, fill=FAINT, sw=0.8)
        g.text(24, y + rh / 2 - 1, let, 12, bold=True)
        g.text(40, y + rh / 2 - 1, desc, BODY)
        for i, (num, _) in enumerate(cols):
            x = gx + i * cw
            g.rect(x, y, cw, rh, fill=WHITE, sw=1.0)
            g.text(x + cw / 2, y + rh / 2 + 5, let + num, 15, bold=True, anchor="middle")
    g.arrow(22, gy + 2 * rh + 6, 22, gy + 2 * rh + 30, sw=1.0, head=5)
    g.text(30, gy + 2 * rh + 22, "toxicity increases", SMALL, italic=True)
    g.para(gx, gy + 2 * rh + 16,
           "Each class name is the toxicity letter followed by the flammability number, so A2L means lower "
           "toxicity and lower flammability. Class names only: check the current edition of ASHRAE Standard 34 "
           "and the safety data sheet for any specific refrigerant.", 4 * cw, size=SMALL)
    g.save()


# ----------------------------------------------------------------------------
# F3  Refrigeration cycle with high and low sides (Ch5; brief F1)
# ----------------------------------------------------------------------------
def f03():
    g = Fig("f03-refrigeration-cycle.svg", 318,
            "Figure F3: the vapor-compression refrigeration cycle, with the high side and low side and the "
            "refrigerant's state in each line.")
    g.note("Component list: cfr40_82_152.txt (\"Component\"); closed loop moving heat: hfc_frequent_questions.txt "
           "(main parts of a system); high/low side and states as an exam topic: epa608_test_topics.txt (Core and "
           "Type 2, Refrigeration). Component functions and states are general refrigeration physics (Ch5 "
           "FACT-CHECK, SME pass). No pressures or temperatures printed.")
    left, right, top, bot, midy = 78, 390, 74, 244, 159
    # condenser and evaporator
    g.rect(150, top - 15, 168, 30, fill=WHITE, sw=1.2, rx=3)
    g.text(234, top - 2, "Condenser", HEAD, bold=True, anchor="middle")
    g.text(234, top + 9, "vapor gives up heat, condenses", SMALL, anchor="middle")
    g.rect(150, bot - 15, 168, 30, fill=WHITE, sw=1.2, rx=3)
    g.text(234, bot - 2, "Evaporator", HEAD, bold=True, anchor="middle")
    g.text(234, bot + 9, "liquid boils into vapor", SMALL, anchor="middle")
    heat_arrows(g, (190, 234, 278), top - 17, top - 37)
    g.text(234, 20, "Heat out (to outdoor air or cooling water)", BODY, bold=True, anchor="middle")
    heat_arrows(g, (190, 234, 278), bot + 38, bot + 17)
    g.text(234, bot + 52, "Heat in (from indoor air or water): the cooling happens here", BODY, bold=True,
           anchor="middle")
    # piping: compressor -> condenser -> metering -> evaporator -> compressor
    flow(g, [(right, midy - 22), (right, top), (318, top)])
    flow(g, [(150, top), (left, top), (left, midy - 15)])
    flow(g, [(left, midy + 15), (left, bot), (150, bot)])
    flow(g, [(318, bot), (right, bot), (right, midy + 22)])
    # compressor and metering device
    g.circle(right, midy, 22, fill=WHITE, sw=1.4)
    g.poly([(right - 9, midy + 10), (right + 9, midy + 5), (right + 9, midy - 5), (right - 9, midy - 10)],
           fill=WHITE, stroke=INK, sw=1.0)
    g.text(right + 27, midy - 2, "Compressor", BODY, bold=True)
    g.text(right + 27, midy + 8, "raises pressure", SMALL)
    g.rect(left - 7, midy - 15, 14, 30, fill=WHITE, sw=1.2)
    g.poly([(left - 7, midy - 15), (left + 7, midy - 15), (left, midy)], fill=MID, stroke=INK, sw=0.6)
    g.poly([(left - 7, midy + 15), (left + 7, midy + 15), (left, midy)], fill=MID, stroke=INK, sw=0.6)
    g.text(left + 12, midy + 13, "Metering device", BODY, bold=True)
    g.text(left + 12, midy + 23, "drops the pressure", SMALL)
    # the high side / low side divider
    g.line(14, midy, left - 10, midy, sw=0.9, dash="6 3")
    g.line(left + 10, midy, 174, midy, sw=0.9, dash="6 3")
    g.line(296, midy, right - 25, midy, sw=0.9, dash="6 3")
    g.text(234, midy - 22, "HIGH SIDE", 10, bold=True, anchor="middle")
    g.text(234, midy - 11, "compressor outlet to metering device inlet", SMALL, anchor="middle")
    g.text(234, midy + 15, "LOW SIDE", 10, bold=True, anchor="middle")
    g.text(234, midy + 26, "metering device outlet to compressor inlet", SMALL, anchor="middle")
    # refrigerant state on each line
    g.text(left - 6, 100, "High-pressure", SMALL, anchor="end")
    g.text(left - 6, 109.4, "liquid", SMALL, anchor="end")
    g.text(left - 6, 206, "Cold liquid with", SMALL, anchor="end")
    g.text(left - 6, 215.4, "some flash vapor", SMALL, anchor="end")
    g.text(right + 6, 100, "Hot, high-", SMALL)
    g.text(right + 6, 109.4, "pressure vapor", SMALL)
    g.text(right + 6, 206, "Low-pressure", SMALL)
    g.text(right + 6, 215.4, "vapor", SMALL)
    g.text(234, 312, "Arrows show the direction of refrigerant flow. Schematic, not to scale.", SMALL,
           italic=True, anchor="middle")
    g.save()


# ----------------------------------------------------------------------------
# F4  Manifold gauge set (Ch5; brief F2)
# ----------------------------------------------------------------------------
def _gauge(g, cx, cy, r, compound):
    g.circle(cx, cy, r, fill=WHITE, sw=1.4)
    g.circle(cx, cy, r - 4, fill=WHITE, sw=0.5)
    for k in range(13):
        a = math.radians(135 + k * 22.5)
        g.line(cx + (r - 5) * math.cos(a), cy + (r - 5) * math.sin(a),
               cx + (r - 10) * math.cos(a), cy + (r - 10) * math.sin(a), sw=0.8)
    if compound:   # vacuum range marked by a heavy arc at the low end of the dial
        g.arc(cx, cy, r - 7, 135, 180, sw=2.6)
    a = math.radians(250)
    g.line(cx, cy, cx + (r - 12) * math.cos(a), cy + (r - 12) * math.sin(a), sw=1.4)
    g.circle(cx, cy, 2.2, fill=INK, stroke=INK)
    g.text(cx, cy + 14, "psig", 7.0, anchor="middle")


def f04():
    g = Fig("f04-manifold-gauges.svg", 296,
            "Figure F4: a manifold gauge set with the compound low-side gauge, the high-side gauge, two hand "
            "valves and three hoses.")
    g.note("Gauge construction, ranges and the blue/red/yellow color convention have no tier-1 cache text "
           "(Ch5 FACT-CHECK; printed as a common manufacturing convention, SME pass). Attaching and detaching "
           "hoses and gauges is technician work: cfr40_82_152.txt (\"Technician\"). No pressure scale numbers "
           "are printed.")
    lgx, hgx, gy, r = 184, 284, 66, 32
    # manifold body, hand valves, gauges
    g.rect(134, 116, 200, 30, fill=PALE, sw=1.2, rx=3)
    g.text(234, 135, "Manifold body", BODY, bold=True, anchor="middle")
    for x in (112, 334):
        g.rect(x, 122, 22, 18, fill=WHITE, sw=1.0, rx=2)
        for k in range(1, 4):
            g.line(x + k * 5.5, 123, x + k * 5.5, 139, sw=0.6)
    for x in (lgx, hgx):
        g.rect(x - 4, gy + r, 8, 116 - gy - r, fill=WHITE, sw=1.0)
    _gauge(g, lgx, gy, r, True)
    _gauge(g, hgx, gy, r, False)
    # callouts for the gauges
    g.text(14, 34, "Low-side gauge", HEAD, bold=True)
    g.para(14, 45, "Compound gauge: reads pressure (psig) and, below zero, vacuum (in Hg). Heavy arc = "
                   "vacuum range.", 128, size=SMALL)
    g.text(14, 89, "Commonly blue", SMALL, italic=True)
    g.text(454, 34, "High-side gauge", HEAD, bold=True, anchor="end")
    g.para(326, 45, "Pressure only, over a much higher range; no vacuum scale.", 128, size=SMALL)
    g.text(454, 70, "Commonly red", SMALL, italic=True, anchor="end")
    g.line(80, 92, lgx - r - 1, gy + 12, sw=0.5, stroke=DARK)
    g.line(400, 74, hgx + r + 1, gy + 4, sw=0.5, stroke=DARK)
    # hand valve labels
    g.text(14, 135, "Hand valve (low side)", SMALL)
    g.line(96, 132, 111, 131, sw=0.5, stroke=DARK)
    g.text(454, 135, "Hand valve (high side)", SMALL, anchor="end")
    g.line(375, 132, 357, 131, sw=0.5, stroke=DARK)
    # hoses
    ports = (164, 234, 304)
    ends = (86, 234, 382)
    for px, ex in zip(ports, ends):
        g.rect(px - 4, 146, 8, 7, fill=WHITE, sw=0.9)
        g.path(f"M{px},153 C{px},190 {ex},180 {ex},214", sw=3.2)
        g.path(f"M{px},153 C{px},190 {ex},180 {ex},214", sw=1.6, stroke=WHITE)
    boxes = [
        (16, "Low-side service port", "Suction side. Hose commonly blue."),
        (164, "Center (utility) hose", "To a recovery machine, vacuum pump or refrigerant cylinder. "
                                       "Commonly yellow."),
        (312, "High-side service port", "Discharge or liquid line. Hose commonly red."),
    ]
    for x, head, body in boxes:
        g.box(x, 216, 140, 50, head=head, body=body, body_size=SMALL, head_size=BODY)
    g.text(234, 280, "Never connect the compound gauge to the high side: high-side pressure can exceed its scale.",
           SMALL, anchor="middle")
    g.text(234, 290, "Colors are a common manufacturing convention, not a rule; check your own set. Not to scale.",
           SMALL, italic=True, anchor="middle")
    g.save()


# ----------------------------------------------------------------------------
# F5  Recovery setup, liquid first (Ch6; brief F3)
# ----------------------------------------------------------------------------
def f05():
    g = Fig("f05-recovery-setup.svg", 262,
            "Figure F5: a recovery setup, from the system through a certified recovery machine to a recovery "
            "cylinder on a scale, recovering liquid first and then vapor.")
    g.note("Liquid at the start speeds recovery: epa608_test_topics.txt l.194, l.262 (Type 2 and Type 3, "
           "Recovery Techniques). Certified equipment: cfr40_82_154.txt (b)(2), cfr40_82_158.txt; self-contained "
           "equipment: cfr40_82_152.txt. Fill by weight on an accurate scale: cfr49_173_304a.txt (c). Hose routing "
           "is schematic; no rates, levels or fill percentages are printed.")
    # the system
    g.rect(14, 40, 140, 150, fill=FAINT, sw=1.2, rx=4)
    g.text(84, 56, "System being serviced", HEAD, bold=True, anchor="middle")
    g.para(84, 70, "Recover the liquid first, then the remaining vapor.", 120, size=SMALL, anchor="middle")
    for y, name in ((100, "Liquid-line port"), (160, "Vapor port")):
        g.circle(154, y, 4, fill=WHITE, sw=1.2)
        g.text(146, y + 3, name, BODY, anchor="end")
    # recovery machine
    g.box(206, 92, 98, 64, head="Recovery machine", body="certified, self-contained", body_size=SMALL,
          sw=1.4, rx=3)
    # hoses in
    flow(g, [(158, 100), (206, 112)], sw=3.0)
    flow(g, [(158, 160), (206, 138)], sw=1.4, dash="5 3")
    g.badge(180, 92, 1)
    g.badge(180, 162, 2)
    # recovery cylinder on a scale
    cx = 392
    g.rect(cx - 28, 66, 56, 118, fill=PALE, sw=1.2, rx=12)
    g.rect(cx - 12, 54, 24, 12, fill=WHITE, sw=1.0)
    valve(g, cx, 50, vertical=False, s=4)
    g.text(cx, 128, "Recovery", BODY, bold=True, anchor="middle")
    g.text(cx, 138, "cylinder", BODY, bold=True, anchor="middle")
    g.rect(cx - 44, 184, 88, 12, fill=WHITE, sw=1.0)
    g.text(cx, 193, "Scale", SMALL, bold=True, anchor="middle")
    flow(g, [(304, 124), (330, 124), (330, 36), (cx, 36), (cx, 46)], sw=2.0)
    g.text(334, 210, "Fill by weight on the scale;", SMALL, anchor="start")
    g.text(334, 219.4, "do not overfill.", SMALL, anchor="start")
    # legend
    g.line(20, 232, 50, 232, sw=3.0)
    g.badge(62, 232, 1, r=6.5, size=7.5)
    g.text(74, 235, "Liquid first: liquid is far denser than vapor, so a liquid hose moves the most pounds "
                    "per minute.", SMALL)
    g.line(20, 248, 50, 248, sw=1.4, dash="5 3")
    g.badge(62, 248, 2, r=6.5, size=7.5)
    g.text(74, 251, "Then vapor: recover what boils off until the system reaches the required level.", SMALL)
    g.save()


# ----------------------------------------------------------------------------
# F6  Recovery cylinder (Ch7; brief F4)
# ----------------------------------------------------------------------------
def f06():
    g = Fig("f06-recovery-cylinder.svg", 306,
            "Figure F6: a refillable recovery cylinder with its gray body and yellow top named in words, the "
            "liquid and vapor valves, the dip tube, the pressure relief device and the fill line.")
    g.note("Refillable, DOT-approved, yellow and gray color code; risk of overfilling: epa608_test_topics.txt "
           "l.124-126 (Core, Safety). Two valves and a relief device: Ch7 FACT-CHECK (general equipment "
           "description); relief devices on compressed gas cylinders: cfr29_1910_101.txt (c), "
           "cfr49_173_301.txt (f)(1). Fill by weight on an accurate scale: cfr49_173_304a.txt (c). The fill line "
           "is labeled only as do-not-overfill against the cylinder's rated capacity: no percentage is printed.")
    cx, x0, x1, top, bot, shoulder = 200, 150, 250, 74, 274, 112
    g.clips.append(f'<clipPath id="cyl"><rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bot - top}" '
                   f'rx="22"/></clipPath>')
    g.rect(x0, top, x1 - x0, bot - top, fill=PALE, sw=0, rx=22)
    g.add(f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{shoulder - top}" fill="url(#dots)" '
          f'clip-path="url(#cyl)"/>')
    g.add(f'<rect x="{x0}" y="174" width="{x1 - x0}" height="{bot - 174}" fill="url(#hatchlight)" '
          f'clip-path="url(#cyl)"/>')
    g.line(x0, shoulder, x1, shoulder, sw=0.8)
    g.line(x0 + 2, 174, x1 - 2, 174, sw=1.0)
    g.rect(x0, top, x1 - x0, bot - top, fill="none", sw=1.6, rx=22)
    # valves, relief device, dip tube
    for vx in (178, 222):
        g.rect(vx - 5, 56, 10, 18, fill=WHITE, sw=1.0)
        g.ellipse(vx, 52, 11, 4, fill=WHITE, sw=1.2)
    g.rect(196, 62, 8, 12, fill=WHITE, sw=1.0)
    g.poly([(196, 62), (204, 62), (200, 55)], fill=INK)
    g.line(178, 74, 178, 264, sw=1.2, dash="4 2")
    # fill line
    g.line(x0 - 10, 150, x1 + 10, 150, sw=1.4, dash="6 3")
    # labels, right side
    label(g, 238, 92, "Top: painted yellow", 278, 96, size=BODY, bold=True)
    label(g, 222, 52, "Vapor valve: draws from the vapor space", 278, 52, size=BODY)
    label(g, 222, 128, "Vapor space", 278, 128, size=BODY)
    g.text(278, 148, "do not overfill —", BODY, bold=True)
    g.text(278, 158, "follow the cylinder's rated capacity", BODY, bold=True)
    g.line(276, 151, x1 + 11, 150, sw=0.5, stroke=DARK)
    label(g, 236, 230, "Liquid refrigerant", 278, 214, size=BODY)
    label(g, 242, 164, "Body: painted gray", 278, 186, size=BODY, bold=True)
    # labels, left side
    label(g, 178, 52, "Liquid valve", 120, 30, size=BODY, anchor="end")
    g.text(120, 40, "draws liquid through the dip tube", SMALL, anchor="end")
    label(g, 200, 58, "Pressure relief device", 120, 64, size=BODY, anchor="end")
    label(g, 178, 220, "Dip tube", 140, 224, size=BODY, anchor="end")
    g.text(14, 104, "Refillable recovery cylinder,", SMALL, bold=True)
    g.text(14, 113.4, "DOT-approved", SMALL, bold=True)
    # scale
    g.rect(130, 276, 140, 12, fill=WHITE, sw=1.0)
    g.text(200, 285, "Scale: fill by weight", SMALL, bold=True, anchor="middle")
    g.text(234, 301, "Dots = yellow top; gray tint = gray body; hatching = liquid. Schematic, not to scale.",
           SMALL, italic=True, anchor="middle")
    g.save()


# ----------------------------------------------------------------------------
# F7  Small-appliance passive recovery (Ch8; brief F6)
# ----------------------------------------------------------------------------
def f07():
    g = Fig("f07-small-appliance-passive-recovery.svg", 300,
            "Figure F7: system-dependent (passive) recovery from a small appliance through high-side and low-side "
            "access valves into a non-pressurized recovery container.")
    g.note("Two access valves when the compressor does not run; heat and strike the compressor; vacuum pump with "
           "a non-pressurized recovery container: epa608_test_topics.txt l.150-152 (Type 1, Recovery Techniques). "
           "System-dependent equipment: cfr40_82_152.txt; small appliance 5 lb or less: cfr40_82_152.txt; process "
           "stub: cfr40_82_154.txt (e). Remove solderless access fittings: epa608_test_topics.txt (Type 1). The "
           "capillary-tube reason is refrigeration practice (Ch8 FACT-CHECK). No amounts are printed.")
    # cabinet
    g.rect(14, 34, 206, 192, fill=WHITE, sw=1.4, rx=4)
    g.text(18, 26, "Small appliance (sealed system)", HEAD, bold=True)
    # evaporator, condenser, compressor, capillary
    g.box(36, 50, 86, 30, head="Evaporator", head_size=BODY, sw=1.0)
    zz = [(196, 170)]
    for k in range(10):
        zz.append((188 if k % 2 == 0 else 204, 160 - k * 10))
    zz.append((196, 62))
    g.polyline(zz, sw=1.2)
    g.text(184, 120, "Condenser", BODY, anchor="end")
    comp = (150, 200)
    g.circle(comp[0], comp[1], 16, fill=PALE, sw=1.4)
    g.polyline([(comp[0] + 14, comp[1] - 8), (196, 182), (196, 170)], sw=1.2)
    g.polyline([(196, 62), (196, 54), (170, 54)], sw=1.2)
    squig = [(170, 54)]
    for k in range(8):
        squig.append((166 - k * 5, 50 if k % 2 == 0 else 58))
    squig.append((122, 64))
    g.polyline(squig, sw=0.9)
    g.text(146, 98, "Capillary tube", BODY, anchor="middle")
    g.line(146, 89, 146, 60, sw=0.5, stroke=DARK)
    g.polyline([(36, 66), (26, 66), (26, comp[1]), (comp[0] - 16, comp[1])], sw=1.2)
    g.text(122, 186, "Compressor", BODY, anchor="end")
    g.line(124, 184, comp[0] - 12, 190, sw=0.5, stroke=DARK)
    # process stub and the two access valves
    g.line(comp[0] + 15, 206, 186, 206, sw=1.2)                # process stub
    g.rect(176, 202, 10, 8, fill=INK, sw=0.5)                  # low-side piercing valve
    g.rect(184, 49, 8, 10, fill=INK, sw=0.5)                   # high-side piercing valve
    # hoses to a tee and the container
    tee = (300, 150)
    flow(g, [(192, 54), (262, 54), (tee[0], tee[1] - 4)], sw=1.8)
    flow(g, [(186, 206), (262, 206), (tee[0], tee[1] + 4)], sw=1.8)
    g.circle(tee[0], tee[1], 4, fill=WHITE, sw=1.2)
    flow(g, [(tee[0] + 4, tee[1]), (392, tee[1]), (392, 166)], sw=1.8)
    g.path("M346,170 Q340,168 340,178 L340,214 Q340,224 352,224 L432,224 Q444,224 444,214 L444,178 "
           "Q444,168 438,170 Z", fill=WHITE, sw=1.2)
    g.para(392, 186, "Non-pressurized recovery container", 96, size=BODY, bold=True, anchor="middle")
    # labels
    g.text(232, 32, "High-side access valve", BODY, bold=True)
    g.text(232, 42, "(solderless piercing type)", SMALL)
    g.line(230, 36, 192, 50, sw=0.5, stroke=DARK)
    g.text(232, 222, "Low-side access valve", BODY, bold=True)
    g.text(232, 232, "on the process stub", SMALL)
    g.line(230, 220, 184, 210, sw=0.5, stroke=DARK)
    # notes
    notes = [
        "Compressor works: run it, so it pushes refrigerant out toward the container.",
        "Compressor does not work: use both valves, since the capillary tube traps refrigerant on both sides; "
        "warm the compressor and strike it sharply to free refrigerant from the oil.",
        "Remove solderless access fittings when the job is done.",
    ]
    y = 250
    for s in notes:
        g.text(16, y, "•", BODY)
        y = g.para(26, y, s, 428, size=SMALL) + 1
    g.save()


# ----------------------------------------------------------------------------
# F8  Low-pressure chiller (Ch11; brief F7)
# ----------------------------------------------------------------------------
def f08():
    g = Fig("f08-low-pressure-chiller.svg", 306,
            "Figure F8: a low-pressure centrifugal chiller with its condenser, purge unit, evaporator in a vacuum, "
            "rupture disc and evaporator charging valve. No pressure values are shown.")
    g.note("Low-pressure appliance definition: cfr40_82_152.txt; refrigerants boil near room temperature at "
           "atmospheric pressure: cfr40_82F_appendix_A.txt 5.2.3.2; centrifugal chillers: snap_chillers.txt. "
           "Purpose of the purge unit and charging through the evaporator charging valve: epa608_test_topics.txt "
           "l.276, l.300 (Type 3). Rupture-disc setting and maximum test pressure are GAPS (tools/refcache/"
           "GAPS.md): no pressure value of any kind is printed.")
    # condenser and evaporator shells
    g.rect(120, 78, 236, 40, fill=WHITE, sw=1.4, rx=18)
    g.text(238, 95, "Condenser", HEAD, bold=True, anchor="middle")
    g.text(238, 106, "air and other noncondensables collect at the top", SMALL, anchor="middle")
    g.rect(120, 196, 236, 44, fill=FAINT, sw=1.4, rx=18)
    g.text(238, 214, "Evaporator", HEAD, bold=True, anchor="middle")
    g.text(238, 225, "runs below atmospheric pressure (in a vacuum)", SMALL, anchor="middle")
    g.text(238, 234.4, "in normal operation", SMALL, anchor="middle")
    # compressor and piping
    g.rect(384, 132, 60, 40, fill=PALE, sw=1.4, rx=6)
    g.text(414, 148, "Centrifugal", SMALL, bold=True, anchor="middle")
    g.text(414, 158, "compressor", SMALL, bold=True, anchor="middle")
    flow(g, [(356, 218), (414, 218), (414, 172)])
    flow(g, [(414, 132), (414, 98), (356, 98)])
    flow(g, [(150, 118), (150, 196)], sw=1.4)
    valve(g, 150, 157, vertical=True, s=5)
    g.text(158, 160, "Metering device", SMALL)
    # water connections
    for y, d in ((90, 1), (106, -1)):
        if d > 0:
            g.arrow(78, y, 119, y, sw=1.0, head=4.5)
        else:
            g.arrow(119, y, 78, y, sw=1.0, head=4.5)
    g.text(74, 96, "Condenser", SMALL, anchor="end")
    g.text(74, 105.4, "water", SMALL, anchor="end")
    for y, d in ((208, 1), (226, -1)):
        if d > 0:
            g.arrow(78, y, 119, y, sw=1.0, head=4.5)
        else:
            g.arrow(119, y, 78, y, sw=1.0, head=4.5)
    g.text(74, 214, "Chilled water", SMALL, anchor="end")
    g.text(74, 223.4, "to and from", SMALL, anchor="end")
    g.text(74, 232.8, "the building", SMALL, anchor="end")
    # purge unit on top of the condenser
    g.box(208, 30, 64, 28, head="Purge unit", head_size=BODY, sw=1.2, rx=3)
    g.line(240, 58, 240, 78, sw=1.4)
    g.arrow(272, 38, 300, 24, sw=1.0, head=4.5)
    g.text(304, 22, "Air out", SMALL, bold=True)
    g.para(304, 32, "It separates air from refrigerant, returns the refrigerant and discharges the air.",
           150, size=SMALL)
    g.para(14, 32, "Purging much more often than before means air is leaking in.", 180, size=SMALL)
    # leak-in arrows on the evaporator
    for x in (196, 216):
        g.arrow(x, 266, x, 243, sw=1.0, head=4.5, dash="2 2")
    g.text(206, 278, "Leaks let air and moisture IN", SMALL, bold=True, anchor="middle")
    # rupture disc and charging valve
    g.line(300, 240, 300, 252, sw=1.2)
    g.rect(294, 252, 12, 4, fill=INK, sw=0.5)
    g.text(314, 264, "Rupture disc: bursts if pressure", SMALL)
    g.text(314, 273.4, "exceeds its rating (none shown)", SMALL)
    g.line(312, 261, 306, 256, sw=0.5, stroke=DARK)
    g.line(140, 240, 140, 254, sw=1.2)
    valve(g, 140, 259, vertical=False, s=5)
    g.text(128, 272, "Evaporator charging valve:", SMALL, bold=True, anchor="end")
    g.text(128, 281.4, "vapor first, then liquid", SMALL, anchor="end")
    g.line(129, 269, 135, 263, sw=0.5, stroke=DARK)
    g.text(234, 300, "Schematic, not to scale. No pressure values are shown.", SMALL, italic=True, anchor="middle")
    g.save()


FIGURES = [f01, f02, f03, f04, f05, f06, f07, f08]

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
