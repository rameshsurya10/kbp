#!/usr/bin/env python3
"""Draw the CCMA Book 1 figures F1-F10 as original black-and-white SVG line art.

Pattern: SIE Book 1 figures/build_svgs.py (same Fig helper API). Every SVG has a
viewBox 468 units wide and is placed at 6.5 in (468 / 72), so a font size of N
in this file prints at N pt. The floor is 7 pt (MIN_PT); this script refuses to
write a label below it, a label that leaves the canvas, or two labels whose
boxes overlap. Meaning is never carried by tone alone: every fill or hatch is
also named in text. Tube closures (F7) are named in words.

The facts printed in the figures are logged, with their primary sources
(tools/refcache/, file and line), in sme/figures.md. A value no cached primary
source supports is left off the figure. Anatomy (F1, F3, F6, F8) is schematic,
drawn from scratch, and not to scale.

Usage (from the book root):  python3 figures/build_svgs.py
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
               f'<!-- {self.desc} Original illustration by the author (CCMA Book 1, figures/build_svgs.py). -->'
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


# ---- shared schematic body outlines (F1, F8) --------------------------------
def body_front(g, cx, top, k, fill=FAINT, sw=0.9):
    """Front-view outline, arms at the sides, palms forward. 100 units tall times k."""
    P = lambda x, y: (cx + x * k, top + y * k)
    g.circle(cx, top + 8 * k, 7 * k, fill=fill, sw=sw)
    g.poly([P(-2.5, 14.5), P(2.5, 14.5), P(2.5, 18.5), P(-2.5, 18.5)], fill=fill, stroke=INK, sw=sw)
    g.poly([P(-11, 18), P(11, 18), P(10, 51), P(-10, 51)], fill=fill, stroke=INK, sw=sw)
    for s in (-1, 1):
        g.poly([P(s * 11, 18), P(s * 15.5, 20), P(s * 19, 52), P(s * 14.5, 52), P(s * 11.5, 26)],
               fill=fill, stroke=INK, sw=sw)
        g.ellipse(*P(s * 16.8, 55.5), 2.6 * k, 3.8 * k, fill=fill, sw=sw)
        g.poly([P(s * 10, 51), P(s * 1.2, 51), P(s * 2, 96), P(s * 8, 96)], fill=fill, stroke=INK, sw=sw)
        g.poly([P(s * 2, 96), P(s * 8, 96), P(s * 9.5, 99.5), P(s * 2, 99.5)], fill=fill, stroke=INK, sw=sw)


def body_side(g, cx, top, k, fill=FAINT, sw=0.9):
    """Side-view outline facing right (the nose marks the front). 100 units tall times k."""
    P = lambda x, y: (cx + x * k, top + y * k)
    g.circle(cx, top + 8 * k, 7 * k, fill=fill, sw=sw)
    g.poly([P(6.6, 6.5), P(9.2, 9.5), P(6.4, 10.8)], fill=fill, stroke=INK, sw=sw)
    g.poly([P(-2.5, 14.5), P(2.5, 14.5), P(2.5, 18.5), P(-2.5, 18.5)], fill=fill, stroke=INK, sw=sw)
    g.poly([P(-6, 18), P(6.5, 18), P(6, 51), P(-6.5, 51)], fill=fill, stroke=INK, sw=sw)
    g.poly([P(-5.5, 51), P(5.5, 51), P(4, 96), P(-3, 96)], fill=fill, stroke=INK, sw=sw)
    g.poly([P(-3, 96), P(4, 96), P(10, 98), P(10, 99.5), P(-3, 99.5)], fill=fill, stroke=INK, sw=sw)
    g.poly([P(-2.6, 19.5), P(2.4, 19.5), P(2.6, 52), P(-2, 52)], fill=fill, stroke=INK, sw=sw)
    g.ellipse(*P(0.4, 55.5), 2.4 * k, 3.8 * k, fill=fill, sw=sw)


# ============================================================================
# F1  Body planes and directional terms (Ch2)
# ============================================================================
def f01():
    g = Fig("f01-body-planes-directions.svg", 444,
            "Figure F1: the three body planes and the paired directional terms.")
    g.note("Sources: tools/refcache/nci_seer_directional_terms.txt l.26-84 (sme/figures.md rows 1-6).")
    # ---- top band: three planes -----------------------------------------
    g.text(4, 12, "Body planes", 10, bold=True)
    cols = [(78, "Sagittal plane", "Vertical, front to back. Divides the body into right and left sides.",
             "The median plane is the sagittal plane through the midline."),
            (234, "Frontal (coronal) plane", "Vertical, side to side. Divides the body into anterior "
             "(front) and posterior (back) portions.", None),
            (390, "Transverse (axial) plane", "Horizontal. Divides the body into upper and lower parts.", None)]
    k, top = 1.32, 24
    for i, (cx, head, body, extra) in enumerate(cols):
        if i == 1:
            body_side(g, cx, top, k)
        else:
            body_front(g, cx, top, k)
        if i == 0:      # sagittal: vertical plane seen edge-on through the midline
            g.line(cx, top - 4, cx, top + 136, sw=2.2, dash="6 3")
        elif i == 1:    # frontal: vertical plane seen edge-on from the side
            g.line(cx, top - 4, cx, top + 136, sw=2.2, dash="6 3")
        else:           # transverse: horizontal plane at the waist
            g.line(cx - 46, top + 46 * k, cx + 46, top + 46 * k, sw=2.2, dash="6 3")
        y = g.para(cx, top + 152, head, 150, size=HEAD, bold=True, anchor="middle")
        y = g.para(cx, y, body, 148, size=BODY, anchor="middle")
        if extra:
            g.para(cx, y + 1, extra, 148, size=SMALL, italic=True, anchor="middle")
    g.text(234, 236, "Dashed line = the plane, seen edge-on.", SMALL, italic=True, anchor="middle")
    g.line(4, 244, 464, 244, sw=0.6, stroke=MID)

    # ---- bottom band: directional terms ---------------------------------
    g.text(4, 258, "Directional terms (each is relative to another structure)", 10, bold=True)
    cx, top, k = 150, 290, 1.25
    body_front(g, cx, top, k)
    # superior / inferior
    g.arrow(cx, top - 4, cx, top - 22, sw=1.2)
    g.text(cx + 8, top - 14, "Superior (cranial): toward the head; upper", BODY)
    g.arrow(cx + 32, top + 112, cx + 32, top + 130, sw=1.2)
    g.text(cx + 40, top + 128, "Inferior (caudal): away from the head; lower", BODY)
    # medial / lateral at chest height on the figure's left side (viewer's right)
    ym = top + 30 * k
    g.arrow(cx + 26, ym, cx + 6, ym, sw=1.2)
    g.arrow(cx + 30, ym + 12, cx + 52, ym + 12, sw=1.2)
    g.text(cx + 60, ym - 8, "Medial: toward the midline", BODY)
    g.text(cx + 60, ym + 15, "Lateral: away from the midline", BODY)
    # proximal / distal along the other arm (viewer's left)
    ax = cx - 22 * k
    g.arrow(ax - 12, top + 46 * k, ax - 7, top + 26 * k, sw=1.2)
    g.arrow(ax - 9, top + 52 * k, ax - 13, top + 68 * k, sw=1.2)
    g.para(4, top + 18, "Proximal: nearer the trunk or the point of origin", 92, size=BODY)
    g.para(4, top + 76, "Distal: farther from the trunk or the point of origin", 92, size=BODY)
    # side view: anterior / posterior
    sx = 400
    body_side(g, sx, top, k)
    g.arrow(sx + 14, top + 32, sx + 40, top + 32, sw=1.2)
    g.arrow(sx - 12, top + 32, sx - 38, top + 32, sw=1.2)
    g.para(sx + 22, top + 46, "Anterior (ventral): front", 46, size=BODY)
    g.para(sx - 66, top + 46, "Posterior (dorsal): back", 46, size=BODY)
    g.text(sx, top + 140, "Side view", SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F2  Injection angles: IM, subcutaneous, intradermal (Ch7)
# ============================================================================
def syringe(g, tip, ang_deg, needle, barrel=48):
    """Needle with its tip at `tip`, pointing into the skin at ang_deg below horizontal (to the right)."""
    a = math.radians(ang_deg)
    ux, uy = math.cos(a), math.sin(a)          # unit vector toward the tip
    nx, ny = -uy, ux                           # normal
    tx, ty = tip
    hx, hy = tx - ux * needle, ty - uy * needle            # hub point
    g.line(hx, hy, tx, ty, sw=1.2)
    def q(d, s):                                            # d back from hub, s sideways
        return (hx - ux * d + nx * s, hy - uy * d + ny * s)
    g.poly([q(0, -1.8), q(0, 1.8), q(5, 2.6), q(5, -2.6)], fill=DARK, stroke=INK, sw=0.6)
    g.poly([q(5, -5), q(5, 5), q(5 + barrel, 5), q(5 + barrel, -5)], fill=WHITE, stroke=INK, sw=0.9)
    for t in range(1, 5):
        g.line(*q(5 + t * barrel / 5, -5), *q(5 + t * barrel / 5, -1.5), sw=0.5)
    g.poly([q(5 + barrel, -1), q(5 + barrel, 1), q(barrel + 16, 1), q(barrel + 16, -1)],
           fill=DARK, stroke=INK, sw=0.5)
    g.poly([q(barrel + 16, -5), q(barrel + 16, 5), q(barrel + 18, 5), q(barrel + 18, -5)],
           fill=DARK, stroke=INK, sw=0.5)


def f02():
    g = Fig("f02-injection-angles.svg", 300,
            "Figure F2: needle angles for intramuscular, subcutaneous and intradermal injections.")
    g.note("Sources: cdc_pinkbook_ch6_vaccine_administration.txt l.296, l.345, l.351; "
           "cdc_mantoux_tst_poster.txt l.133 (sme/figures.md rows 7-11).")
    sk = 118                           # skin surface
    layers = [("Epidermis", sk, 6, "dots"), ("Dermis", sk + 6, 18, "hatchlight"),
              ("Subcutaneous tissue (fat)", sk + 24, 44, None), ("Muscle", sk + 68, 56, "hlines")]
    x0, x1 = 112, 464
    for name, y, h, pat in layers:
        if pat:
            g.rect(x0, y, x1 - x0, h, fill=f"url(#{pat})", stroke=INK, sw=0.6)
        else:
            g.rect(x0, y, x1 - x0, h, fill=WHITE, stroke=INK, sw=0.6)
            for cx in range(126, 460, 26):
                for cy in (y + 12, y + 31):
                    g.ellipse(cx + (7 if cy > y + 20 else 0), cy, 9, 6.5, fill=WHITE, stroke=MID, sw=0.6)
    # layer labels in a left column with leaders
    lab = [("Skin surface", sk - 6, sk), ("Epidermis", sk + 6, sk + 3), ("Dermis", sk + 20, sk + 15),
           ("Subcutaneous", sk + 40, sk + 40), ("tissue (fat)", sk + 49, None), ("Muscle", sk + 98, sk + 96)]
    for s, ty, ly in lab:
        g.text(104, ty, s, BODY, anchor="end", bold=(s != "Skin surface"))
        if ly is not None:
            g.line(106, ty - 2.8, x0 - 1, ly, sw=0.5, stroke=DARK)
    g.line(x0, sk, x1, sk, sw=1.4)
    # three needles
    syringe(g, (156, sk + 98), 90, 104)
    syringe(g, (290, sk + 46), 45, 78, barrel=36)
    syringe(g, (452, sk + 14), 10, 140)
    # angle marks on the skin surface
    g.polyline([(156, sk - 10), (146, sk - 10), (146, sk)], sw=0.8)          # right-angle mark
    g.text(142, sk - 14, "90°", 10, bold=True, anchor="end")
    ex = 290 - 46                       # 45 degree entry point
    g.arc(ex, sk, 24, 180, 225)
    g.text(ex - 30, sk - 16, "45°", 10, bold=True, anchor="end")
    ex = 452 - 14 / math.tan(math.radians(10))
    g.arc(ex, sk, 30, 180, 190)
    g.text(ex - 18, sk - 15, "5–15°", 10, bold=True, anchor="end")
    # titles
    for cx, t1, t2 in [(156, "Intramuscular (IM)", "Needle at 90°"),
                       (272, "Subcutaneous", "Needle at 45°"),
                       (406, "Intradermal (ID)", "Bevel up, 5–15°")]:
        g.text(cx, 12, t1, HEAD, bold=True, anchor="middle")
        g.text(cx, 23, t2, BODY, italic=True, anchor="middle")
    # what each reaches
    ny = sk + 136
    g.para(150, ny, "IM: through the skin and subcutaneous tissue into the muscle.", 104, size=BODY, anchor="middle")
    g.para(280, ny, "Subcutaneous: into the fatty tissue below the dermis and above the muscle.", 112,
           size=BODY, anchor="middle")
    g.para(412, ny, "ID: a shallow angle, the bevel just under the skin surface.", 100, size=BODY, anchor="middle")
    g.text(234, 294, "Schematic, not to scale. Angles per CDC (vaccine administration; Mantoux skin test).",
           SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F3  IM injection sites (Ch7)
# ============================================================================
def f03():
    g = Fig("f03-im-injection-sites.svg", 340,
            "Figure F3: intramuscular injection sites: deltoid, vastus lateralis and ventrogluteal.")
    g.note("Sources: cdc_pinkbook_ch6_vaccine_administration.txt l.351-354, l.370, l.374-390 "
           "(sme/figures.md rows 12-16).")
    for x in (154, 310):
        g.line(x, 6, x, 284, sw=0.6, stroke=MID)

    # ---- (a) deltoid: shoulder and upper arm, side view --------------------
    g.text(77, 14, "Deltoid", 10, bold=True, anchor="middle")
    g.text(77, 26, "upper arm, side view", SMALL, italic=True, anchor="middle")
    g.path("M40,214 L44,100 C44,62 62,44 86,44 C110,44 128,62 128,100 L124,214 Z", fill=FAINT, sw=1.0)
    g.path("M48,84 C56,56 116,56 124,84 C112,110 98,134 86,156 C74,134 60,110 48,84 Z",
           fill="url(#hatch)", sw=1.0)
    g.circle(86, 98, 3.4, fill=WHITE, stroke=INK, sw=1.4)
    g.text(86, 196, "Upper arm", SMALL, italic=True, anchor="middle")
    g.para(77, 234, "Inject into the middle (thickest part) of the deltoid muscle.", 140,
           size=BODY, anchor="middle")
    g.para(77, 260, "CDC: recommended site for adults; preferred for ages 3–18.", 140,
           size=SMALL, italic=True, anchor="middle")

    # ---- (b) vastus lateralis: thigh, front view ----------------------------
    g.text(232, 14, "Vastus lateralis", 10, bold=True, anchor="middle")
    g.text(232, 26, "right thigh, front view", SMALL, italic=True, anchor="middle")
    g.path("M188,40 C200,34 262,34 276,42 C278,90 270,150 258,196 L214,196 C206,150 196,100 188,40 Z",
           fill=FAINT, sw=1.0)
    g.ellipse(236, 202, 22, 9, fill=FAINT, sw=1.0)
    g.path("M196,80 C200,66 210,62 214,72 C218,110 214,148 206,170 C202,146 198,114 196,80 Z",
           fill="url(#hatch)", sw=1.0)
    g.circle(206, 118, 3.4, fill=WHITE, stroke=INK, sw=1.4)
    g.text(278, 56, "Hip", BODY, anchor="start")
    g.text(262, 205, "Knee", BODY, anchor="start")
    g.text(170, 62, "Lateral", BODY, italic=True, anchor="middle")
    g.text(170, 71, "(outer)", BODY, italic=True, anchor="middle")
    g.para(232, 234, "Anterolateral thigh (front and outer side).", 140, size=BODY, anchor="middle")
    g.para(232, 260, "CDC: recommended site for most infants; preferred for toddlers.", 140,
           size=SMALL, italic=True, anchor="middle")

    # ---- (c) ventrogluteal: hip, side view ----------------------------------
    g.text(389, 14, "Ventrogluteal", 10, bold=True, anchor="middle")
    g.text(389, 26, "left hip, side view", SMALL, italic=True, anchor="middle")
    g.path("M330,58 C350,44 420,44 446,62 C452,110 440,170 430,214 L350,214 C342,170 330,110 330,58 Z",
           fill=FAINT, sw=1.0)
    asis = (432, 84)
    tub = (382, 62)
    gt = (372, 150)
    g.path("M342,80 C356,58 400,52 436,80", sw=1.6, dash="4 2")                       # iliac crest
    g.poly([asis, tub, gt], fill="none", stroke=INK, sw=1.0)
    for p in (asis, tub, gt):
        g.circle(*p, 3.0, fill=INK, stroke=INK)
    cxv, cyv = (asis[0] + tub[0] + gt[0]) / 3, (asis[1] + tub[1] + gt[1]) / 3
    g.circle(cxv, cyv, 3.6, fill=WHITE, stroke=INK, sw=1.4)
    g.line(cxv - 6, cyv, cxv + 6, cyv, sw=0.8)
    g.line(cxv, cyv - 6, cxv, cyv + 6, sw=0.8)
    g.line(432, 84, 444, 118, sw=0.5)
    g.para(462, 128, "Anterior superior iliac spine", 54, size=SMALL, anchor="end", halo=True)
    g.text(452, 206, "front", SMALL, italic=True, anchor="end")
    g.arrow(412, 216, 446, 216, sw=0.8, head=4)
    g.text(382, 46, "Tubercle of the iliac crest", SMALL, anchor="middle", halo=True)
    g.para(368, 166, "Upper border of the greater trochanter", 92, size=SMALL, anchor="middle")
    g.para(389, 234, "Inject at the center of the triangle formed by the three landmarks.", 150,
           size=BODY, anchor="middle")
    g.para(389, 260, "CDC describes this site for when a gluteal site must be used.", 150,
           size=SMALL, italic=True, anchor="middle")

    # legend
    g.hatch_rect(6, 298, 14, 9, pattern="hatch", sw=0.6)
    g.text(24, 306, "Hatched = target muscle", SMALL)
    g.circle(132, 302.5, 3.2, fill=WHITE, stroke=INK, sw=1.2)
    g.text(139, 306, "Circle = injection point", SMALL)
    g.circle(240, 302.5, 3.0, fill=INK, stroke=INK)
    g.text(247, 306, "Black dot = bony landmark", SMALL)
    g.text(234, 328, "Schematic outlines, not to scale. Follow the provider's order and your facility's "
           "policy for site choice.", SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F4  Chain of infection (Ch9)
# ============================================================================
def f04():
    g = Fig("f04-chain-of-infection.svg", 192,
            "Figure F4: the six links of the chain of infection, with a way to break each link.")
    g.note("Source: cdc_chain_of_infection.txt l.10-20, l.134-140 (sme/figures.md rows 17-23).")
    links = [
        ("1. Infectious agent", "The pathogen.", "Treat the infection (for example, antibiotics)."),
        ("2. Reservoir", "Where the agent lives and multiplies: people, animals, environment.",
         "Treat infected carriers; decontaminate or cover the source."),
        ("3. Portal of exit", "The path by which the agent leaves its host.",
         "Mask and gloves protect others from the wearer, too."),
        ("4. Mode of transmission", "Direct (contact, droplet) or indirect (airborne, vehicle, vector).",
         "Isolation, hand washing, cleaning the vehicle, air filtering."),
        ("5. Portal of entry", "How the agent enters the new host.",
         "Barriers such as gloves, masks and long sleeves."),
        ("6. Susceptible host", "A person who can become infected.", "Vaccination."),
    ]
    bw, bh, gap = 140, 74, 20
    xs = [4, 4 + bw + gap, 4 + 2 * (bw + gap)]
    ys = [6, 6 + bh + 36]
    pos = [(xs[0], ys[0]), (xs[1], ys[0]), (xs[2], ys[0]), (xs[2], ys[1]), (xs[1], ys[1]), (xs[0], ys[1])]
    for (x, y), (head, body, brk) in zip(pos, links):
        g.rect(x, y, bw, bh, fill=WHITE, sw=1.0)
        g.rect(x, y, bw, 15, fill=PALE, sw=1.0)
        g.text(x + bw / 2, y + 11, head, HEAD, bold=True, anchor="middle")
        yy = g.para(x + 5, y + 26, body, bw - 10, size=BODY)
        g.line(x + 5, yy - 5, x + bw - 5, yy - 5, sw=0.4, stroke=MID, dash="2 2")
        g.para(x + 5, yy + 4, "Break it: " + brk, bw - 10, size=BODY, italic=True)
    # arrows around the loop
    for a, b in [(0, 1), (1, 2)]:
        g.arrow(pos[a][0] + bw + 2, ys[0] + bh / 2, pos[b][0] - 2, ys[0] + bh / 2, sw=1.6)
    for a, b in [(3, 4), (4, 5)]:
        g.arrow(pos[a][0] - 2, ys[1] + bh / 2, pos[b][0] + bw + 2, ys[1] + bh / 2, sw=1.6)
    g.arrow(xs[2] + bw / 2, ys[0] + bh + 2, xs[2] + bw / 2, ys[1] - 2, sw=1.6)
    g.arrow(xs[0] + bw / 2, ys[1] - 2, xs[0] + bw / 2, ys[0] + bh + 2, sw=1.6)
    g.text(234, ys[0] + bh + 21, "Break any one link and the chain is broken.", 9.5, bold=True,
           anchor="middle")
    g.save()


# ============================================================================
# F5  PPE donning and doffing order (Ch9)
# ============================================================================
def f05():
    g = Fig("f05-ppe-don-doff.svg", 300,
            "Figure F5: the CDC sequence for putting on PPE and two CDC examples for removing it.")
    g.note("Source: cdc_ppe_sequence.txt l.2-149 (sme/figures.md rows 24-28).")
    cols = [
        ("Putting on (donning)", "CDC sequence", [
            ("Gown", "Neck to knees, arms to wrists; fasten at neck and waist."),
            ("Mask or respirator", "Ties or bands secured; fit to nose bridge; fit-check a respirator."),
            ("Goggles or face shield", "Over face and eyes; adjust to fit."),
            ("Gloves", "Extend over the cuffs of the gown."),
        ]),
        ("Removing (doffing)", "CDC example 1", [
            ("Gloves", "The outside of gloves is contaminated."),
            ("Goggles or face shield", "Remove from the back by the band or ear pieces."),
            ("Gown", "Unfasten; pull away touching the inside only; roll inside out."),
            ("Mask or respirator", "Grasp bottom ties, then top; do not touch the front."),
            ("Hand hygiene", "Immediately after removing all PPE."),
        ]),
        ("Removing (doffing)", "CDC example 2", [
            ("Gown and gloves together", "Peel gloves off with the gown, touching only their insides."),
            ("Goggles or face shield", "Remove from the back."),
            ("Mask or respirator", "Grasp bottom ties, then top; do not touch the front."),
            ("Hand hygiene", "Immediately after removing all PPE."),
        ]),
    ]
    cw, gap = 146, 8
    for i, (head, sub, steps) in enumerate(cols):
        x = 6 + i * (cw + gap)
        g.rect(x, 4, cw, 30, fill=PALE if i == 0 else WHITE, sw=1.0)
        g.text(x + cw / 2, 17, head, HEAD, bold=True, anchor="middle")
        g.text(x + cw / 2, 28, sub, BODY, italic=True, anchor="middle")
        y = 42
        for n, (name, body) in enumerate(steps, 1):
            h = 41
            g.rect(x, y, cw, h, fill=WHITE, sw=0.8)
            g.badge(x + 11, y + 11, n)
            g.text(x + 23, y + 14, name, BODY, bold=True)
            assert len(wrap(body, SMALL, cw - 27)) <= 2, body
            g.para(x + 23, y + 25, body, cw - 27, size=SMALL)
            if n < len(steps):
                g.arrow(x + 11, y + h, x + 11, y + h + 6, sw=0.9, head=4)
            y += h + 6
    g.para(234, 284, "Remove all PPE before leaving the patient room except a respirator; remove it after "
           "leaving and closing the door. Perform hand hygiene between steps if hands become contaminated.",
           450, size=SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F6  Antecubital veins (Ch11) -- drawn from scratch
# ============================================================================
def f06():
    g = Fig("f06-antecubital-veins.svg", 360,
            "Figure F6: the main superficial veins of the antecubital area, right arm, front view.")
    g.note("Sources: statpearls_cubital_fossa.txt l.41, l.48, l.81-85, l.101; statpearls_upper_limb_veins.txt "
           "l.28, l.140; statpearls_phlebotomy.txt l.40-42 (sme/figures.md rows 29-34).")
    cx = 234
    # arm outline: lower upper arm (top) to hand (bottom), palm facing the viewer
    g.path("M166,6 C164,60 168,110 172,150 C178,200 192,250 200,298 L268,298 C276,250 290,200 296,150 "
           "C300,110 304,60 302,6", fill=FAINT, sw=1.1)
    # hand; the thumb is on the viewer's left (the lateral side of a right arm, palm forward)
    g.path("M200,298 C196,316 198,332 204,346 L264,346 C270,332 272,316 268,298", fill=FAINT, sw=1.1)
    g.path("M201,306 C186,312 178,326 182,340 C188,344 194,336 198,326", fill=FAINT, sw=1.1)
    # elbow crease
    g.path("M176,152 C204,164 264,164 292,152", sw=0.8, dash="3 2", stroke=DARK)
    veins = ["M214,296 C210,250 200,200 194,160 C188,120 186,60 188,6",          # cephalic (lateral)
             "M256,296 C262,250 272,200 278,150 C282,110 284,60 284,6",          # basilic (medial)
             "M196,182 C222,166 252,146 280,124"]                               # median cubital
    for d in veins:
        g.path(d, sw=6.0, stroke=DARK)
    for d in veins:
        g.path(d, sw=1.6, stroke=WHITE)
    # side labels
    g.text(110, 16, "Lateral (thumb side)", BODY, italic=True, anchor="middle")
    g.text(362, 16, "Medial (little-finger side)", BODY, italic=True, anchor="middle")
    g.text(cx, 356, "Right arm, front view, palm forward", SMALL, italic=True, anchor="middle")
    # labels with leaders
    g.line(186, 92, 150, 86, sw=0.6)
    g.para(146, 72, "Cephalic vein", 136, size=HEAD, bold=True, anchor="end")
    g.para(146, 84, "Runs up the lateral (thumb) side of the forearm and arm.", 136, size=BODY, anchor="end")
    g.line(240, 156, 318, 150, sw=0.6)
    g.para(322, 138, "Median cubital vein", 142, size=HEAD, bold=True)
    g.para(322, 150, "Links the cephalic and basilic veins across the front of the elbow. Superficial; "
           "the most common venipuncture site.", 142, size=BODY)
    g.line(274, 230, 318, 236, sw=0.6)
    g.para(322, 226, "Basilic vein", 142, size=HEAD, bold=True)
    g.para(322, 238, "Runs up the medial side. It lies near an artery and a nerve, so a puncture here "
           "needs extra care.", 142, size=BODY)
    g.line(180, 156, 150, 164, sw=0.6)
    g.para(146, 160, "Antecubital fossa (front of the elbow)", 120, size=BODY, anchor="end")
    g.para(146, 222, "Vein patterns vary from person to person; the pattern shown is the most common.",
           136, size=SMALL, italic=True, anchor="end")
    g.save()


# ============================================================================
# F7  Order of draw (Ch11) -- drawn from scratch, closures named in words
# ============================================================================
def tube(g, x, y, closure_style, label=None):
    """Small tube icon: stopper (pattern only distinguishes the drawing; the word names it)."""
    if closure_style == "bottle":
        g.rect(x + 1, y + 6, 18, 22, fill=WHITE, sw=0.8, rx=3)
        g.rect(x + 5, y + 1, 10, 6, fill=PALE, sw=0.8)
        return
    g.rect(x + 5, y + 2, 10, 7, fill=PALE, sw=0.8, rx=1)
    g.path(f"M{x + 6},{y + 9} L{x + 6},{y + 25} C{x + 6},{y + 30} {x + 14},{y + 30} {x + 14},{y + 25} "
           f"L{x + 14},{y + 9}", fill=WHITE, sw=0.8)


def f07():
    g = Fig("f07-order-of-draw.svg", 300,
            "Figure F7: a commonly published order of draw for evacuated tubes, closures named in words.")
    g.note("Sources: who_drawing_blood_2010.txt l.1329-1499 (Table 2.3); umich_mlabs_order_of_draw.txt "
           "l.13-23; CLSI GP41 is proprietary and was not read (sme/figures.md rows 35-41).")
    rows = [
        ("Blood culture bottles", "Culture broth", "Microbiology (blood cultures)"),
        ("Light blue", "Sodium citrate", "Coagulation tests; fill completely"),
        ("Red or gold (serum separator)", "Clot activator; gold also has a separator gel",
         "Serum: chemistry, serology"),
        ("Green or light green", "Sodium or lithium heparin (light green adds gel)", "Plasma: chemistry"),
        ("Lavender (purple)", "EDTA", "Hematology (blood counts)"),
        ("Gray", "Sodium fluoride and potassium oxalate", "Glucose"),
    ]
    xc = [6, 30, 58, 176, 316]          # order, icon, closure, additive, use
    wc = [24, 28, 116, 138, 146]
    hy, rh = 6, 36
    g.rect(6, hy, 456, 20, fill=PALE, sw=1.0)
    for x, t in zip(xc, ["#", "", "Closure (stopper) color", "Additive", "Common use"]):
        g.text(x + 4, hy + 14, t, BODY, bold=True)
    y = hy + 20
    for i, (clo, add, use) in enumerate(rows, 1):
        g.rect(6, y, 456, rh, fill=WHITE, sw=0.6)
        g.badge(18, y + rh / 2, i)
        tube(g, xc[1], y + 3, "bottle" if i == 1 else "tube")
        lines_c = wrap(clo, HEAD, wc[2] - 6, True)
        yy = y + rh / 2 - (len(lines_c) - 1) * HEAD * LH / 2 + 3
        for ln in lines_c:
            g.text(xc[2] + 4, yy, ln, HEAD, bold=True)
            yy += HEAD * LH
        for x, w, s in ((xc[3], wc[3], add), (xc[4], wc[4], use)):
            ls = wrap(s, BODY, w - 8)
            yy = y + rh / 2 - (len(ls) - 1) * BODY * LH / 2 + 3
            for ln in ls:
                g.text(x + 4, yy, ln, BODY)
                yy += BODY * LH
        y += rh
    for x in xc[1:]:
        g.line(x, hy, x, y, sw=0.5, stroke=MID)
    g.para(234, y + 14, "First tube at the top, last at the bottom. Drawing in this order keeps one tube's "
           "additive from being carried into the next.", 452, size=BODY, anchor="middle")
    g.para(234, y + 38, "Sequence commonly published by U.S. clinical laboratories, based on CLSI guidance. "
           "Local orders differ (for example, where red and gold go, or extra tube types). Stopper colors can "
           "vary by maker: always follow your laboratory's procedure.", 452, size=SMALL, italic=True,
           anchor="middle")
    g.save()


# ============================================================================
# F8  12-lead electrode placement (Ch12)
# ============================================================================
def f08():
    g = Fig("f08-ekg-electrode-placement.svg", 324,
            "Figure F8: 12-lead EKG electrode positions: six chest electrodes and four limb electrodes.")
    g.note("Sources: openrn_advanced_skills_ch7_ecg.txt l.103, l.806-811; pmc1122339_abc_ecg_leads_rate.txt "
           "l.109; statpearls_electrocardiogram.txt l.123-129 (sme/figures.md rows 42-49).")
    cx = 150                     # sternum midline
    # torso outline
    g.path("M40,40 C62,26 104,22 128,22 L172,22 C196,22 238,26 260,40 C270,90 272,150 266,220 "
           "L34,220 C28,150 30,90 40,40 Z", fill=FAINT, sw=1.1)
    # clavicles and sternum
    g.path("M58,46 C80,40 112,44 140,52", sw=1.6)
    g.path("M242,46 C220,40 188,44 160,52", sw=1.6)
    g.rect(cx - 9, 50, 18, 120, fill=WHITE, sw=1.0, rx=4)
    # intercostal-space guides
    y4, y5 = 122, 147
    g.line(44, y4, 256, y4, sw=0.6, stroke=DARK, dash="2 2")
    g.line(44, y5, 270, y5, sw=0.6, stroke=DARK, dash="2 2")
    g.text(4, y4 - 12, "4th intercostal", SMALL, italic=True, halo=True)
    g.text(4, y4 - 3, "space", SMALL, italic=True, halo=True)
    g.text(4, y5 + 9, "5th intercostal", SMALL, italic=True, halo=True)
    g.text(4, y5 + 18, "space", SMALL, italic=True, halo=True)
    # vertical reference lines on the patient's left (viewer's right)
    mcl, aal, mal = cx + 66, cx + 100, cx + 118
    for x, nm in ((mcl, "Midclavicular line"), (aal, "Anterior axillary line"), (mal, "Midaxillary line")):
        g.line(x, 40 if x < 260 else 60, x, 220, sw=0.6, stroke=DARK, dash="5 3")
    g.text(mcl, 240, "Midclavicular", SMALL, anchor="middle")
    g.text(mcl, 249, "line", SMALL, anchor="middle")
    g.text(aal + 4, 240, "Anterior", SMALL, anchor="middle")
    g.text(aal + 4, 249, "axillary", SMALL, anchor="middle")
    g.text(mal + 22, 240, "Mid-", SMALL, anchor="middle")
    g.text(mal + 22, 249, "axillary", SMALL, anchor="middle")
    g.line(mal, 220, mal + 16, 232, sw=0.5)
    # electrodes
    e = {"V1": (cx - 15, y4), "V2": (cx + 15, y4), "V4": (mcl, y5), "V5": (aal, y5), "V6": (mal, y5)}
    e["V3"] = ((e["V2"][0] + e["V4"][0]) / 2, (e["V2"][1] + e["V4"][1]) / 2)
    for n, (x, y) in e.items():
        g.circle(x, y, 6.2, fill=WHITE, stroke=INK, sw=1.4)
        g.circle(x, y, 1.6, fill=INK, stroke=INK)
    lab = {"V1": (cx - 30, y4 - 10, "end"), "V2": (cx + 22, y4 - 10, "start"),
           "V3": (e["V3"][0] - 4, e["V3"][1] + 18, "middle"), "V4": (mcl, y5 + 18, "middle"),
           "V5": (aal, y5 + 18, "middle"), "V6": (mal + 10, y5 - 10, "start")}
    for n, (x, y, an) in lab.items():
        g.text(x, y, n, HEAD, bold=True, anchor=an, halo=True)
    g.text(150, 14, "Chest (precordial) electrodes", 10, bold=True, anchor="middle")
    # key under the torso
    key = ["V1: 4th intercostal space, right sternal border", "V2: 4th intercostal space, left sternal border",
           "V3: midway between V2 and V4", "V4: 5th intercostal space, midclavicular line",
           "V5: anterior axillary line, level with V4", "V6: midaxillary line, level with V4 and V5"]
    for i, s in enumerate(key):
        g.text(4, 264 + i * 10, s, BODY)
    # ---- limb electrodes panel ------------------------------------------
    g.line(312, 6, 312, 318, sw=0.6, stroke=MID)
    g.text(390, 14, "Limb electrodes", 10, bold=True, anchor="middle")
    bx, top, k = 390, 30, 2.2
    body_front(g, bx, top, k)
    limbs = {"RA": (bx - 17.5 * k, top + 46 * k), "LA": (bx + 17.5 * k, top + 46 * k),
             "RL": (bx - 5 * k, top + 88 * k), "LL": (bx + 5 * k, top + 88 * k)}
    for n, (x, y) in limbs.items():
        g.circle(x, y, 5.5, fill=WHITE, stroke=INK, sw=1.4)
        g.circle(x, y, 1.4, fill=INK, stroke=INK)
    g.text(limbs["RA"][0] - 9, limbs["RA"][1] + 3, "RA", HEAD, bold=True, anchor="end")
    g.text(limbs["LA"][0] + 9, limbs["LA"][1] + 3, "LA", HEAD, bold=True)
    g.text(limbs["RL"][0] - 9, limbs["RL"][1] + 3, "RL", HEAD, bold=True, anchor="end")
    g.text(limbs["LL"][0] + 9, limbs["LL"][1] + 3, "LL", HEAD, bold=True)
    g.para(390, 262, "RA right arm, LA left arm, RL right leg, LL left leg. 10 electrodes in all.",
           150, size=SMALL, anchor="middle")
    g.para(390, 286, "Front views: the patient's right is on your left.", 150, size=SMALL,
           italic=True, anchor="middle")
    g.save()


# ============================================================================
# F9  EKG waveform with intervals (Ch12)
# ============================================================================
def f09():
    g = Fig("f09-ekg-waveform.svg", 254,
            "Figure F9: one P-QRS-T complex on EKG paper with the PR interval, QRS complex, ST segment and QT interval.")
    g.note("Sources: statpearls_electrocardiogram.txt l.121, l.164, l.179, l.201, l.213; "
           "openrn_advanced_skills_ch7_ecg.txt l.164-169, l.259, l.300; pmc1122339_abc_ecg_leads_rate.txt "
           "l.26-28 (sme/figures.md rows 50-56).")
    g.note("Drawn complex (times in s): P 0.20-0.30, PR 0.16, QRS 0.36-0.44 (0.08), ST 0.44-0.54, "
           "T 0.54-0.72, QT 0.36 (QRS start to T end). All inside the printed normal ranges.")
    box = 11.0                       # one small box = 1 mm = 0.04 s horizontally, 0.1 mV vertically
    gx, gy, nx, ny = 15, 6, 40, 15
    base = gy + 11 * box             # baseline 11 boxes down (R peak 9 mm, 2 boxes of headroom)
    gw, gh = nx * box, ny * box
    g.rect(gx, gy, gw, gh, fill=WHITE, stroke=DARK, sw=0.8)
    for i in range(1, nx):
        big = i % 5 == 0
        g.line(gx + i * box, gy, gx + i * box, gy + gh, stroke=MID if big else LIGHT, sw=0.8 if big else 0.35)
    for j in range(1, ny):
        big = j % 5 == 0
        g.line(gx, gy + j * box, gx + gw, gy + j * box, stroke=MID if big else LIGHT, sw=0.8 if big else 0.35)
    X = lambda t: gx + t / 0.04 * box
    Y = lambda mm: base - mm * box
    p = [(X(0.0), Y(0)), (X(0.20), Y(0))]
    for i in range(1, 11):              # P wave, half-sine 0.10 s, 1.5 mm
        t = 0.20 + i * 0.01
        p.append((X(t), Y(1.5 * math.sin(math.pi * i / 10))))
    p += [(X(0.36), Y(0)), (X(0.375), Y(-1)), (X(0.40), Y(9)), (X(0.425), Y(-2.5)), (X(0.44), Y(0)),
          (X(0.54), Y(0))]
    for i in range(1, 19):              # T wave 0.18 s, 3 mm
        t = 0.54 + i * 0.01
        p.append((X(t), Y(3.0 * math.sin(math.pi * i / 18) ** 1.3)))
    p += [(X(1.60), Y(0))]
    g.polyline(p, sw=1.8)
    # wave letters
    g.text(X(0.25), Y(1.5) - 5, "P", 10, bold=True, anchor="middle", halo=True)
    g.text(X(0.40), Y(9) - 5, "R", 10, bold=True, anchor="middle", halo=True)
    g.text(X(0.365), Y(-1) + 12, "Q", 10, bold=True, anchor="end", halo=True)
    g.text(X(0.43), Y(-2.5) + 12, "S", 10, bold=True, anchor="start", halo=True)
    g.text(X(0.63), Y(3) - 5, "T", 10, bold=True, anchor="middle", halo=True)
    # interval brackets below the grid
    def bracket(t1, t2, y, label):
        g.line(X(t1), y - 5, X(t1), y + 3, sw=0.8)
        g.line(X(t2), y - 5, X(t2), y + 3, sw=0.8)
        g.arrow(X(t1), y, X(t2), y, sw=0.9, head=4, both=True)
        g.text(X(t2) + 6, y + 3, label, BODY)
    by = gy + gh + 14
    bracket(0.20, 0.36, by, "PR interval: normal 0.12–0.20 s (3–5 small boxes)")
    bracket(0.36, 0.44, by + 16, "QRS complex: normal under 0.12 s (under 3 small boxes)")
    bracket(0.44, 0.54, by + 32, "ST segment: end of QRS to start of T; normally level with the baseline")
    bracket(0.36, 0.72, by + 48, "QT interval: generally under 0.40–0.44 s*")
    # scale key on the right side of the grid
    kx = X(0.96)
    g.text(kx, Y(9.4), "EKG paper at 25 mm/s:", BODY, bold=True, halo=True)
    g.text(kx, Y(8.2), "1 small box = 0.04 s", BODY, halo=True)
    g.text(kx, Y(7.0), "1 large box (5 small) = 0.20 s", BODY, halo=True)
    g.text(kx, Y(5.8), "Height: 10 small boxes = 1 mV", BODY, halo=True)
    g.text(234, 248, "*QT varies with heart rate and sex. Ranges are typical adult values; the drawn complex is schematic.",
           SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F10  Revenue cycle (Ch14)
# ============================================================================
def f10():
    g = Fig("f10-revenue-cycle.svg", 186,
            "Figure F10: the revenue cycle of a medical office, from scheduling to collections.")
    g.note("Sources: healthcaregov_glossary_claim.txt l.4; healthcaregov_glossary_appeal.txt l.4-6; "
           "healthcaregov_glossary_preauthorization.txt l.4; hhs_hipaa_privacy_rule_summary.txt l.73, l.210; "
           "cms_hcpcs_overview.txt l.4-6; healthcaregov_glossary_deductible/co_payment/co_insurance l.4 "
           "(sme/figures.md rows 57-63).")
    steps = [
        ("Scheduling", "Collect demographic and insurance information."),
        ("Check-in and eligibility", "Verify coverage; check whether preauthorization or a referral is needed."),
        ("Visit and documentation", "The provider documents the services given."),
        ("Coding", "Diagnosis codes (ICD-10-CM) and procedure codes (CPT® and HCPCS)."),
        ("Claim", "A request for payment sent to the patient's health plan."),
        ("Payer decision", "The plan processes (adjudicates) the claim: pays, or denies all or part."),
        ("Posting and patient billing", "Post payments; bill the patient's share (deductible, copay, coinsurance)."),
        ("Follow-up", "Work unpaid balances; correct or appeal denied claims."),
    ]
    bw, bh, gap = 103, 70, 16
    xs = [6 + i * (bw + gap) for i in range(4)]
    ys = [6, 6 + bh + 34]
    pos = [(xs[i], ys[0]) for i in range(4)] + [(xs[3 - i], ys[1]) for i in range(4)]
    for n, ((x, y), (head, body)) in enumerate(zip(pos, steps), 1):
        g.rect(x, y, bw, bh, fill=WHITE, sw=1.0, rx=3)
        g.badge(x + 10, y + 10, n)
        lines = wrap(head, BODY, bw - 26, True)
        yy = y + 13 - (len(lines) - 1) * 4.5
        for ln in lines:
            g.text(x + 20, yy, ln, BODY, bold=True)
            yy += BODY * LH
        g.para(x + 5, max(yy + 2, y + 30), body, bw - 10, size=SMALL)
    for i in range(3):
        g.arrow(xs[i] + bw + 1, ys[0] + bh / 2, xs[i + 1] - 1, ys[0] + bh / 2, sw=1.5, head=5)
        g.arrow(xs[3 - i] - 1, ys[1] + bh / 2, xs[2 - i] + bw + 1, ys[1] + bh / 2, sw=1.5, head=5)
    g.arrow(xs[3] + bw / 2, ys[0] + bh + 1, xs[3] + bw / 2, ys[1] - 1, sw=1.5, head=5)
    g.arrow(xs[0] + bw / 2, ys[1] - 1, xs[0] + bw / 2, ys[0] + bh + 1, sw=1.5, head=5)
    g.text(234, ys[0] + bh + 21, "The cycle repeats with each visit; follow-up feeds back into scheduling "
           "and billing.", SMALL, italic=True, anchor="middle")
    g.save()


FIGURES = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10]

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
