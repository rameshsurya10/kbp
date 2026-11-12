#!/usr/bin/env python3
"""Draw the CRCST Book 1 figures F1-F11 as original black-and-white SVG line art.

The Fig helper API is ported unchanged from CCMA Book 1 (itself from SIE
Book 1); the figure functions F1-F11 are new (PLAN.md section 4). Nothing is
copied from HSPA, AAMI or vendor art. Every SVG has a viewBox 468 units wide and is placed at 6.5 in (468 / 72), so a font size of N
in this file prints at N pt. The floor is 7 pt (MIN_PT); this script refuses to
write a label below it, a label that leaves the canvas, or two labels whose
boxes overlap. Meaning is never carried by tone alone: every fill or hatch is
also named in text.

The facts printed in the figures are logged, with their primary sources
(tools/refcache/, file and line), in figures/SOURCES.md and as an XML comment
at the top of each SVG. A value no cached primary source supports is left off the figure (F9 cycle phases and F11 clearances
carry no number that is not sourced). Equipment and instruments (F5, F8) are
schematic, drawn from scratch, and not to scale.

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
               f'<!-- {self.desc} Original illustration by the author (CRCST Book 1, figures/build_svgs.py). -->'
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
# F1  One-way workflow floor plan (Ch2)
# ============================================================================
def f01():
    g = Fig("f01-one-way-workflow.svg", 236,
            "Figure F1: one-way workflow through a sterile processing department, dirty to clean to sterile.")
    g.note("Zones and the physical barrier: cdc_ds_sterilizing_practices.txt l.32 (at least three areas; "
           "physical barriers separate decontamination). Air-movement relationships: cdc_env_appendix_b_air.txt "
           "l.1153-1220 (central medical and surgical supply: soiled or decontamination room In, clean workroom "
           "Out, sterile storage Out). No air-change, temperature or humidity values are printed.")
    g.text(234, 13, "Items move one way: dirty to clean to sterile, never backward", 9.5, bold=True,
           anchor="middle")
    top, bot = 38, 168
    rooms = [  # x0, x1, name, pressure lines, air direction (+1 in, -1 out, 0 none)
        (22, 118, "Soiled receiving and decontamination", "Negative pressure:\nair flows in", 1),
        (126, 208, "Prep and packaging", "Positive pressure:\nair flows out", -1),
        (208, 290, "Sterilization", "", 0),
        (290, 372, "Sterile storage", "Positive pressure:\nair flows out\nLimited access", -1),
        (372, 446, "Distribution", "", 0),
    ]
    # outer walls
    g.rect(22, top, 424, bot - top, fill=WHITE, sw=1.6)
    g.rect(22, top, 96, bot - top, fill=FAINT, sw=1.6)
    # physical barrier between decontamination and the clean side (solid, hatched)
    g.hatch_rect(118, top, 8, bot - top, pattern="hatch", sw=1.0)
    # interior partitions (thin)
    for x in (208, 290, 372):
        g.line(x, top, x, bot, sw=1.0)
    door_y = 128
    # doorways / pass-throughs: white gaps in the walls at the flow line
    for x0, x1 in ((118, 126), (206, 210), (288, 292), (370, 374)):
        g.rect(x0, door_y - 9, x1 - x0, 18, fill=WHITE, stroke="none", sw=0)
    for x0, x1, name, press, air in rooms:
        cx = (x0 + x1) / 2
        yy = g.para(cx, top + 15, name, x1 - x0 - 8, size=HEAD, bold=True, anchor="middle")
        if press:
            for ln in press.split("\n"):
                g.text(cx, yy + 2, ln, BODY, anchor="middle", italic=(ln == "Limited access"))
                yy += BODY * LH
        if air:  # small air arrow through the top wall
            ax = x1 - 12
            if air > 0:
                g.arrow(ax, top - 18, ax, top - 1, sw=1.0, head=4.5)
            else:
                g.arrow(ax, top - 1, ax, top - 18, sw=1.0, head=4.5)
    # the item flow line
    xs = [8, 70, 166, 249, 331, 409, 462]
    for a, b in zip(xs, xs[1:]):
        g.arrow(a, door_y, b, door_y, sw=2.2, head=7)
    g.text(70, door_y + 20, "Used items arrive", SMALL, anchor="middle")
    g.text(70, door_y + 29.5, "in closed carts", SMALL, anchor="middle")
    g.text(409, door_y + 20, "Sterile items", SMALL, anchor="middle")
    g.text(409, door_y + 29.5, "go to users", SMALL, anchor="middle")
    # zone brackets
    yb = bot + 10
    g.line(22, yb, 117, yb, sw=1.0)
    g.line(22, yb - 4, 22, yb, sw=1.0)
    g.line(117, yb - 4, 117, yb, sw=1.0)
    g.text(70, yb + 11, "Dirty side", HEAD, bold=True, anchor="middle")
    g.line(127, yb, 446, yb, sw=1.0)
    g.line(127, yb - 4, 127, yb, sw=1.0)
    g.line(446, yb - 4, 446, yb, sw=1.0)
    g.text(286, yb + 11, "Clean side (clean, then sterile)", HEAD, bold=True, anchor="middle")
    g.text(122, yb + 30, "Hatched wall = physical barrier between decontamination and the clean side",
           BODY, anchor="start")
    g.line(122, bot, 122, yb + 21, sw=0.5, stroke=DARK)
    g.text(234, 228, "Thick arrow = path of items. Small arrows through the top wall = direction of "
           "air movement. Schematic, not to scale.", SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F2  Chain of infection with sterile processing breaks (Ch4)
# ============================================================================
def f02():
    g = Fig("f02-chain-of-infection.svg", 318,
            "Figure F2: the six links of the chain of infection, each with a sterile processing way to break it.")
    g.note("Link names and order: cdc_chain_of_infection.txt l.10-20. Vaccination lowers host susceptibility: "
           "cdc_chain_of_infection.txt (Host). PPE guards portals of entry: cdc_chain_of_infection.txt "
           "(mask and gloves example). Break examples follow the Ch4 teaching. No numbers.")
    links = [
        ("1. Infectious agent", "Cleaning, then disinfection or sterilization, destroys the agent."),
        ("2. Reservoir", "Drying items and disinfecting surfaces remove places where microbes live."),
        ("3. Portal of exit", "Closed transport containers keep contamination inside."),
        ("4. Mode of transmission", "Hand hygiene and one-way workflow block spread by hands and fomites."),
        ("5. Portal of entry", "PPE and covered cuts guard your eyes, nose, mouth and skin."),
        ("6. Susceptible host", "Hepatitis B vaccination lowers the worker's susceptibility."),
    ]
    bw, bh = 148, 66
    centers = [(234, 40), (384, 116), (384, 206), (234, 280), (84, 206), (84, 116)]
    boxes = []
    for (cx, cy), (head, body) in zip(centers, links):
        x, y = cx - bw / 2, cy - bh / 2
        g.rect(x, y, bw, bh, fill=WHITE, sw=1.0, rx=4)
        g.rect(x, y, bw, 16, fill=PALE, sw=1.0, rx=4)
        g.text(cx, y + 11.5, head, HEAD, bold=True, anchor="middle")
        g.para(x + 6, y + 28, "Break it: " + body, bw - 12, size=BODY)
        boxes.append((x, y, x + bw, y + bh))
    # clockwise arrows between the links
    g.arrow(boxes[0][2] + 2, 40, 384, boxes[1][1] - 2, sw=1.6)
    g.arrow(384, boxes[1][3] + 2, 384, boxes[2][1] - 2, sw=1.6)
    g.arrow(384, boxes[2][3] + 2, boxes[3][2] + 2, 280, sw=1.6)
    g.arrow(boxes[3][0] - 2, 280, 84, boxes[4][3] + 2, sw=1.6)
    g.arrow(84, boxes[4][1] - 2, 84, boxes[5][3] + 2, sw=1.6)
    g.arrow(84, boxes[5][1] - 2, boxes[0][0] - 2, 40, sw=1.6)
    g.text(234, 148, "The chain of infection", 11, bold=True, anchor="middle")
    g.para(234, 166, "Infection spreads only when all six links connect. Break any one link and "
           "the chain is broken.", 140, size=BODY, anchor="middle")
    g.text(234, 214, "Arrows show the order of the links.", SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F3  The cleaning sequence (Ch5)
# ============================================================================
def f03():
    g = Fig("f03-cleaning-sequence.svg", 196,
            "Figure F3: the reprocessing sequence from point of use to inspection.")
    g.note("Sources: fda_reprocessing_how.txt (three steps); fda_reprocessing_guidance_pdf.txt (A. Overview, "
           "B. Point-of-Use, C. Disassembly); cdc_ds_cleaning.txt (Cleaning, paras 1, 2 and 5); "
           "osha_29cfr1910_1030.txt ((d)(2)(viii), (d)(2)(xi)); va_vha_directive_1116.txt (4.b.(3) magnifying "
           "lights). No numbers.")
    steps = [
        ("Point-of-use care", "Keep soil moist; remove gross soil right after use."),
        ("Transport", "Closed, labeled containers to decontamination."),
        ("Sort and disassemble", "Open hinges, take items apart, do not stack."),
        ("Manual cleaning", "Friction and fluidics, kept under the water line."),
        ("Mechanical cleaning", "Ultrasonic cleaner or washer-disinfector."),
        ("Inspect", "Visibly clean, checked with magnification."),
    ]
    bw, bh, gap, x0 = 136, 64, 22, 7
    rows = [12, 116]
    pos = []
    for i, (head, body) in enumerate(steps):
        r, c = divmod(i, 3)
        x, y = x0 + c * (bw + gap), rows[r]
        pos.append((x, y))
        g.rect(x, y, bw, bh, fill=WHITE if i < 5 else FAINT, sw=1.1)
        g.badge(x + 12, y + 12, i + 1)
        g.text(x + 24, y + 15, head, HEAD, bold=True)
        g.para(x + 8, y + 34, body, bw - 16, size=BODY)
    for i in (0, 1, 3, 4):
        x, y = pos[i]
        g.arrow(x + bw + 2, y + bh / 2, x + bw + gap - 2, y + bh / 2, sw=1.6)
    # row 1 end to row 2 start
    x3, y3 = pos[2]
    x4, y4 = pos[3]
    g.polyline([(x3 + bw / 2, y3 + bh + 2), (x3 + bw / 2, y3 + bh + 20), (x4 + bw / 2, y3 + bh + 20)], sw=1.6)
    g.arrow(x4 + bw / 2, y3 + bh + 20, x4 + bw / 2, y4 - 2, sw=1.6)
    g.text(234, y3 + bh + 15, "continues", SMALL, italic=True, anchor="middle", halo=True)
    g.text(234, 192, "Each stage hands the next one an item it can actually process.", SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F4  Spaulding classification (Ch6)
# ============================================================================
def f04():
    g = Fig("f04-spaulding.svg", 214,
            "Figure F4: the Spaulding classification, with the minimum process and examples for each class.")
    g.note("Every label: cdc_ds_rational_approach_spaulding.txt (Critical, Semicritical, Noncritical Items) and "
           "cdc_ds_methods_table1.txt (Methods of sterilization and disinfection). No numbers.")
    lw, cw, x0, y0 = 72, 128, 6, 8
    cols = [
        ("Critical", "Enters sterile tissue or the vascular system", "Sterilization",
         "Surgical instruments, implants, cardiac and urinary catheters"),
        ("Semicritical", "Touches mucous membranes or nonintact skin", "High-level disinfection at minimum",
         "Respiratory therapy and anesthesia equipment, laryngoscope blades, some endoscopes"),
        ("Noncritical", "Touches intact skin only", "Low-level disinfection",
         "Bedpans, blood pressure cuffs, crutches, bed rails"),
    ]
    rows = [("Contact", 34), ("Minimum process", 34), ("Examples", 58)]
    hh = 22
    # header row
    g.rect(x0, y0, lw, hh, fill=WHITE, sw=1.0)
    g.text(x0 + 5, y0 + 15, "Class", HEAD, bold=True)
    for j, c in enumerate(cols):
        x = x0 + lw + j * cw
        g.rect(x, y0, cw, hh, fill=PALE if j == 0 else FAINT if j == 1 else WHITE, sw=1.0)
        g.text(x + cw / 2, y0 + 15, c[0], 10, bold=True, anchor="middle")
    y = y0 + hh
    for i, (rname, rh) in enumerate(rows):
        g.rect(x0, y, lw, rh, fill=WHITE, sw=1.0)
        g.para(x0 + 5, y + 13, rname, lw - 10, size=BODY, bold=True)
        for j, c in enumerate(cols):
            x = x0 + lw + j * cw
            g.rect(x, y, cw, rh, fill=WHITE, sw=1.0)
            txt = c[i + 1]
            bold = (i == 1)
            lines = wrap(txt, BODY, cw - 12, bold)
            yy = y + rh / 2 - (len(lines) - 1) * BODY * LH / 2 + 0.35 * BODY
            for ln in lines:
                g.text(x + cw / 2, yy, ln, BODY, bold=bold, anchor="middle")
                yy += BODY * LH
        y += rh
    # risk arrow
    ya = y + 16
    g.arrow(x0 + lw + 6, ya, x0 + lw + 3 * cw - 6, ya, sw=1.4)
    g.text(x0 + lw + 6, ya + 13, "Higher risk of infection if the item is contaminated", SMALL, italic=True)
    g.text(x0 + lw + 3 * cw - 6, ya + 13, "Lower risk", SMALL, italic=True, anchor="end")
    g.text(234, 208, "Follow the device's instructions for use; an item may need more than the minimum.",
           SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F5  Ring-handled instrument anatomy (Ch7)
# ============================================================================
def f05():
    g = Fig("f05-instrument-anatomy.svg", 196,
            "Figure F5: parts of a ring-handled instrument (hemostat style), closed, side view.")
    g.note("Part names follow the Ch7 teaching (finger rings, shanks, ratchet, box lock, jaws, serrations, tips). "
           "Schematic, drawn from scratch, not to scale; no dimensions.")
    cy = 100
    # finger rings
    for ry in (cy - 34, cy + 34):
        g.circle(52, ry, 21, fill=PALE, stroke=INK, sw=1.2)
        g.circle(52, ry, 14, fill=WHITE, stroke=INK, sw=1.0)
    # shanks (two bars converging on the box lock)
    g.poly([(70, cy - 44), (290, cy - 7), (290, cy - 2), (68, cy - 28)], fill=PALE, stroke=INK, sw=1.0)
    g.poly([(70, cy + 44), (290, cy + 7), (290, cy + 2), (68, cy + 28)], fill=PALE, stroke=INK, sw=1.0)
    # ratchet: two short arms meeting near the rings, with interlocking teeth
    g.poly([(96, cy - 32), (104, cy - 31), (106, cy - 2), (96, cy - 2)], fill=PALE, stroke=INK, sw=0.9)
    g.poly([(96, cy + 32), (104, cy + 31), (106, cy + 2), (96, cy + 2)], fill=PALE, stroke=INK, sw=0.9)
    teeth = [(92, cy)]
    for k in range(5):
        teeth += [(94 + k * 3.4, cy - 3), (95.7 + k * 3.4, cy + 3)]
    g.polyline(teeth + [(112, cy)], sw=0.8)
    # box lock
    g.rect(288, cy - 11, 26, 22, fill=WHITE, sw=1.2)
    g.rect(293, cy - 7, 16, 14, fill=PALE, sw=0.8)
    g.circle(301, cy, 2.5, fill=INK, stroke=INK)
    # jaws, tapering to the tips
    g.poly([(314, cy - 8), (438, cy - 3), (440, cy), (438, cy + 3), (314, cy + 8)], fill=WHITE, stroke=INK, sw=1.1)
    g.line(314, cy, 440, cy, sw=0.6)
    for k in range(20):
        x = 320 + k * 6
        h = 7 - (x - 314) / 126 * 4
        g.line(x, cy - h + 1, x + 2, cy + h - 1, sw=0.5)
    # labels
    label(g, 40, cy - 53, "Finger rings", 8, 22, anchor="start", bold=True)
    g.text(206, cy + 3, "Shanks", BODY, bold=True, anchor="middle")
    for yy, ty in ((cy - 22, cy - 6), (cy + 22, cy + 5)):
        g.line(206, ty, 206, yy, sw=0.5, stroke=DARK)
        g.circle(206, yy, 1.2, fill=INK, stroke=INK, sw=0.3)
    label(g, 104, cy + 18, "Ratchet (locks the jaws closed)", 116, 178, anchor="start", bold=True)
    label(g, 301, cy - 11, "Box lock (the joint)", 301, 40, anchor="middle", bold=True)
    label(g, 372, cy + 6, "Jaws", 372, 150, anchor="middle", bold=True)
    label(g, 360, cy - 6, "Serrations (grooves that grip)", 344, 62, anchor="start", bold=True)
    label(g, 440, cy, "Tips", 440, 130, anchor="middle", bold=True)
    g.text(452, 192, "Schematic, not to scale.", SMALL, italic=True, anchor="end")
    g.save()


# ============================================================================
# F6  Envelope fold and square fold (Ch8)
# ============================================================================
def _tray(g, cx, cy):
    g.rect(cx - 10, cy - 6, 20, 12, fill=WHITE, sw=0.9)
    g.line(cx - 7, cy - 2, cx + 7, cy - 2, sw=0.4, stroke=DARK)
    g.line(cx - 7, cy + 2, cx + 7, cy + 2, sw=0.4, stroke=DARK)


def _envelope(g, cx, cy, step):
    s = 25
    g.poly([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)], fill=WHITE, stroke=INK, sw=0.9)
    _tray(g, cx, cy)
    flaps = {
        2: [[(cx - 13, cy + 12), (cx + 13, cy + 12), (cx, cy - 6)]],
        3: [[(cx - 12, cy - 13), (cx - 12, cy + 13), (cx + 5, cy)], [(cx + 12, cy - 13), (cx + 12, cy + 13), (cx - 5, cy)]],
        4: [[(cx - 13, cy - 12), (cx + 13, cy - 12), (cx, cy + 10)]],
    }
    done = []
    for k in range(2, step + 1):
        done += [(k, fl) for fl in flaps[k]]
    for k, fl in done:
        g.poly(fl, fill=PALE if k < step else "url(#hatchlight)", stroke=INK, sw=0.8)
    if step == 2:
        g.arrow(cx, cy + s - 3, cx, cy - 1, sw=1.0, head=4)
    elif step == 3:
        g.arrow(cx - s + 3, cy, cx - 6, cy, sw=1.0, head=4)
        g.arrow(cx + s - 3, cy, cx + 6, cy, sw=1.0, head=4)
    elif step == 4:
        g.arrow(cx, cy - s + 3, cx, cy + 4, sw=1.0, head=4)
        g.rect(cx - 3, cy + 10, 6, 5, fill=WHITE, sw=0.8)   # turned-back tab


def _square(g, cx, cy, step):
    s = 23
    g.rect(cx - s, cy - s, 2 * s, 2 * s, fill=WHITE, sw=0.9)
    _tray(g, cx, cy)
    flaps = {2: (cx - s, cy - 4, 2 * s, 14), 3: (cx - s, cy - 10, 2 * s, 12),
             4: (cx - s, cy - 10, 12, 24)}
    for k in range(2, step + 1):
        x, y, w, h = flaps[k]
        g.rect(x, y, w, h, fill=PALE if k < step else "url(#hatchlight)", sw=0.8)
        if k == 4:
            g.rect(cx + s - 12, cy - 10, 12, 24, fill="url(#hatchlight)", sw=0.8)
    if step == 2:
        g.arrow(cx, cy + s - 3, cx, cy + 1, sw=1.0, head=4)
    elif step == 3:
        g.arrow(cx, cy - s + 3, cx, cy - 1, sw=1.0, head=4)
    elif step == 4:
        g.arrow(cx - s + 2, cy + 18, cx - s + 12, cy + 18, sw=1.0, head=4)
        g.arrow(cx + s - 2, cy + 18, cx + s - 12, cy + 18, sw=1.0, head=4)


def f06():
    g = Fig("f06-wrapping-folds.svg", 328,
            "Figure F6: the envelope fold and the square fold for flat wrapping, step by step.")
    g.note("Procedure note: cdc_ds_sterilizing_practices.txt (Packaging: written and illustrated procedures). "
           "Fold steps follow the Ch8 teaching; no cached source gives fold steps. No numbers or dimensions.")
    panels = [
        ("Envelope fold", _envelope, [
            "Place the tray diagonally on the wrap, with one corner pointing toward you.",
            "Fold the near corner up over the tray.",
            "Fold in the left corner, then the right corner.",
            "Fold the far corner over to close the package, leaving a turned-back tab.",
        ]),
        ("Square fold", _square, [
            "Place the tray parallel to the edges of the wrap.",
            "Fold the near edge up over the tray.",
            "Fold the far edge down over the tray.",
            "Fold in the two sides to close the package.",
        ]),
    ]
    pw, top, rh = 226, 30, 64
    for p, (title, draw, steps) in enumerate(panels):
        x0 = 6 + p * (pw + 4)
        g.rect(x0, 6, pw, top + 4 * rh + 4, fill=WHITE, sw=1.0)
        g.rect(x0, 6, pw, 20, fill=PALE, sw=1.0)
        g.text(x0 + pw / 2, 20, title, 10, bold=True, anchor="middle")
        for i, st in enumerate(steps):
            y = top + i * rh
            if i:
                g.line(x0 + 6, y, x0 + pw - 6, y, sw=0.4, stroke=MID, dash="2 2")
            draw(g, x0 + 44, y + rh / 2, i + 1)
            g.badge(x0 + 12, y + 12, i + 1, r=7)
            g.para(x0 + 80, y + 20, st, pw - 88, size=BODY)
    g.text(234, 308, "Gray = flap already folded; hatched = the fold made in this step; "
           "arrow = direction of the fold.", SMALL, italic=True, anchor="middle")
    g.text(234, 322, "Follow your department's written and illustrated procedure.", 9, bold=True,
           anchor="middle")
    g.save()


# ============================================================================
# F7  Indicator roles (Ch8)
# ============================================================================
def f07():
    g = Fig("f07-indicator-types.svg", 196,
            "Figure F7: where each sterilization indicator is used and what it can and cannot show.")
    g.note("Sources: cdc_ds_sterilizing_practices.txt l.134-140 (chemical indicators do not replace biological "
           "indicators; only a biological indicator of resistant spores measures microbial killing power; "
           "internal and external indicators; Bowie-Dick test daily in an empty dynamic-air-removal sterilizer) and "
           "cdc_ds_summary_recommendations.txt 16.b. No ISO class numbers and no color meanings are shown.")
    cards = [
        ("External chemical indicator", "Where: on the outside of each package.",
         "Shows: the package went through a sterilization cycle. It does not prove the contents are sterile."),
        ("Internal chemical indicator", "Where: inside each package.",
         "Shows: the sterilant reached the inside of the package (penetration)."),
        ("Biological indicator", "What: resistant bacterial spores.",
         "Shows: whether the process killed microbes. It is the only monitor that measures microbial kill."),
        ("Air-removal (Bowie-Dick) test", "Where: an empty dynamic-air-removal (prevacuum) sterilizer, daily.",
         "Shows: the sterilizer removed air from the chamber."),
    ]
    bw, bh = 224, 74
    for i, (head, where, shows) in enumerate(cards):
        r, c = divmod(i, 2)
        x, y = 6 + c * (bw + 8), 6 + r * (bh + 8)
        g.rect(x, y, bw, bh, fill=WHITE, sw=1.1)
        g.rect(x, y, bw, 18, fill=PALE, sw=1.1)
        g.text(x + 8, y + 13, head, HEAD + 0.5, bold=True)
        yy = g.para(x + 8, y + 32, where, bw - 16, size=BODY)
        g.para(x + 8, yy + 3, shows, bw - 16, size=BODY)
    g.text(234, 178, "Chemical indicators are used with biological indicators, not in place of them.",
           BODY, bold=True, anchor="middle")
    g.text(234, 191, "Chemical indicators are classified under ISO 11140-1 (named only; classes not shown).",
           SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F8  Jacketed steam sterilizer cutaway (Ch9)
# ============================================================================
def f08():
    g = Fig("f08-steam-sterilizer.svg", 274,
            "Figure F8: cutaway of a jacketed steam sterilizer, side view, with its main parts named.")
    g.note("Sources: cdc_reach_autoclave_job_aid.txt Steps 4-10 (jacket and chamber pressure gauges, door gasket, "
           "drain screen and drain); cdc_ds_steam_sterilization.txt (air leaves through the drain; vacuum pump or "
           "ejector); cdc_ds_glossary.txt (Mechanical indicator: recording of cycle). No thermostatic trap drawn "
           "(no cached tier-1 source describes it). Schematic, not to scale; no numbers.")
    jx0, jx1, jy0, jy1 = 120, 330, 64, 182          # jacket outer wall
    cx0, cx1, cy0, cy1 = 132, 318, 76, 170          # chamber
    g.hatch_rect(jx0, jy0, jx1 - jx0, jy1 - jy0, pattern="hatchlight", sw=1.4)
    g.rect(cx0, cy0, cx1 - cx0, cy1 - cy0, fill=WHITE, sw=1.4)
    # door (left) and gasket
    g.rect(104, 56, 12, 134, fill=DARK, sw=1.0)
    g.rect(116, jy0 + 2, 4, jy1 - jy0 - 4, fill=INK, stroke=INK, sw=0.5)
    # load cart with packs
    g.rect(150, 96, 128, 3, fill=INK, sw=0.5)
    g.rect(150, 130, 128, 3, fill=INK, sw=0.5)
    g.line(152, 96, 152, 160, sw=1.0)
    g.line(276, 96, 276, 160, sw=1.0)
    g.circle(160, 164, 4, fill=WHITE, sw=0.9)
    g.circle(268, 164, 4, fill=WHITE, sw=0.9)
    for x in (158, 194, 230):
        g.rect(x, 82, 30, 14, fill=PALE, sw=0.7)
        g.rect(x, 116, 30, 14, fill=PALE, sw=0.7)
    g.text(214, 152, "Load cart", BODY, bold=True, anchor="middle")
    g.text(297, 92, "Chamber", BODY, bold=True, anchor="middle")
    # drain in the chamber floor, with screen, through the jacket, to the pump line
    dx = 304
    g.rect(dx - 7, cy1 - 1, 14, 3, fill=WHITE, stroke=INK, sw=0.6, dash="1.5 1")
    g.rect(dx - 3, cy1 + 2, 6, jy1 - cy1 - 2, fill=WHITE, sw=0.8)
    g.polyline([(dx - 3, jy1), (dx - 3, 242), (380, 242)], sw=1.0)
    g.polyline([(dx + 3, jy1), (dx + 3, 236), (380, 236)], sw=1.0)
    g.arrow(dx, cy1 - 22, dx, 228, sw=1.4, head=5.5)
    g.text(312, 202, "Air leaves through the drain", BODY, bold=True)
    # vacuum pump or ejector on the drain line
    g.rect(380, 224, 82, 30, fill=FAINT, sw=1.0)
    g.para(421, 236, "Vacuum pump or ejector", 76, size=BODY, bold=True, anchor="middle")
    g.text(421, 266, "(prevacuum models)", SMALL, italic=True, anchor="middle")
    # gauges on top
    for gx, gy, conn in ((176, 30, jy0 + 6), (256, 30, cy0 + 2)):
        g.line(gx, gy + 11, gx, conn, sw=1.0)
        g.circle(gx, gy, 11, fill=WHITE, sw=1.1)
        g.line(gx, gy, gx + 6, gy - 5, sw=1.0)
        g.circle(gx, gy, 1.5, fill=INK, stroke=INK)
    # control panel with recording printer
    g.rect(352, 58, 102, 98, fill=WHITE, sw=1.1)
    g.rect(362, 66, 82, 20, fill=PALE, sw=0.8)
    g.rect(372, 118, 62, 10, fill=FAINT, sw=0.8)
    g.polyline([(380, 128), (380, 146), (426, 146), (426, 128)], sw=0.8)
    for yy in (134, 139):
        g.line(385, yy, 421, yy, sw=0.4, stroke=DARK)
    g.text(403, 100, "Control panel", HEAD, bold=True, anchor="middle")
    g.text(403, 112, "Recording printer", BODY, anchor="middle")
    # labels
    g.text(176, 13, "Jacket pressure gauge", BODY, bold=True, anchor="middle")
    g.text(276, 13, "Chamber pressure gauge", BODY, bold=True, anchor="middle")
    g.line(266, 16, 260, 20, sw=0.5, stroke=DARK)
    label(g, 106, 66, "Door", 10, 52, anchor="start", bold=True)
    label(g, 118, 128, "Door gasket", 10, 128, anchor="start", bold=True)
    label(g, 150, 178, "Jacket (surrounds the chamber)", 60, 206, anchor="start", bold=True)
    label(g, 300, 171, "Drain screen", 250, 196, anchor="end", bold=True)
    label(g, dx - 3, 232, "Drain", 290, 236, anchor="end", bold=True)
    g.text(10, 268, "Schematic, not to scale.", SMALL, italic=True)
    g.save()


# ============================================================================
# F9  Dynamic-air-removal (prevacuum) cycle phases (Ch9)
# ============================================================================
def f09():
    g = Fig("f09-cycle-phases.svg", 236,
            "Figure F9: chamber pressure over time in a dynamic-air-removal (prevacuum) steam cycle.")
    g.note("Sources: cdc_ds_glossary.txt (Sterilizer, prevacuum type: pressure and vacuum excursions remove air; "
           "Exposure time; a further vacuum at the end for accelerated drying); cdc_reach_autoclave_job_aid.txt "
           "(Step 19: chamber gauge returns to zero). Schematic: no numbers on the axes or bands.")
    px0, px1, py0, py1 = 70, 458, 40, 168
    atm = 128
    bands = [(px0, 214, "Conditioning", "Vacuum and steam pulses remove air from the chamber and load"),
             (214, 316, "Exposure", "Plateau held at the set temperature for the exposure time"),
             (316, 380, "Exhaust", "Steam released; pressure falls back to atmospheric"),
             (380, px1, "Drying", "A further vacuum helps the load dry")]
    for i, (a, b, name, desc) in enumerate(bands):
        g.rect(a, py0, b - a, py1 - py0, fill=FAINT if i % 2 == 0 else WHITE, stroke="none", sw=0)
        g.text((a + b) / 2, py0 - 8, name, HEAD, bold=True, anchor="middle")
        g.para((a + b) / 2, py1 + 14, desc, b - a - 8, size=SMALL, anchor="middle")
        if i:
            g.line(a, py0 - 2, a, py1, sw=0.6, stroke=DARK, dash="3 2")
    # axes
    g.arrow(px0, py1, px0, py0 - 4, sw=1.0, head=5)
    g.arrow(px0, py1, px1 + 6, py1, sw=1.0, head=5)
    g.text(18, (py0 + py1) / 2, "Chamber pressure", BODY, bold=True, anchor="middle", rotate=-90)
    g.text(px1, py1 + 54, "Time", BODY, bold=True, anchor="end")
    # atmospheric reference
    g.line(px0, atm, px1, atm, sw=0.7, stroke=DARK, dash="4 3")
    g.text(px0 - 4, atm + 3, "Atmospheric", SMALL, anchor="end")
    g.text(px0 - 4, py0 + 22, "Above", SMALL, anchor="end")
    g.text(px0 - 4, py1 - 8, "Below", SMALL, anchor="end")
    lo, hi, top = 160, 100, 64
    curve = [(px0, atm), (84, lo), (96, lo), (116, hi), (126, hi), (140, lo), (150, lo), (168, hi),
             (178, hi), (190, lo), (198, lo), (214, top), (316, top), (360, atm), (380, atm), (396, lo),
             (436, lo), (452, atm)]
    g.polyline(curve, sw=2.0)
    g.text(265, top - 6, "Exposure plateau", SMALL, italic=True, anchor="middle")
    g.text(143, 92, "Pulses", SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F10  Monitoring and release decision flow (Ch11)
# ============================================================================
def f10():
    g = Fig("f10-monitoring-release.svg", 210,
            "Figure F10: reading the monitoring results in order, from physical monitors to the release decision.")
    g.note("Sources: cdc_ds_summary_recommendations.txt 16.b, 16.c (mechanical and chemical indicators; do not use "
           "items if they suggest inadequate processing) and 16.g (implant loads quarantined until the BI is "
           "negative); cdc_ds_sterilizing_practices.txt (Monitoring: external and internal indicators); "
           "cdc_ds_glossary.txt (Control, positive); cdc_ds_positive_bi_management.txt Table 12 (take the "
           "sterilizer out of service, notify the supervisor and infection control, recall). No temperatures, "
           "times or frequencies printed.")
    stages = [
        ("1. Physical monitors", "Printout: cycle type, time, temperature and pressure are all met."),
        ("2. Chemical indicators", "External: the package was exposed. Internal: the sterilant reached the item."),
        ("3. Biological indicator", "Test BI negative and the same-lot control BI positive = acceptable."),
        ("4. Release decision", "Routine load: release per policy. Implant load: quarantine until the BI is negative."),
    ]
    bw, bh, gap, x0, y0 = 100, 80, 20, 6, 8
    for i, (head, body) in enumerate(stages):
        x = x0 + i * (bw + gap)
        g.rect(x, y0, bw, bh, fill=FAINT if i == 3 else WHITE, sw=1.2 if i == 3 else 1.0)
        yy = g.para(x + 6, y0 + 14, head, bw - 12, size=HEAD, bold=True)
        g.para(x + 6, yy + 3, body, bw - 12, size=BODY)
        if i < 3:
            g.arrow(x + bw + 1, y0 + bh / 2, x + bw + gap - 1, y0 + bh / 2, sw=1.6)
            g.text(x + bw + gap / 2, y0 + bh / 2 - 6, "Met", SMALL, bold=True, anchor="middle")
            g.arrow(x + bw / 2, y0 + bh + 1, x + bw / 2, 136, sw=1.2, dash="4 2")
            g.text(x + bw / 2 + 4, y0 + bh + 22, "Not met", SMALL, bold=True)
    fy = 138
    g.rect(x0, fy, 3 * bw + 2 * gap, 58, fill=WHITE, sw=1.4, dash="5 2")
    g.text(x0 + 8, fy + 14, "Failure path", HEAD, bold=True)
    yy = g.para(x0 + 8, fy + 27, "Any result not met: do not use the items; report it as your policy directs.",
                3 * bw + 2 * gap - 16, size=BODY)
    g.para(x0 + 8, yy, "Positive BI: take the sterilizer out of service, notify the supervisor and infection "
           "prevention, and recall items per the load records.", 3 * bw + 2 * gap - 16, size=BODY)
    g.text(x0 + 3 * (bw + gap) + bw / 2, fy + 20, "Solid arrow = met", SMALL, italic=True, anchor="middle")
    g.text(x0 + 3 * (bw + gap) + bw / 2, fy + 32, "Dashed arrow = not met", SMALL, italic=True, anchor="middle")
    g.text(234, 206, "Every result, mechanical, chemical and biological, goes on the cycle record.",
           SMALL, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F11  Storage shelving clearances (Ch12)
# ============================================================================
def _shelf_unit(g, x0, x1, top_shelf, shelves, packs_top):
    bottom = 228
    g.line(x0, top_shelf, x0, 262, sw=1.6)
    g.line(x1, top_shelf, x1, 262, sw=1.6)
    for y in shelves:
        g.rect(x0, y, x1 - x0, 3, fill=INK, stroke=INK, sw=0.5)
        k = 0
        x = x0 + 8
        while x + 26 < x1 - 4:
            h = 14 if k % 2 == 0 else 11
            g.rect(x, y - h, 24, h, fill=PALE if k % 2 == 0 else WHITE, sw=0.7)
            x += 30
            k += 1
    g.hatch_rect(x0, bottom, x1 - x0, 8, pattern="hatch", sw=1.0)
    g.rect(x0 + 8, bottom - 14, 24, 14, fill=PALE, sw=0.7)
    g.rect(x0 + 38, bottom - 11, 24, 11, fill=WHITE, sw=0.7)
    return bottom + 8


def f11():
    g = Fig("f11-storage-clearances.svg", 314,
            "Figure F11: clearances around sterile storage shelving, side view.")
    g.note("Every value: cdc_ds_sterilizing_practices.txt l.124 (Storage: 8 to 10 inches from the floor; 5 inches "
           "from the ceiling unless near a sprinkler head; 18 inches from a sprinkler head; 2 inches from the "
           "outside walls), restated in va_vha_directive_1761.txt Appendix F 2.b (solid lowest shelves). "
           "Not to scale.")
    ceil, floor_ = 36, 262
    g.hatch_rect(6, ceil - 10, 432, 10, pattern="hatch", sw=1.0)
    g.hatch_rect(6, floor_, 432, 10, pattern="hatch", sw=1.0)
    g.hatch_rect(418, ceil, 20, floor_ - ceil, pattern="hatch", sw=1.0)
    g.text(428, (ceil + floor_) / 2, "Outside wall", HEAD, bold=True, anchor="middle", rotate=-90, halo=True)
    g.text(12, ceil - 13, "Ceiling", HEAD, bold=True)
    g.text(12, floor_ + 22, "Floor", HEAD, bold=True)
    # left unit: under a sprinkler head
    sx = 128
    g.rect(sx - 2, ceil, 4, 8, fill=INK, stroke=INK)
    g.poly([(sx - 9, ceil + 12), (sx + 9, ceil + 12), (sx + 3, ceil + 8), (sx - 3, ceil + 8)], fill=DARK,
           stroke=INK, sw=0.6)
    g.text(sx + 14, ceil + 13, "Sprinkler head", BODY, bold=True)
    l0, l1 = 64, 196
    b = _shelf_unit(g, l0, l1, 120, [134, 182], 120)
    dim_v(g, sx, ceil + 13, 120, "18 in from\nsprinkler head", side="right")
    # right unit: away from sprinklers, next to the outside wall
    r0, r1 = 268, 392
    _shelf_unit(g, r0, r1, 66, [80, 130, 180], 66)
    dim_v(g, 330, ceil, 66, "5 in from ceiling", side="right")
    # floor clearance (both units)
    dim_v(g, 54, b, floor_, "8 to 10 in\nfrom floor", side="left", tick=4)
    g.line(54, b, l0, b, sw=0.5, stroke=DARK, dash="2 2")
    dim_v(g, 256, b, floor_, "8 to 10 in", side="left", tick=4)
    g.line(r0, b, 256, b, sw=0.5, stroke=DARK, dash="2 2")
    # outside wall clearance
    wy = 156
    g.arrow(405, wy, r1, wy, sw=0.7, head=4)
    g.arrow(405, wy, 418, wy, sw=0.7, head=4)
    g.text(405, wy - 8, "2 in", BODY, bold=True, anchor="middle", halo=True)
    label(g, 300, 233, "Solid bottom shelf", 300, 253, anchor="start", bold=True)
    g.text(130, floor_ + 22, "Under a sprinkler head", BODY, italic=True, anchor="middle")
    g.text(330, floor_ + 22, "Away from sprinkler heads", BODY, italic=True, anchor="middle")
    g.text(234, 306, "Not to scale. Clearances per the CDC guideline for disinfection and sterilization.",
           SMALL, italic=True, anchor="middle")
    g.save()


FIGURES = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11]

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
