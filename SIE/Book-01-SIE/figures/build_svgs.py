#!/usr/bin/env python3
"""Draw the SIE Book 1 figures F1-F10 as original black-and-white SVG line art.

Every SVG has a viewBox 468 units wide and is placed at 6.5 in (468 / 72), so
a font size of N in this file prints at N pt. The floor is 7 pt (MIN_PT); this
script refuses to write a label below it, a label that leaves the canvas, or
two labels whose boxes overlap. Meaning is never carried by tone alone: every
fill or hatch is also named in text or in a legend.

The facts printed in the figures are logged, with their primary sources, in
sme/figures.md. Calculation annotations (qa/sie_calc.py) are written into the
SVGs as XML comments, so `python3 qa/sie_calc.py figures/src/*.svg` checks
every number printed on a figure.

Usage (from the book root):  python3 figures/build_svgs.py
"""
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
HEAD = 9.0              # box heading size
LH = 1.25               # line height as a multiple of the font size

INK = "#1a1a1a"
DARK = "#4d4d4d"
MID = "#8c8c8c"
LIGHT = "#cfcfcf"
PALE = "#d9d9d9"          # 15% tint: the lightest shade that carries meaning (KDP B&W)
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


class Fig:
    def __init__(self, name, h, desc):
        assert "--" not in desc
        self.name, self.h, self.desc = name, h, desc
        self.parts, self.boxes, self.notes = [], [], []

    # ---- primitives -------------------------------------------------------
    def add(self, s):
        self.parts.append(s)

    def note(self, s):
        """An XML comment kept in the file (calc annotations live here)."""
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

    def poly(self, pts, fill=INK, stroke="none", sw=0.8, clip=None):
        c = f' clip-path="url(#{clip})"' if clip else ""
        p = " ".join(f"{f(x)},{f(y)}" for x, y in pts)
        self.add(f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{f(sw)}"{c}/>')

    def polyline(self, pts, stroke=INK, sw=1.0, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = " ".join(f"{f(x)},{f(y)}" for x, y in pts)
        self.add(f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="{f(sw)}" '
                 f'stroke-linejoin="round"{d}/>')

    def arrow(self, x1, y1, x2, y2, sw=1.0, head=5.5, dash=None, stroke=INK):
        """Straight arrow; the head is a filled triangle drawn as a polygon."""
        import math
        a = math.atan2(y2 - y1, x2 - x1)
        bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
        self.line(x1, y1, bx, by, stroke=stroke, sw=sw, dash=dash)
        px, py = -math.sin(a) * head * 0.45, math.cos(a) * head * 0.45
        self.poly([(x2, y2), (bx + px, by + py), (bx - px, by - py)], fill=stroke)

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
            align="middle", pad=5, head_size=HEAD, body_size=BODY, valign="middle"):
        """Rectangle with a bold heading and wrapped body, checked to fit inside it."""
        self.rect(x, y, w, h, fill=fill, stroke=stroke, sw=sw, dash=dash)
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
            + "".join(getattr(self, "clips", [])) +
            '</defs>')
        notes = "".join(f"\n<!-- {n} -->" for n in self.notes)
        svg = (f'<?xml version="1.0" encoding="UTF-8"?>\n'
               f'<!-- {self.desc} Original illustration by the author (SIE Book 1, figures/build_svgs.py). -->'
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

    def clip_rect(self, cid, x, y, w, h):
        self.clips = getattr(self, "clips", [])
        self.clips.append(f'<clipPath id="{cid}"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" '
                          f'height="{f(h)}"/></clipPath>')


# ============================================================================
# F1  Regulator map (Ch2)
# ============================================================================
def f01():
    g = Fig("f01-regulator-map.svg", 404, "Figure F1: who regulates what in the U.S. securities industry.")
    # SEC
    g.box(84, 6, 300, 52, "SEC (Securities and Exchange Commission)",
          "Federal regulator. Enforces the federal securities laws and oversees the self-regulatory "
          "organizations (SROs) below.", sw=1.8)
    # oversight lines
    xs = [82, 234, 386]
    g.line(234, 58, 234, 74, sw=1.2)
    g.line(82, 74, 386, 74, sw=1.2)
    for x in xs:
        g.arrow(x, 74, x, 92, sw=1.2)
    g.text(240, 70, "oversight", 7.5, italic=True, anchor="start", halo=True)
    # SROs
    g.box(8, 92, 148, 86, "FINRA",
          "SRO for member broker-dealers. Supervises and examines its member firms.", fill=PALE)
    g.box(160, 92, 148, 86, "MSRB",
          "Writes municipal securities rules for dealers and municipal advisors. It does not enforce "
          "them: the SEC, FINRA and federal bank regulators do.", fill=PALE)
    g.box(312, 92, 148, 86, "National securities exchanges",
          "Each exchange is also an SRO for its own market and members.", fill=PALE)
    g.text(234, 196, "SROs: the three shaded boxes in the middle row, all under SEC oversight",
           7.5, italic=True, anchor="middle")
    # other government regulators (dashed frame)
    g.rect(4, 208, 460, 112, fill="none", stroke=DARK, sw=0.8, dash="4 2")
    g.text(12, 222, "Other government regulators", HEAD, bold=True)
    g.box(12, 230, 144, 82, "Federal Reserve Board",
          "Regulation T: credit that broker-dealers extend to customers (initial margin).")
    g.box(162, 230, 144, 82, "Treasury: FinCEN and IRS",
          "FinCEN receives anti-money-laundering reports such as SARs. The IRS administers federal tax rules.")
    g.box(312, 230, 144, 82, "State securities regulators",
          "Enforce each state's \"blue-sky\" laws on securities sold, and people selling them, in the state.")
    # protection, not regulation (hatched frame)
    g.hatch_rect(4, 330, 460, 70, pattern="hatchlight", stroke=DARK, sw=0.8)
    g.text(12, 344, "Customer protection programs", HEAD, bold=True, halo=True)
    g.box(12, 350, 218, 44, "SIPC",
          "Restores customers' missing cash and securities when a member firm fails. Not market losses.",
          head_size=8.5, body_size=7.5, pad=3)
    g.box(238, 350, 218, 44, "FDIC",
          "Insures bank deposits (and is also a bank regulator). SIPC is not deposit insurance.",
          head_size=8.5, body_size=7.5, pad=3)
    g.save()


# ============================================================================
# F2  Primary vs secondary market (Ch3)
# ============================================================================
def f02():
    g = Fig("f02-primary-secondary-market.svg", 218, "Figure F2: money and securities in the primary and secondary markets.")
    for x0, title, sub in [(4, "Primary market", "A new issue is sold for the first time"),
                           (240, "Secondary market", "Existing securities change hands")]:
        g.rect(x0, 4, 224, 172, fill="none", stroke=INK, sw=1.0)
        g.text(x0 + 112, 20, title, 10, bold=True, anchor="middle")
        g.text(x0 + 112, 33, sub, BODY, italic=True, anchor="middle")
    # primary: issuer -> underwriters -> investors
    bh, y = 34, 60
    ws = [52, 64, 52]
    px = [12, 84, 168]
    for x, bw, lab in zip(px, ws, ["Issuer", "Underwriters", "Investors"]):
        g.box(x, y, bw, bh, lab, fill=PALE if lab == "Issuer" else WHITE, head_size=8, pad=3)
    for a, b in [(0, 1), (1, 2)]:
        g.arrow(px[a] + ws[a], y + 10, px[b], y + 10, sw=1.4)
        g.arrow(px[b], y + 25, px[a] + ws[a], y + 25, sw=1.0, dash="3 2")
    g.para(116, 122, "The issuer receives the money raised by the sale.", 200, anchor="middle")
    # secondary: seller <-> market <-> buyer; issuer outside
    sx = [248, 320, 404]
    for x, bw, lab in zip(sx, ws, ["Selling investor", "Broker-dealers and markets", "Buying investor"]):
        g.box(x, y - 4, bw, bh + 8, lab, head_size=8, pad=3)
    for a, b in [(0, 1), (1, 2)]:
        g.arrow(sx[a] + ws[a], y + 10, sx[b], y + 10, sw=1.4)
        g.arrow(sx[b], y + 25, sx[a] + ws[a], y + 25, sw=1.0, dash="3 2")
    g.box(316, 116, 72, 24, "Issuer", fill=PALE, head_size=8.5, dash="2 2", pad=3)
    g.para(352, 156, "The issuer is not a party to these trades and receives no money from them.", 200, anchor="middle")
    # legend
    g.line(60, 196, 92, 196, sw=1.4)
    g.poly([(98, 196), (92, 193.5), (92, 198.5)])
    g.text(104, 199, "securities", BODY)
    g.line(218, 196, 186, 196, sw=1.0, dash="3 2")
    g.poly([(180, 196), (186, 193.5), (186, 198.5)])
    g.text(224, 199, "money (payment)", BODY)
    g.text(326, 199, "Issuer: the shaded box", BODY)
    g.save()


# ============================================================================
# F3  Underwriting syndicate (Ch3)
# ============================================================================
def f03():
    g = Fig("f03-underwriting-syndicate.svg", 300, "Figure F3: an underwriting syndicate and selling group distributing a new issue.")
    g.box(174, 4, 120, 30, "Issuer", "sells the new issue", fill=PALE, head_size=8.5, body_size=7.5, pad=2)
    g.arrow(234, 34, 234, 52, sw=1.2)
    # syndicate frame
    g.hatch_rect(20, 52, 428, 116, pattern="hatchlight", stroke=INK, sw=1.2)
    g.text(30, 66, "Underwriting syndicate", HEAD, bold=True, halo=True)
    g.text(30, 78, "Two or more firms that buy the new issue from the issuer and resell it", BODY, halo=True)
    g.box(154, 86, 160, 30, "Managing underwriter", "(syndicate manager) runs the offering",
          head_size=8.5, body_size=7.5, pad=2)
    mx = [44, 184, 324]
    for x in mx:
        g.box(x, 128, 100, 30, "Syndicate member", "buys a share of the issue",
              head_size=8, body_size=7.5, pad=2)
    for x in mx:
        g.line(234, 116, x + 50, 128, sw=0.8)
    # selling group
    g.arrow(208, 168, 208, 186, sw=1.2)
    g.rect(56, 186, 304, 64, fill=WHITE, stroke=INK, sw=1.0, dash="4 2")
    g.text(64, 200, "Selling group", HEAD, bold=True)
    g.text(64, 212, "Dealers that help distribute the issue; not syndicate members", BODY)
    for x in [66, 161, 256]:
        g.box(x, 218, 88, 26, None, "Selling-group dealer", body_size=7.5, pad=2)
    # investors
    g.box(128, 266, 160, 28, "Investors", fill=PALE, head_size=8.5)
    g.arrow(208, 250, 208, 266, sw=1.2)
    g.arrow(436, 168, 436, 280, sw=1.0)
    g.arrow(436, 280, 288, 280, sw=1.0)
    g.para(398, 206, "Syndicate members also sell to investors directly", 64, size=7.5, anchor="middle")
    g.save()


# ============================================================================
# F4  Order of liquidation (Ch5)
# ============================================================================
def f04():
    g = Fig("f04-liquidation-order.svg", 286, "Figure F4: who is paid first when a corporation is liquidated (simplified).")
    tiers = [
        ("Secured creditors", "Secured bonds: holders can claim the collateral pledged to them"),
        ("Senior unsecured creditors", "Senior debentures: a general claim on assets, no collateral"),
        ("Subordinated (junior) debt", "Junior debentures: paid only after senior debt"),
        ("Preferred stockholders", "Paid ahead of common stockholders"),
        ("Common stockholders", "Last in line: paid only from what remains, possibly nothing"),
    ]
    x, w, h, gap, y0 = 96, 300, 38, 6, 8
    for i, (head, body) in enumerate(tiers):
        y = y0 + i * (h + gap)
        equity = i >= 3
        if equity:
            g.hatch_rect(x, y, w, h, pattern="hatchlight", sw=1.0)
            g.rect(x + 34, y + 5, w - 40, h - 10, fill=WHITE, stroke="none", sw=0)
        else:
            g.rect(x, y, w, h, fill=PALE, sw=1.0)
        g.rect(x + 6, y + 9, 20, 20, fill=WHITE, stroke=INK, sw=1.0, rx=10)
        g.text(x + 16, y + 22.5, str(i + 1), 9.5, bold=True, anchor="middle")
        g.text(x + 36, y + 16, head, HEAD, bold=True)
        g.text(x + 36, y + 29, body, BODY)
    # brackets
    def bracket(y1, y2, label1, label2):
        g.polyline([(86, y1), (80, y1), (80, y2), (86, y2)], sw=1.0)
        mid = (y1 + y2) / 2
        g.text(74, mid - 2, label1, HEAD, bold=True, anchor="end")
        g.text(74, mid + 9, label2, BODY, anchor="end")
    bracket(y0, y0 + 3 * h + 2 * gap, "Creditors", "(debt)")
    bracket(y0 + 3 * (h + gap), y0 + 5 * h + 4 * gap, "Owners", "(equity)")
    # order
    g.text(410, y0 + 22, "Paid first", HEAD, bold=True)
    g.arrow(430, y0 + 30, 430, y0 + 4 * (h + gap) + 8, sw=1.4)
    g.text(410, y0 + 4 * (h + gap) + 24, "Paid last", HEAD, bold=True)
    g.para(234, 236, "Simplified. Banks, suppliers, employees and other creditors may rank equal to or "
           "ahead of some bondholders, and a bankruptcy court sorts out competing claims.",
           440, size=BODY, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F5  Bond price and yield seesaw (Ch6)
# ============================================================================
def f05():
    import math
    g = Fig("f05-price-yield-seesaw.svg", 214, "Figure F5: bond prices and yields move in opposite directions.")
    panels = [(4, "When market interest rates rise", +1, "falls", "rises"),
              (240, "When market interest rates fall", -1, "rises", "falls")]
    for x0, title, tilt, pw, yw in panels:
        g.rect(x0, 4, 224, 160, fill="none", stroke=INK, sw=1.0)
        g.text(x0 + 112, 20, title, 9.5, bold=True, anchor="middle")
        cx, cy = x0 + 112, 108
        g.poly([(cx, cy), (cx - 15, cy + 26), (cx + 15, cy + 26)], fill=PALE, stroke=INK, sw=1.0)
        g.line(x0 + 50, cy + 26, x0 + 174, cy + 26, sw=1.2)
        g.text(cx, cy + 38, "fixed coupon", BODY, italic=True, anchor="middle")
        ang = math.radians(14) * tilt          # +1: left (price) end goes down
        L = 80
        lx, ly = cx - L * math.cos(ang), cy + L * math.sin(ang)
        rx_, ry = cx + L * math.cos(ang), cy - L * math.sin(ang)
        g.add(f'<line x1="{f(lx)}" y1="{f(ly)}" x2="{f(rx_)}" y2="{f(ry)}" stroke="{INK}" '
              f'stroke-width="5" stroke-linecap="round"/>')
        # weights sit on the plank ends
        for ex, ey, lab, word, pat in [(lx, ly, "PRICE", pw, "hatch"), (rx_, ry, "YIELD", yw, "cross")]:
            up = ey < cy
            # the beam rises toward the fulcrum from a low end: lift the box clear of it
            bot = ey - 4 if up else ey - 4 - 20 * math.tan(math.radians(14)) - 1
            g.hatch_rect(ex - 20, bot - 26, 40, 26, pattern=pat, sw=1.0)
            g.text(ex, bot - 9, lab, 8.5, bold=True, anchor="middle", halo=True)
            g.text(ex, bot - 32 if up else ey + 16, word, HEAD, bold=True, anchor="middle")
    g.para(234, 180, "The coupon on an existing bond does not change, so its price must move against "
           "market rates. Held to maturity, it still pays its coupon and face value, unless it defaults.",
           452, anchor="middle")
    g.save()


# ============================================================================
# F6  Yield relationships: discount, par, premium (Ch6)
# ============================================================================
def f06():
    g = Fig("f06-yield-ladder.svg", 270, "Figure F6: how nominal yield, current yield, YTM and YTC line up for discount, par and premium bonds.")
    g.note("calc: ytm_ytc_rank price=900 par=1000 -> nominal<cy<ytm<ytc")
    g.note("calc: ytm_ytc_rank price=1000 par=1000 -> nominal=cy=ytm=ytc")
    g.note("calc: ytm_ytc_rank price=1100 par=1000 -> ytc<ytm<cy<nominal")
    mid, step = 132, 24
    cols = [(66, "Discount bond", "price below par", [0, 1, 2, 3]),
            (204, "Par bond", "price equals par", [0]),
            (342, "Premium bond", "price above par", [0, -1, -2, -3])]
    names = ["Nominal (coupon) yield", "Current yield (CY)", "YTM (yield to maturity)", "YTC (yield to call)"]
    # vertical scale
    g.line(22, 50, 22, 214, sw=0.8)
    g.text(6, 44, "Higher", BODY, bold=True)
    g.text(6, 228, "Lower", BODY, bold=True)
    g.text(18, 132, "yield", BODY, italic=True, rotate=-90, halo=True)
    # coupon line
    g.line(24, mid, 462, mid, stroke=DARK, sw=1.0, dash="5 3")
    for x, head, sub, levels in cols:
        g.text(x + 30, 14, head, HEAD + 0.5, bold=True, anchor="middle")
        g.text(x + 30, 26, sub, BODY, italic=True, anchor="middle")
        top, bot = mid - 3 * step - 14, mid + 3 * step + 14
        g.line(x, top, x, bot, sw=1.6)
        g.line(x + 16, top, x + 16, bot, sw=1.6)
        if len(levels) == 1:
            g.line(x - 3, mid, x + 19, mid, sw=3)
            g.text(x + 24, mid - 9, "All four yields are equal", BODY, bold=True, halo=True)
            g.text(x + 24, mid + 15, "(nominal = CY = YTM = YTC)", BODY, halo=True)
            continue
        for k, lev in enumerate(levels):
            y = mid - lev * step
            g.line(x - 3, y, x + 19, y, sw=3 if k == 0 else 2)
            g.text(x + 24, y + 3, names[k], BODY, bold=(k == 0), halo=True)
    g.text(92, mid + 14, "coupon rate: fixed at issue", 7.5, italic=True, halo=True)
    g.para(234, 246, "Discount: the coupon is the lowest yield and YTC the highest. Premium: the reverse. "
           "Direction only, not to scale; YTC assumes a call at par.", 440, anchor="middle")
    g.save()


# ============================================================================
# F7  Option payoff diagrams (Ch8)
# ============================================================================
def f07():
    g = Fig("f07-option-payoffs.svg", 460, "Figure F7: profit and loss at expiration for long and short calls and puts.")
    K, P, M = 50, 3, 100
    for kind in ("call", "put"):
        be = K + P if kind == "call" else K - P
        g.note(f"calc: option_breakeven kind={kind} strike={K} premium={P} -> ${be}.00")
        for pos in ("long", "short"):
            gain = "unlimited" if (kind, pos) == ("call", "long") else (
                f"${(K - P) * M:,}" if (kind, pos) == ("put", "long") else f"${P * M:,}")
            loss = "unlimited" if (kind, pos) == ("call", "short") else (
                f"${(K - P) * M:,}" if (kind, pos) == ("put", "short") else f"${P * M:,}")
            g.note(f"calc: option_max_gain kind={kind} position={pos} strike={K} premium={P} -> {gain}")
            g.note(f"calc: option_max_loss kind={kind} position={pos} strike={K} premium={P} -> {loss}")

    def pnl(kind, pos, s):
        intr = max(0, s - K) if kind == "call" else max(0, K - s)
        v = (intr - P) * M
        return v if pos == "long" else -v

    X0, X1, Y0, Y1 = 35, 65, -1800, 1800
    panels = [("call", "long", "Long call (buy a call)", 4, 4),
              ("call", "short", "Short call (write a call)", 240, 4),
              ("put", "long", "Long put (buy a put)", 4, 214),
              ("put", "short", "Short put (write a put)", 240, 214)]
    for kind, pos, title, px, py in panels:
        pw, ph = 224, 204
        g.rect(px, py, pw, ph, fill="none", stroke=INK, sw=1.0)
        g.text(px + pw / 2, py + 15, title, 9.5, bold=True, anchor="middle")
        ax, ay, aw, ah = px + 46, py + 24, pw - 56, ph - 58      # plot area
        sx = lambda s: ax + (s - X0) / (X1 - X0) * aw
        sy = lambda v: ay + (Y1 - v) / (Y1 - Y0) * ah
        zero = sy(0)
        cid = f"{kind}{pos}"
        g.clip_rect(cid + "p", ax, ay, aw, zero - ay)
        g.clip_rect(cid + "l", ax, zero, aw, ay + ah - zero)
        pts = [(sx(s), sy(pnl(kind, pos, s))) for s in (X0, K, X1)]
        region = [(sx(X0), zero)] + pts + [(sx(X1), zero)]
        g.poly(region, fill=LIGHT, clip=cid + "p")
        g.poly(region, fill="url(#hatch)", clip=cid + "l")
        g.rect(ax, ay, aw, ah, fill="none", stroke=INK, sw=0.8)
        for v in (1000, -1000):
            g.line(ax, sy(v), ax + aw, sy(v), stroke=MID, sw=0.4, dash="1 2")
        g.line(ax, zero, ax + aw, zero, sw=1.2)
        g.polyline(pts, sw=2.2)
        # y ticks
        for v, lab in [(1000, "+$1,000"), (0, "$0"), (-1000, "−$1,000")]:
            g.line(ax - 3, sy(v), ax, sy(v), sw=0.8)
            g.text(ax - 5, sy(v) + 2.6, lab, 7.5, anchor="end")
        # x ticks
        for s in (40, 50, 60):
            g.line(sx(s), ay + ah, sx(s), ay + ah + 3, sw=0.8)
            g.text(sx(s), ay + ah + 12, f"${s}", 7.5, anchor="middle")
        g.text(ax + aw / 2, ay + ah + 24, "Stock price at expiration", 7.5, italic=True, anchor="middle")
        g.text(px + 9, ay + ah / 2, "Profit or loss per contract", 7.5, italic=True, rotate=-90)
        # breakeven
        be = K + P if kind == "call" else K - P
        g.add(f'<circle cx="{f(sx(be))}" cy="{f(zero)}" r="3" fill="{WHITE}" stroke="{INK}" stroke-width="1.4"/>')
        up = pnl(kind, pos, X0) < 0 if kind == "call" else pnl(kind, pos, X1) < 0   # empty side above zero?
        lab_y = zero - 8 if up else zero + 15
        if kind == "call":
            g.text(sx(be) - 6, lab_y, f"Breakeven ${be}", BODY, bold=True, anchor="end", halo=True)
        else:
            g.text(sx(be) + 6, lab_y, f"Breakeven ${be}", BODY, bold=True, anchor="start", halo=True)
        # max gain / max loss labels
        flat = sy(pnl(kind, pos, K))
        flat_left = kind == "call"                     # the flat (premium) side of the line
        fx = sx(X0) + 4 if flat_left else sx(K) + 6
        fx_end = sx(K) - 4 if flat_left else sx(X1) - 4
        far_x = sx(X1) - 4 if flat_left else sx(X0) + 4      # the steep end, where the max occurs
        far_anchor = "end" if flat_left else "start"
        prem = f"${P * M}"
        big = f"${(K - P) * M:,}"
        if pos == "long":
            g.text(fx if flat_left else fx_end, flat + 14, f"Max loss {prem}", BODY, bold=True,
                   anchor="start" if flat_left else "end", halo=True)
            g.text(fx if flat_left else fx_end, flat + 24, "(the premium)", 7.5,
                   anchor="start" if flat_left else "end", halo=True)
            far = "Max gain: unlimited" if kind == "call" else f"Max gain {big}"
            sub = "(the stock can keep rising)" if kind == "call" else "(if the stock falls to $0)"
            g.text(far_x, ay + 9, far, BODY, bold=True, anchor=far_anchor, halo=True)
            g.text(far_x, ay + 19, sub, 7.5, anchor=far_anchor, halo=True)
        else:
            g.text(fx if flat_left else fx_end, flat - 14, f"Max gain {prem}", BODY, bold=True,
                   anchor="start" if flat_left else "end", halo=True)
            g.text(fx if flat_left else fx_end, flat - 4.5, "(the premium)", 7.5,
                   anchor="start" if flat_left else "end", halo=True)
            far = "Max loss: unlimited" if kind == "call" else f"Max loss {big}"
            sub = "(no ceiling on the stock price)" if kind == "call" else "(if the stock falls to $0)"
            g.text(far_x, sy(-1200) + 9, far, BODY, bold=True, anchor=far_anchor, halo=True)
            g.text(far_x, sy(-1200) + 19, sub, 7.5, anchor=far_anchor, halo=True)
    # legend and common terms
    ly = 432
    g.rect(14, ly - 8, 16, 10, fill=LIGHT, stroke=INK, sw=0.6)
    g.text(34, ly + 1, "profit zone", BODY)
    g.rect(96, ly - 8, 16, 10, fill="url(#hatch)", stroke=INK, sw=0.6)
    g.text(116, ly + 1, "loss zone", BODY)
    g.add(f'<circle cx="182" cy="{ly - 3}" r="3" fill="{WHITE}" stroke="{INK}" stroke-width="1.4"/>')
    g.text(190, ly + 1, "breakeven", BODY)
    g.text(250, ly + 1, "All four: strike $50, premium $3 per share,", BODY)
    g.text(250, ly + 12, "one contract = 100 shares, held to expiration.", BODY)
    g.save()


# ============================================================================
# F8  Dividend dates under T+1 (Ch12)
# ============================================================================
def f08():
    g = Fig("f08-dividend-dates-t1.svg", 306, "Figure F8: dividend dates under T+1 settlement, with the ex-date on the record date.")
    g.note("calc: ex_date_t1 record=2027-04-22 -> 2027-04-22")
    g.note("calc: ex_date_t1 record=2027-04-25 -> 2027-04-23")
    # key-date line (not to scale)
    y = 40
    g.text(8, 14, "Key dates (example on a 2027 calendar; not to scale)", HEAD, bold=True)
    g.line(20, y, 448, y, sw=1.4)
    for xb in (128, 352):
        g.line(xb - 4, y + 6, xb, y - 6, sw=1.0)
        g.line(xb + 1, y + 6, xb + 5, y - 6, sw=1.0)
    marks = [(60, "Tue, Apr 6", "Declaration date", "board announces it"),
             (240, "Thu, Apr 22", "Record date = ex-date", "same business day"),
             (410, "Mon, May 10", "Payable date", "dividend is paid")]
    for x, d, l1, l2 in marks:
        g.add(f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>')
        g.text(x, y + 16, d, BODY, bold=True, anchor="middle")
        g.text(x, y + 27, l1, BODY, anchor="middle")
        g.text(x, y + 37, l2, 7.5, italic=True, anchor="middle")
    # zoom: three business days
    g.text(8, 104, "Who gets the dividend? Trades settle one business day after the trade (T+1).", HEAD, bold=True)
    days = [("Wed, Apr 21", ""), ("Thu, Apr 22", "record date = ex-date"), ("Fri, Apr 23", "")]
    cx = [90, 234, 378]
    for x, (d, tag) in zip(cx, days):
        g.rect(x - 66, 112, 132, 30, fill=PALE if tag else WHITE, sw=1.0)
        g.text(x, 125, d, HEAD, bold=True, anchor="middle")
        if tag:
            g.text(x, 136, tag, 7.5, italic=True, anchor="middle")
    def trade(row_y, t, s, label, result):
        g.add(f'<circle cx="{cx[t]}" cy="{row_y}" r="4" fill="{WHITE}" stroke="{INK}" stroke-width="1.4"/>')
        g.add(f'<path d="M{cx[t] + 5},{row_y - 3} Q{(cx[t] + cx[s]) / 2},{row_y - 22} {cx[s] - 7},{row_y - 3}" '
              f'fill="none" stroke="{INK}" stroke-width="1.2"/>')
        g.poly([(cx[s] - 4, row_y - 1), (cx[s] - 11, row_y - 5), (cx[s] - 8, row_y + 1.5)])
        g.add(f'<rect x="{cx[s] - 4}" y="{row_y - 4}" width="8" height="8" fill="{INK}"/>')
        g.text(cx[t], row_y + 15, "trade", 7.5, italic=True, anchor="middle")
        g.text(cx[s], row_y + 15, "settles", 7.5, italic=True, anchor="middle")
        g.text(8, row_y + 30, label, BODY, bold=True)
        g.text(8, row_y + 41, result, BODY)
    trade(170, 0, 1, "Buyer A trades Wed, Apr 21 (the business day before the ex-date).",
          "Settles on the record date, so Buyer A is on the books and receives the dividend.")
    trade(232, 1, 2, "Buyer B trades Thu, Apr 22 (on the ex-date).",
          "Settles after the record date, so the seller, not Buyer B, receives the dividend.")
    g.para(8, 292, "When the record date falls on a weekend or holiday (say Sun, Apr 25), the ex-date moves back to the "
           "prior business day (Fri, Apr 23). Dividends of 25% or more of the stock's value follow a special rule (not shown).",
           452, size=7.5, italic=True)
    g.save()


# ============================================================================
# F9  Money laundering stages (Ch14)
# ============================================================================
def f09():
    g = Fig("f09-aml-stages.svg", 158, "Figure F9: the three stages of money laundering.")
    stages = [("1  Placement", "Criminal cash first enters the financial system.",
               "Example: cash or money orders deposited in small amounts to avoid reports."),
              ("2  Layering", "Many transactions are stacked up to hide the trail of the money.",
               "Example: wires between accounts, or buying and selling securities for no business reason."),
              ("3  Integration", "The money returns to the economy looking legitimate.",
               "Example: withdrawals presented as ordinary investment gains or business income.")]
    bx, bw, gap = [6, 162, 318], 144, 12
    for i, (x, (head, what, ex)) in enumerate(zip(bx, stages)):
        g.rect(x, 6, bw, 100, fill=WHITE, sw=1.2)
        g.rect(x, 6, bw, 22, fill=DARK, stroke=INK, sw=1.2)
        g.text(x + bw / 2, 21, head, 9.5, bold=True, anchor="middle", fill=WHITE)
        yy = g.para(x + 6, 42, what, bw - 12, size=BODY, bold=True)
        g.para(x + 6, yy + 3, ex, bw - 12, size=BODY)
        if i < 2:
            ax = x + bw
            g.poly([(ax + 1, 46), (ax + gap - 1, 56), (ax + 1, 66)], fill=INK)
    # trail bar: dense hatch (obvious source) to white (source hidden)
    g.hatch_rect(6, 114, 144, 14, pattern="cross", sw=0.8)
    g.hatch_rect(162, 114, 144, 14, pattern="hatchlight", sw=0.8)
    g.rect(318, 114, 144, 14, fill=WHITE, sw=0.8)
    g.text(8, 142, "Source of funds easy to trace", BODY, italic=True)
    g.text(460, 142, "Source hidden; funds look legitimate", BODY, italic=True, anchor="end")
    g.text(234, 154, "Shading shows how visible the illegal source still is.", 7.5, italic=True, anchor="middle")
    g.save()


# ============================================================================
# F10  Form U4 / U5 filing timeline (Ch17)
# ============================================================================
def f10():
    g = Fig("f10-u4-u5-timeline.svg", 284,
            "Figure F10: filing deadlines for Form U4 amendments, Form U5 and Rule 4530 reports, in calendar days.")
    x0, per = 150, 10.0                         # day 0 at x0, 10 units per day
    X = lambda d: x0 + d * per
    top, bottom = 22, 240
    g.text(8, 14, "Days after the trigger shown on each bar", HEAD, bold=True)
    for d in (0, 10, 15, 20, 30):
        g.line(X(d), top, X(d), bottom, stroke=MID if d == 20 else DARK, sw=0.6, dash="2 2")
        g.text(X(d), bottom + 12, f"day {d}", BODY, bold=d in (10, 15, 30), anchor="middle")
    lanes = [
        ("Form U4", "registration form; the firm keeps it current", [
            (10, "hatch", "Statutory disqualification: amend within 10 days after it occurs"),
            (30, "light", "Any other change: amend within 30 days after learning of it")]),
        ("Form U5", "notice that a registered person's association has ended", [
            (30, "light", "File within 30 days after termination; copy to the person at the same time"),
            (30, "light", "U5 found inaccurate or incomplete: amend within 30 days; copy to the person")]),
        ("Rule 4530", "the firm's reports of specified events (the firm or its people)", [
            (30, "light", "Report within 30 calendar days after the firm knows or should have known"),
            (15, "open", "Quarterly complaint statistics: by the 15th of the month after quarter-end")]),
    ]
    y = top + 6
    for li, (name, sub, bars) in enumerate(lanes):
        lane_h = 26 + 30 * len(bars) - 12
        if li:
            g.line(4, y - 6, 464, y - 6, stroke=INK, sw=0.8)
        g.text(8, y + 12, name, 9.5, bold=True)
        g.para(8, y + 24, sub, 132, size=7.5, italic=True)
        by = y + 12
        for days, style, label in bars:
            g.text(X(0) + 1, by, label, BODY, halo=True)
            if style == "hatch":
                g.hatch_rect(X(0), by + 4, days * per, 10, pattern="hatch", sw=0.8)
            elif style == "open":
                g.rect(X(0), by + 4, days * per, 10, fill=WHITE, sw=0.8, dash="3 2")
            else:
                g.rect(X(0), by + 4, days * per, 10, fill=LIGHT, sw=0.8)
            g.line(X(days), by + 1, X(days), by + 17, sw=2.0)
            by += 30
        y += lane_h
    g.text(234, 266, "Hatched bar: the 10-day deadline. Gray bars: 30-day deadlines. Dashed bar: day 0 is the",
           7.5, italic=True, anchor="middle")
    g.text(234, 276, "last day of the calendar quarter, so the 15th of the following month is day 15.",
           7.5, italic=True, anchor="middle")
    g.save()


FIGURES = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10]

if __name__ == "__main__":
    for fn in FIGURES:
        fn()
