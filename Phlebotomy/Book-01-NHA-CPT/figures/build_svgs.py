#!/usr/bin/env python3
"""Generate the original code-drawn figures F10-F7, F5-F14 into figures/src/.

Every SVG uses a viewBox whose width equals the placed width in points
(SVG_WIDTH_IN in tools/figtools/build_legibility_test.py x 72), so a
font-size of N in this file prints at N pt. The floor is 7 pt.

Facts printed in these figures are logged with their sources in
figures/SOURCES.md ("Figure fact verification"). Generic equipment names only;
no brand names. Every tube cap is named in text, never by color alone.

Usage (from the book root):  python3 figures/build_svgs.py
"""
import pathlib
from xml.sax.saxutils import escape
from PIL import ImageFont

OUT = pathlib.Path(__file__).resolve().parent / 'src'
FONT_DIR = '/usr/share/fonts/truetype/liberation/'
_FONTS = {}

FAMILY = "'Liberation Sans', Arial, Helvetica, sans-serif"
INK = '#1a1a1a'
MUTED = '#4a4a4a'
RULE = '#9aa5b1'
PANEL = '#f3f5f8'
PANEL_EDGE = '#c3ccd6'
ACCENT = '#1d4e89'
WARN = '#9a3412'
BLOOD = '#a5171d'
SAFE = '#2f7d4f'

CAP = {
    'lightblue': '#79c2ea', 'red': '#c62828', 'gold': '#e2a600',
    'green': '#2e7d32', 'lightgreen': '#93cc80', 'lavender': '#9a70c4',
    'pink': '#f29dc0', 'gray': '#9b9b9b', 'royal': '#1e3fae',
    'yellow': '#f1da3a', 'bottle': '#cfd4da',
}


def font(size, bold=False):
    key = (size, bold)
    if key not in _FONTS:
        name = 'LiberationSans-Bold.ttf' if bold else 'LiberationSans-Regular.ttf'
        _FONTS[key] = ImageFont.truetype(FONT_DIR + name, int(size * 20))
    return _FONTS[key]


def text_width(s, size, bold=False):
    return font(size, bold).getlength(s) / 20.0


def wrap(s, size, width, bold=False):
    words, lines, cur = s.split(), [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if text_width(trial, size, bold) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


class Svg:
    def __init__(self, w, h, desc):
        self.w, self.h = w, h
        self.parts = []
        # No double hyphen inside the comment (XML rule).
        assert '--' not in desc
        self.desc = desc

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=7.5, bold=False, fill=INK, anchor='start', italic=False):
        assert size >= 7, s
        style = ' font-weight="bold"' if bold else ''
        style += ' font-style="italic"' if italic else ''
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"{style} fill="{fill}" '
                 f'text-anchor="{anchor}">{escape(s)}</text>')

    def lines(self, x, y, lines, size=7.5, lead=None, **kw):
        lead = lead or size * 1.25
        for i, ln in enumerate(lines):
            self.text(x, y + i * lead, ln, size, **kw)
        return y + len(lines) * lead

    def para(self, x, y, s, width, size=7.5, lead=None, bold=False, **kw):
        return self.lines(x, y, wrap(s, size, width, bold), size, lead, bold=bold, **kw)

    def rect(self, x, y, w, h, fill=PANEL, stroke=PANEL_EDGE, rx=4, sw=0.8, extra=''):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

    def line(self, x1, y1, x2, y2, stroke=MUTED, sw=1, extra=''):
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{stroke}" stroke-width="{sw}"{extra}/>')

    def arrow(self, pts, stroke=MUTED, sw=1.2, head=4.5):
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        self.add(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>')
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        import math
        a = math.atan2(y2 - y1, x2 - x1)
        p1 = (x2 - head * math.cos(a - 0.45), y2 - head * math.sin(a - 0.45))
        p2 = (x2 - head * math.cos(a + 0.45), y2 - head * math.sin(a + 0.45))
        self.add(f'<path d="M{x2:.1f},{y2:.1f} L{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} Z" '
                 f'fill="{stroke}"/>')

    def badge(self, cx, cy, n, r=8, fill=ACCENT):
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}"/>')
        self.text(cx, cy + r * 0.42, str(n), size=max(7.5, r * 1.1), bold=True, fill='#ffffff', anchor='middle')

    def save(self, name):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}pt" height="{self.h}pt" font-family="{FAMILY}">\n'
                f'  <!-- {self.desc}\n       Credit line: original illustration by the author. '
                f'See figures/SOURCES.md. -->\n'
                f'  <rect x="0" y="0" width="{self.w}" height="{self.h}" fill="#ffffff"/>\n')
        body = '\n'.join('  ' + p for p in self.parts)
        out = OUT / name
        out.write_text(head + body + '\n</svg>\n', encoding='utf-8')
        print('wrote', out.name, f'{self.w}x{self.h}')


def tube(s, x, y, caps, w=15, h=50, fill_frac=0.62, gel=False):
    """Evacuated tube icon. caps: one color key, or a list of keys drawn as
    side-by-side halves (e.g. red or gold)."""
    caps = [caps] if isinstance(caps, str) else caps
    cw = w + 5
    seg = cw / len(caps)
    for i, c in enumerate(caps):
        s.rect(x - 2.5 + i * seg, y, seg, 11, fill=CAP[c], stroke='#333', rx=1.5, sw=0.7)
    by = y + 11
    s.add(f'<path d="M{x},{by} L{x},{by + h - w / 2} A{w / 2},{w / 2} 0 0 0 {x + w},{by + h - w / 2} '
          f'L{x + w},{by} Z" fill="#fbfbfb" stroke="#555" stroke-width="0.7"/>')
    ly = by + h * (1 - fill_frac)
    s.add(f'<path d="M{x + 0.6},{ly} L{x + 0.6},{by + h - w / 2} A{w / 2 - 0.6},{w / 2 - 0.6} 0 0 0 '
          f'{x + w - 0.6},{by + h - w / 2} L{x + w - 0.6},{ly} Z" fill="{BLOOD}"/>')
    if gel:
        s.rect(x + 0.6, ly + 8, w - 1.2, 4, fill='#e9e4d0', stroke='none', rx=0)


def bottle(s, x, y, label_lines, striped=False, w=48):
    """Blood-culture bottle icon, neutral cap, text label on the body."""
    s.rect(x + w / 2 - 9, y, 18, 8, fill=CAP['bottle'], stroke='#333', rx=1.5, sw=0.7)
    s.rect(x + w / 2 - 6, y + 8, 12, 5, fill='#eeeeee', stroke='#555', rx=0, sw=0.7)
    s.rect(x, y + 13, w, 46, fill='#fbfbfb', stroke='#555', rx=5, sw=0.7)
    s.rect(x + 1, y + 36, w - 2, 22, fill='#e8d9a8', stroke='none', rx=4)
    if striped:
        for i in range(int((w - 8) / 6) + 1):
            s.line(x + 2 + i * 6, y + 37, x + 2 + i * 6 + 4, y + 57, stroke='#7a6a3a', sw=0.6)
    yy = y + 24
    for ln in label_lines:
        s.text(x + w / 2, yy, ln, 7, bold=True, anchor='middle')
        yy += 8


# ---------------------------------------------------------------- F10 order of draw
def f1():
    W, H = 468, 488
    s = Svg(W, H, 'F10. Venipuncture order of draw for evacuated tubes, six steps from first to last, '
            'each with cap color named in text, additive and the reason for its place. Facts checked against '
            'at least two free U.S. laboratory sources and the 2010 WHO guideline; see SOURCES.md')
    s.text(6, 12, 'DRAW FIRST', 7.5, bold=True, fill=ACCENT)
    s.arrow([(56, 9), (402, 9)], stroke=ACCENT, sw=1.4)
    s.text(462, 12, 'DRAW LAST', 7.5, bold=True, fill=ACCENT, anchor='end')
    cards = [
        (1, 'BLOOD CULTURE BOTTLES', 'Nutrient broth (one aerobic and one anaerobic bottle)',
         'Why first: the sterile culture sample is taken before any tube stopper or additive can '
         'contaminate it.', 'bottle'),
        (2, 'LIGHT BLUE CAP', 'Sodium citrate (3.2%)',
         'Why here: clotting tests are thrown off by clot activator or heparin carried over from other '
         'tubes. Fill the tube to its fill line (full draw).', 'lightblue'),
        (3, 'RED CAP  or  GOLD CAP', 'Clot activator; the gold tube adds separator gel',
         'Why here: these serum tubes come after citrate, so their clot activator cannot reach the '
         'coagulation sample. Whether red or gold goes first differs by facility.', ['red', 'gold']),
        (4, 'GREEN CAP  (light green adds gel)', 'Lithium heparin or sodium heparin',
         'Why here: heparin blocks clotting, so it must not be carried into the citrate or serum '
         'tubes drawn before it.', ['green', 'lightgreen']),
        (5, 'LAVENDER CAP  or  PINK CAP', 'K2EDTA (an EDTA salt that contains potassium)',
         'Why here: EDTA binds calcium and adds potassium, so it is drawn late, where it cannot be '
         'carried into the chemistry tubes.', ['lavender', 'pink']),
        (6, 'GRAY CAP', 'Sodium fluoride with potassium oxalate',
         'Why last: fluoride preserves glucose and oxalate binds calcium; neither should reach '
         'another tube.', 'gray'),
    ]
    cw, ch, gx = 223, 104, 10
    xs = [6, 6 + cw + gx]
    ys = [22, 22 + ch + 12, 22 + 2 * (ch + 12)]
    for i, (n, title, add, why, cap) in enumerate(cards):
        x, y = xs[i % 2], ys[i // 2]
        s.rect(x, y, cw, ch)
        s.badge(x + 13, y + 13, n, r=8.5)
        if cap == 'bottle':
            bottle(s, x + 5, y + 30, ['BLOOD', 'CULTURE'])
        else:
            tube(s, x + 20, y + 30, cap)
        tx, tw = x + 60, cw - 66
        s.text(tx, y + 16, title, 8.5, bold=True)
        yy = s.para(tx, y + 29, 'Additive: ' + add, tw, 7.5)
        s.para(tx, yy + 3, why, tw, 7.5, fill=MUTED)
    # flow arrows: 1->2, 2->3 (elbow), 3->4, 4->5 (elbow), 5->6
    for r in range(3):
        y = ys[r] + ch / 2
        s.arrow([(xs[0] + cw + 1, y), (xs[1] - 1, y)], stroke=ACCENT)
    for r in range(2):
        y0 = ys[r] + ch
        mid = y0 + 6
        s.arrow([(xs[1] + cw / 2, y0 + 1), (xs[1] + cw / 2, mid), (xs[0] + cw / 2, mid),
                 (xs[0] + cw / 2, ys[r + 1] - 1)], stroke=ACCENT)
    # notes
    ny = ys[2] + ch + 12
    s.rect(6, ny, W - 12, H - ny - 6, fill='#fff8e6', stroke='#d9b25c')
    s.text(14, ny + 13, 'Variations to know', 8.5, bold=True)
    notes = [
        'Winged set with a light blue tube as the first tube: draw a discard tube (plain or citrate) first '
        'to fill the air space in the tubing. The discard tube does not need to be full.',
        'Royal blue cap (trace elements): draw it with the group that matches its additive. Serum version (no '
        'anticoagulant): with the serum tubes. EDTA version: with the lavender tubes.',
        'Yellow cap with ACD solution: published guides disagree. Some U.S. laboratory guides place it after '
        'gray; others, and the 2010 WHO guideline, place it just before gray.',
        'This is the sequence commonly published by U.S. clinical laboratories, based on CLSI guidance. Always '
        'follow your facility\'s procedure.',
    ]
    yy = ny + 26
    for t in notes:
        s.text(16, yy, '•', 7.5)
        yy = s.para(24, yy, t, W - 40, 7.5) + 2.5
    assert yy < H, yy
    s.save('f01-order-of-draw.svg')


# ---------------------------------------------------------------- F9 tube guide
def f2():
    W = 468
    cols = [('Cap (named)', 76), ('Additive', 72), ('How it works', 82), ('Inversions*', 52),
            ('Specimen', 50), ('Common tests (examples)', 128)]
    rows = [
        (['bottle'], 'Blood culture bottles (set of two)', 'Nutrient broth',
         'Keeps microbes alive so they can grow', 'Mix gently as the bottle maker directs', 'Whole blood in broth',
         'Blood culture for a suspected bloodstream infection'),
        (['lightblue'], 'Light blue', 'Sodium citrate 3.2%', 'Binds calcium, so the blood cannot clot',
         '3 to 4', 'Plasma', 'PT/INR, aPTT, D-dimer, fibrinogen'),
        (['red'], 'Red (plastic)', 'Clot activator (a glass red tube has none)', 'Speeds clotting',
         '5 (glass: none)', 'Serum', 'Chemistry, serology, drug and toxicology testing'),
        (['gold'], 'Gold', 'Clot activator and separator gel', 'Clots; the gel sits between serum and '
         'cells after spinning', '5', 'Serum', 'Chemistry panels, lipid panel, hepatitis and HIV antibody tests'),
        (['green', 'lightgreen'], 'Green or light green', 'Lithium or sodium heparin (light green adds gel)',
         'Blocks thrombin, so the blood stays liquid', '8 to 10', 'Plasma',
         'STAT chemistry; ammonia (on ice); use sodium heparin for a lithium level'),
        (['lavender', 'pink'], 'Lavender or pink', 'K2EDTA', 'Binds calcium, so the blood cannot clot',
         '8 to 10', 'Whole blood', 'Lavender: CBC, hemoglobin A1c, ESR. Pink: blood type and antibody screen'),
        (['gray'], 'Gray', 'Sodium fluoride and potassium oxalate', 'Fluoride stops cells from using up '
         'glucose; oxalate binds calcium', '8 to 10', 'Plasma', 'Fasting and timed glucose, lactate, '
         'blood alcohol'),
    ]
    size, lead, pad = 7.5, 9.2, 4
    # measure row heights
    heights = []
    for r in rows:
        cells = [r[1]] + list(r[2:])
        n = 1
        for (name, cwid), c in zip(cols, cells):
            avail = cwid - 2 * pad - (22 if name.startswith('Cap') else 0)
            n = max(n, len(wrap(c, size, avail, bold=name.startswith('Cap'))))
        heights.append(max(34, n * lead + 2 * pad + 2))
    head_h = 18
    foot = ['* Inversions: the counts commonly published by tube makers and U.S. laboratories. Other lab '
            'guides use one count for every tube (6 to 8, or 8 to 10). Follow the tube maker\'s instructions '
            'and your facility.',
            'Other caps you may see: royal blue (trace elements; a serum version with no anticoagulant, or an EDTA version), yellow with ACD '
            'solution (tissue typing, DNA and paternity testing), tan (lead testing; EDTA). Always read the '
            'tube label: never identify a tube by cap color alone.']
    foot_lines = [wrap(t, 7.5, W - 16) for t in foot]
    foot_h = sum(len(f) for f in foot_lines) * 9.2 + 14
    H = int(4 + head_h + sum(heights) + foot_h + 6)
    s = Svg(W, H, 'F9. Tube guide table: cap named in text, additive, how the additive works, commonly '
            'published inversion counts with a follow the manufacturer note, specimen type and example tests. '
            'Facts checked against two free sources each; see SOURCES.md')
    x0, y = 4, 4
    s.rect(x0, y, W - 8, head_h, fill=ACCENT, stroke=ACCENT, rx=2)
    cx = x0
    for name, cwid in cols:
        s.text(cx + pad, y + 12, name, 7.5, bold=True, fill='#ffffff')
        cx += cwid
    y += head_h
    for i, (r, h) in enumerate(zip(rows, heights)):
        s.rect(x0, y, W - 8, h, fill=PANEL if i % 2 == 0 else '#ffffff', stroke=PANEL_EDGE, rx=0, sw=0.5)
        caps, cap_name = r[0], r[1]
        cells = list(r[2:])
        cx = x0
        # cap cell: swatch(es) + name
        cwid = cols[0][1]
        if caps == ['bottle']:
            s.rect(cx + pad, y + pad + 1, 16, 9, fill=CAP['bottle'], stroke='#333', rx=1.5, sw=0.6)
        else:
            sw = 16 / len(caps)
            for k, c in enumerate(caps):
                s.rect(cx + pad + k * sw, y + pad + 1, sw, 9, fill=CAP[c], stroke='#333', rx=1, sw=0.6)
        s.lines(cx + pad + 22, y + pad + 8, wrap(cap_name, size, cwid - 2 * pad - 22, True), size, lead, bold=True)
        cx += cwid
        for (name, cw2), c in zip(cols[1:], cells):
            s.lines(cx + pad, y + pad + 8, wrap(c, size, cw2 - 2 * pad), size, lead,
                    bold=(name.startswith('Inv')))
            cx += cw2
        y += h
    # column rules
    cx = x0
    for name, cwid in cols[:-1]:
        cx += cwid
        s.line(cx, 4 + head_h, cx, y, stroke=PANEL_EDGE, sw=0.5)
    y += 12
    for fl in foot_lines:
        y = s.lines(8, y, fl, 7.5, 9.2, fill=MUTED) + 2
    s.save('f02-tube-guide.svg')


# ---------------------------------------------------------------- F2 antecubital veins
def arm_outline(s, ox, oy):
    # ventral (palm-up) right arm from mid upper arm to mid forearm; thumb side on the viewer's left
    s.add(f'<path d="M{ox + 30},{oy} C{ox + 24},{oy + 70} {ox + 18},{oy + 120} {ox + 26},{oy + 160} '
          f'C{ox + 32},{oy + 200} {ox + 44},{oy + 250} {ox + 52},{oy + 290} L{ox + 142},{oy + 290} '
          f'C{ox + 150},{oy + 250} {ox + 162},{oy + 200} {ox + 168},{oy + 160} '
          f'C{ox + 176},{oy + 120} {ox + 170},{oy + 70} {ox + 164},{oy} Z" '
          f'fill="#f6e3d3" stroke="#8a6a55" stroke-width="1"/>')
    # elbow crease
    s.add(f'<path d="M{ox + 40},{oy + 150} C{ox + 80},{oy + 160} {ox + 116},{oy + 160} {ox + 156},{oy + 150}" '
          f'fill="none" stroke="#b08a70" stroke-width="0.8" stroke-dasharray="3,2"/>')


def vein(s, d, w=6):
    s.add(f'<path d="{d}" fill="none" stroke="#1f4f9e" stroke-width="{w + 1.6}" stroke-linecap="round"/>')
    s.add(f'<path d="{d}" fill="none" stroke="#5b8fd6" stroke-width="{w}" stroke-linecap="round"/>')


def f3():
    W, H = 468, 402
    s = Svg(W, H, 'F2. Antecubital veins of the right arm, palm up, in the two common patterns (H and M), '
            'with the usual first choice ranked and the basilic side marked as last choice. Original drawing')
    for k, (ox, title) in enumerate([(14, 'H pattern'), (244, 'M pattern')]):
        s.text(ox + 97, 11, title, 9, bold=True, anchor='middle')
        oy = 32
        arm_outline(s, ox, oy)
        s.text(ox + 4, oy + 300, 'Thumb side', 7.5, fill=MUTED)
        s.text(ox + 190, oy + 300, 'Little-finger side', 7.5, fill=MUTED, anchor='end')
        # cephalic (thumb / viewer-left) and basilic (viewer-right)
        ceph = f'M{ox + 40},{oy + 2} C{ox + 36},{oy + 90} {ox + 40},{oy + 170} {ox + 66},{oy + 288}'
        bas = f'M{ox + 152},{oy + 70} C{ox + 158},{oy + 150} {ox + 150},{oy + 220} {ox + 128},{oy + 288}'
        vein(s, ceph)
        vein(s, bas)
        if k == 0:
            # median cubital: from cephalic below the crease up and across to basilic above it
            vein(s, f'M{ox + 44},{oy + 196} C{ox + 80},{oy + 170} {ox + 120},{oy + 140} {ox + 153},{oy + 118}', 6.5)
            labels = [((ox + 98, oy + 157), 'Median cubital', '1st choice'),
                      ((ox + 40, oy + 92), 'Cephalic', '2nd choice'),
                      ((ox + 154, oy + 205), 'Basilic', '3rd: last choice')]
        else:
            # median antebrachial splitting into median cephalic and median basilic
            vein(s, f'M{ox + 98},{oy + 288} C{ox + 98},{oy + 250} {ox + 98},{oy + 215} {ox + 98},{oy + 196}', 5.5)
            vein(s, f'M{ox + 98},{oy + 196} C{ox + 80},{oy + 175} {ox + 60},{oy + 150} {ox + 41},{oy + 128}', 5.5)
            vein(s, f'M{ox + 98},{oy + 196} C{ox + 116},{oy + 175} {ox + 136},{oy + 150} {ox + 154},{oy + 124}', 5.5)
            labels = [((ox + 98, oy + 240), 'Median vein', 'center of the M'),
                      ((ox + 72, oy + 100), 'Median cephalic', '', (ox + 66, oy + 158)),
                      ((ox + 112, oy + 120), 'Median basilic', 'last choice', (ox + 128, oy + 158)),
                      ((ox + 40, oy + 44), 'Cephalic', ''),
                      ((ox + 155, oy + 232), 'Basilic', 'last choice')]
        for lab in labels:
            (px, py), name, rank = lab[:3]
            wbox = max(text_width(name, 8, True), text_width(rank, 7.5) if rank else 0) + 8
            hbox = 12 + (9 if rank else 0)
            bx, by = px - wbox / 2, py - hbox / 2
            if len(lab) == 4:
                tx, ty = lab[3]
                s.line(px, by + hbox, tx, ty, stroke=INK, sw=0.8)
                s.add(f'<circle cx="{tx}" cy="{ty}" r="2" fill="{INK}"/>')
            s.rect(bx, by, wbox, hbox, fill='#ffffff', stroke='#1f4f9e', rx=3, sw=0.7,
                   extra=' fill-opacity="0.93"')
            s.text(px, by + 9.5, name, 8, bold=True, anchor='middle')
            if rank:
                bold_rank = rank.startswith('1st')
                s.text(px, by + 18.5, rank, 7.5, bold=bold_rank,
                       fill=(SAFE if bold_rank else (WARN if 'last' in rank else INK)), anchor='middle')
        s.line(ox + 157, oy + 150, ox + 174, oy + 150, stroke='#b08a70', sw=0.8, extra=' stroke-dasharray="3,2"')
        s.lines(ox + 176, oy + 148, ['elbow', 'crease'], 7, 8, fill=MUTED, italic=True)
        s.text(ox + 97, oy - 3, 'right arm, palm up', 7.5, fill=MUTED, anchor='middle')
    y = 354
    s.rect(6, y, W - 12, H - y - 6, fill='#fff8e6', stroke='#d9b25c')
    yy = s.para(14, y + 13, 'Why the little-finger side ranks last: the brachial artery and the median '
                'nerve run close beneath the basilic vein, so a puncture there risks nerve and artery injury '
                'and is more painful. Veins vary from person to person: palpate before choosing, and follow '
                'your facility\'s procedure.', W - 28, 7.5)
    assert yy < H
    s.save('f03-antecubital-veins.svg')


# ---------------------------------------------------------------- F3 dorsal hand veins
def f4():
    W, H = 400, 456
    s = Svg(W, H, 'F3. Back of the right hand with the dorsal metacarpal veins joining the dorsal venous '
            'network, which drains to the cephalic vein on the thumb side and the basilic vein on the '
            'little-finger side, and the no-draw zones at the wrist. Original drawing')
    ox, oy = 112, 16
    # hand outline (dorsal view, right hand: thumb on the viewer's left)
    s.add(f'<path d="M{ox + 62},{oy + 380} L{ox + 60},{oy + 250} C{ox + 40},{oy + 230} {ox + 20},{oy + 200} '
          f'{ox + 2},{oy + 160} C{ox - 6},{oy + 140} {ox + 6},{oy + 128} {ox + 20},{oy + 140} '
          f'L{ox + 44},{oy + 168} L{ox + 44},{oy + 90} C{ox + 44},{oy + 80} {ox + 52},{oy + 70} {ox + 58},{oy + 70} '
          f'L{ox + 58},{oy + 20} C{ox + 58},{oy + 6} {ox + 78},{oy + 6} {ox + 78},{oy + 20} L{ox + 80},{oy + 68} '
          f'L{ox + 84},{oy + 8} C{ox + 84},{oy - 6} {ox + 106},{oy - 6} {ox + 106},{oy + 8} L{ox + 106},{oy + 68} '
          f'L{ox + 110},{oy + 16} C{ox + 110},{oy + 2} {ox + 130},{oy + 2} {ox + 130},{oy + 16} L{ox + 130},{oy + 76} '
          f'L{ox + 136},{oy + 40} C{ox + 136},{oy + 28} {ox + 154},{oy + 28} {ox + 154},{oy + 40} '
          f'L{ox + 152},{oy + 120} C{ox + 156},{oy + 170} {ox + 150},{oy + 220} {ox + 140},{oy + 250} '
          f'L{ox + 138},{oy + 380} Z" fill="#f6e3d3" stroke="#8a6a55" stroke-width="1"/>')
    # metacarpal veins from the finger webs down to the network
    for x1, x2, y2 in [(80, 76, 181), (106, 102, 182), (130, 124, 176)]:
        vein(s, f'M{ox + x1},{oy + 84} C{ox + x1},{oy + 110} {ox + x2},{oy + 140} {ox + x2},{oy + y2}', 3.2)
    # network arch
    vein(s, f'M{ox + 34},{oy + 170} C{ox + 60},{oy + 186} {ox + 120},{oy + 186} {ox + 146},{oy + 158}', 3.6)
    # cephalic (thumb side) and basilic (little-finger side) leaving the wrist
    vein(s, f'M{ox + 40},{oy + 172} C{ox + 56},{oy + 220} {ox + 66},{oy + 260} {ox + 70},{oy + 380}', 4)
    vein(s, f'M{ox + 144},{oy + 162} C{ox + 138},{oy + 220} {ox + 134},{oy + 260} {ox + 130},{oy + 380}', 4)

    def callout(px, py, tx, ty, lines, anchor='start'):
        s.line(px, py, tx + (-3 if anchor == 'start' else 3), ty - 3, stroke=MUTED, sw=0.7)
        s.add(f'<circle cx="{px}" cy="{py}" r="1.8" fill="{INK}"/>')
        s.lines(tx, ty, lines, 8, 9.5, anchor=anchor)
    callout(ox + 102, oy + 120, ox + 186, 96, ['Dorsal metacarpal', 'veins'])
    callout(ox + 112, oy + 181, ox + 186, 176, ['Dorsal venous', 'network'])
    callout(ox + 137, oy + 250, ox + 186, 250, ['Basilic vein', '(little-finger side)'])
    callout(ox + 52, oy + 212, ox - 8, 214, ['Cephalic vein', '(thumb side)'], anchor='end')
    s.text(ox - 8, 150, 'Thumb', 7.5, fill=MUTED, anchor='end')
    # no-draw zone: thumb side of the wrist up to mid-forearm (hatched red, outlined)
    s.add('<defs><pattern id="nodraw" width="5" height="5" patternUnits="userSpaceOnUse" '
          'patternTransform="rotate(-45)"><rect width="5" height="5" fill="#f6d0c8"/>'
          f'<line x1="0" y1="0" x2="0" y2="5" stroke="{WARN}" stroke-width="1.6"/></pattern></defs>')
    s.add(f'<path d="M{ox + 60},{oy + 244} L{ox + 84},{oy + 244} L{ox + 86},{oy + 380} L{ox + 62},{oy + 380} Z" '
          f'fill="url(#nodraw)" fill-opacity="0.85" stroke="{WARN}" stroke-width="1" stroke-dasharray="3,2"/>')
    s.line(ox + 61, oy + 312, ox - 4, 312, stroke=WARN, sw=0.8)
    s.text(ox - 8, 300, 'NO-DRAW ZONE', 8, bold=True, fill=WARN, anchor='end')
    s.lines(ox - 8, 310, ['thumb side of the', 'wrist up to mid-', 'forearm (nerve risk)'], 7.5, 9.5, anchor='end')
    s.text(ox + 100, oy + 391, 'drawing ends at mid-forearm', 7, fill=MUTED, anchor='middle', italic=True)
    s.text(ox + 100, 8, 'back of right hand', 7.5, fill=MUTED, anchor='middle')
    s.rect(6, 416, W - 12, 34, fill='#fff8e6', stroke='#d9b25c')
    s.para(14, 429, 'Hand veins are an alternative when arm veins are not suitable. Do not draw from the palm '
           'side of the wrist or from the thumb side of the wrist up to mid-forearm (nerve injury risk). '
           'Hand veins are small, so a winged set is often used.', W - 28, 7.5)
    s.save('f04-dorsal-hand-veins.svg')


# ---------------------------------------------------------------- F13 heel stick
def f5():
    W, H = 400, 404
    s = Svg(W, H, 'F13. Sole of an infant foot showing the two heel-stick safe zones on the big-toe side and '
            'little-toe side edges of the heel, bounded by imaginary lines, and the areas to avoid. Original '
            'drawing; facts from U.S. newborn-screening procedures and the WHO guideline')
    s.add('<defs><pattern id="hatch" width="5" height="5" patternUnits="userSpaceOnUse" '
          'patternTransform="rotate(45)"><rect width="5" height="5" fill="#bfe3c9"/>'
          '<line x1="0" y1="0" x2="0" y2="5" stroke="#2f7d4f" stroke-width="1.6"/></pattern></defs>')
    ox, oy = 110, 14
    # foot sole outline (plantar view), toes at top, big toe on the viewer's left
    foot = (f'M{ox + 30},{oy + 60} C{ox + 20},{oy + 120} {ox + 30},{oy + 170} {ox + 38},{oy + 200} '
            f'C{ox + 44},{oy + 230} {ox + 20},{oy + 270} {ox + 34},{oy + 300} '
            f'C{ox + 50},{oy + 335} {ox + 120},{oy + 335} {ox + 134},{oy + 300} '
            f'C{ox + 146},{oy + 270} {ox + 140},{oy + 220} {ox + 144},{oy + 180} '
            f'C{ox + 150},{oy + 130} {ox + 150},{oy + 90} {ox + 140},{oy + 60} '
            f'C{ox + 120},{oy + 40} {ox + 50},{oy + 40} {ox + 30},{oy + 60} Z')
    s.add(f'<path d="{foot}" fill="#f6e3d3" stroke="#8a6a55" stroke-width="1.1"/>')
    # toes
    toes = [(ox + 42, oy + 34, 15, 19), (ox + 70, oy + 26, 10, 12), (ox + 92, oy + 26, 9, 11),
            (ox + 112, oy + 32, 8, 10), (ox + 130, oy + 42, 7, 9)]
    for cx, cy, rx, ry in toes:
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#f6e3d3" stroke="#8a6a55" stroke-width="1"/>')
    # imaginary lines: from the middle of the big toe, and from between the 4th and 5th toes, back to the heel
    l1 = ox + 42
    l2 = ox + 121
    s.line(l1, oy + 50, l1, oy + 326, stroke='#333', sw=0.9, extra=' stroke-dasharray="4,3"')
    s.line(l2, oy + 50, l2, oy + 326, stroke='#333', sw=0.9, extra=' stroke-dasharray="4,3"')
    # safe zones: heel portions outside the lines (bottom of the foot, heel region y >= oy+262)
    s.add(f'<clipPath id="footclip"><path d="{foot}"/></clipPath>')
    s.add(f'<rect x="{ox}" y="{oy + 262}" width="{l1 - ox}" height="80" fill="url(#hatch)" '
          f'clip-path="url(#footclip)"/>')
    s.add(f'<rect x="{l2}" y="{oy + 262}" width="{ox + 160 - l2}" height="80" fill="url(#hatch)" '
          f'clip-path="url(#footclip)"/>')
    # avoid zones: center of heel and arch, marked with X and text
    s.text(ox + 82, oy + 300, 'AVOID', 8, bold=True, fill=WARN, anchor='middle')
    s.text(ox + 82, oy + 310, 'center of heel', 7.5, fill=WARN, anchor='middle')
    s.text(ox + 84, oy + 190, 'AVOID', 8, bold=True, fill=WARN, anchor='middle')
    s.text(ox + 84, oy + 200, 'arch', 7.5, fill=WARN, anchor='middle')

    def callout(px, py, tx, ty, lines, anchor, fill=INK, bold_first=True):
        s.line(px, py, tx + (4 if anchor == 'end' else -4), ty - 3, stroke=MUTED, sw=0.7)
        s.add(f'<circle cx="{px}" cy="{py}" r="1.8" fill="{INK}"/>')
        for i, ln in enumerate(lines):
            s.text(tx, ty + i * 9.5, ln, 8 if i == 0 else 7.5, bold=(bold_first and i == 0), fill=fill, anchor=anchor)
    callout(ox + 30, oy + 292, ox - 14, oy + 276, ['SAFE ZONE', 'big-toe side', '(medial)'], 'end', SAFE)
    callout(ox + 134, oy + 292, ox + 176, oy + 276, ['SAFE ZONE', 'little-toe side', '(lateral)'], 'start', SAFE)
    callout(l1, oy + 120, ox - 14, oy + 110, ['Line back from the', 'middle of the big toe'], 'end',
            bold_first=False)
    callout(l2, oy + 120, ox + 176, oy + 110, ['Line back from between', 'the 4th and 5th toes'], 'start',
            bold_first=False)
    callout(ox + 100, oy + 326, ox + 176, oy + 344, ['AVOID: back curve', 'of the heel'], 'start', WARN)
    s.text(ox + 84, 10, 'sole of left foot', 7.5, fill=MUTED, anchor='middle')
    s.rect(6, H - 30, W - 12, 24, fill='#fff8e6', stroke='#d9b25c')
    s.para(14, H - 15, 'Puncture no deeper than 2.0 mm. Wipe away the first drop of blood. '
           'Safe zones are shown hatched.', W - 28, 7.5)
    s.save('f05-heel-stick-zones.svg')


# ---------------------------------------------------------------- F12 finger stick
def f6():
    W, H = 468, 256
    s = Svg(W, H, 'F12. Finger-stick site: middle or ring finger, palm side of the fingertip pad, with the '
            'lancet cut made across the fingerprint lines so the drop beads up. Original drawing')
    # left: palm-up hand with recommended fingers marked
    ox, oy = 18, 18
    fingers = [  # x, top, width, height, label, ok
        (ox + 36, oy + 76, 22, 70, 'Thumb', False), (ox + 48, oy + 20, 20, 104, 'Index', False),
        (ox + 72, oy + 6, 21, 118, 'Middle', True), (ox + 97, oy + 16, 20, 108, 'Ring', True),
        (ox + 121, oy + 40, 18, 84, 'Little', False)]
    s.rect(ox + 44, oy + 118, 98, 96, fill='#f6e3d3', stroke='#8a6a55', rx=18, sw=1)
    for x, t, w, h, name, ok in fingers:
        if name == 'Thumb':
            s.add(f'<rect x="{x}" y="{t}" width="{w}" height="{h}" rx="10" fill="#f6e3d3" stroke="#8a6a55" '
                  f'stroke-width="1" transform="rotate(-28 {x + w / 2} {t + h})"/>')
        else:
            s.rect(x, t, w, h, fill='#f6e3d3', stroke='#8a6a55', rx=10, sw=1)
        if ok:
            s.add(f'<circle cx="{x + w / 2 + 2.5}" cy="{t + 13}" r="4" fill="{SAFE}"/>')
    s.text(ox + 92, oy + 232, 'Palm side, left hand', 7.5, fill=MUTED, anchor='middle')
    # labels
    s.text(ox + 152, oy + 20, 'USE', 8, bold=True, fill=SAFE)
    s.lines(ox + 152, oy + 30, ['middle or ring finger', '(dot = puncture site)'], 7.5, 9.5)
    s.text(ox + 152, oy + 62, 'AVOID', 8, bold=True, fill=WARN)
    s.lines(ox + 152, oy + 72, ['thumb', 'index finger (calluses)', 'little finger (thin tissue)'], 7.5, 9.5)
    # right: close-up of fingertip with whorls and the cut
    cx, cy = 330, 112
    s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="56" ry="78" fill="#f6e3d3" stroke="#8a6a55" stroke-width="1.1"/>')
    for i in range(1, 7):
        s.add(f'<ellipse cx="{cx - 2}" cy="{cy - 8}" rx="{6 + i * 6.8}" ry="{9 + i * 8.8}" fill="none" '
              f'stroke="#c49a7e" stroke-width="0.8"/>')
    # cut across the whorl lines, on the pad slightly off center
    px, py = cx + 20, cy + 6
    s.line(px - 12, py, px + 12, py, stroke=BLOOD, sw=3)
    s.add(f'<circle cx="{px + 4}" cy="{py + 9}" r="5" fill="{BLOOD}"/>')
    s.text(cx, 26, 'Fingertip pad, close-up', 8.5, bold=True, anchor='middle')
    s.line(px + 13, py, 396, 118, stroke=MUTED, sw=0.7)
    s.add(f'<circle cx="{px + 13}" cy="{py}" r="1.6" fill="{INK}"/>')
    s.text(398, 112, 'CUT ACROSS', 8, bold=True, fill=BLOOD)
    s.lines(398, 122, ['the print lines:', 'the drop beads up'], 7.5, 9.5)
    s.line(cx + 37, cy - 52, 396, 58, stroke=MUTED, sw=0.7)
    s.add(f'<circle cx="{cx + 37}" cy="{cy - 52}" r="1.6" fill="{INK}"/>')
    s.lines(398, 56, ['Print lines', '(whorls)'], 7.5, 9.5)
    s.rect(206, 210, W - 212, 34, fill='#fff8e6', stroke='#d9b25c')
    s.para(214, 223, 'Palm side of the fingertip, not the very tip or the side edge. A cut along the lines '
           'lets blood run down the finger. Wipe away the first drop.', W - 228, 7.5)
    s.save('f06-finger-stick.svg')


# ---------------------------------------------------------------- F11 bevel and angle
def f7():
    import math
    W, H = 468, 240
    s = Svg(W, H, 'F11. Side view of a needle entering the skin bevel up at an angle between 15 and 30 degrees '
            'and reaching a vein, with a close-up of the bevel. Original drawing')
    skin_y, vtop, vbot = 112, 152, 174
    s.rect(0, skin_y, 332, 82, fill='#f3dcc8', stroke='none', rx=0)
    s.line(0, skin_y, 332, skin_y, stroke='#8a6a55', sw=1.2)
    s.text(4, skin_y - 4, 'Skin surface', 7.5, fill=MUTED)
    s.rect(0, vtop, 332, vbot - vtop, fill='#5b8fd6', stroke='#1f4f9e', rx=0, sw=1)
    s.text(10, vtop + 14, 'Vein', 8, bold=True, fill='#ffffff')
    ang = math.radians(22)
    ex, ey = 200, skin_y
    depth = vtop + 6 - skin_y
    tipx, tipy = ex + depth / math.tan(ang), vtop + 6
    bx, by = ex - 150 * math.cos(ang), ey - 150 * math.sin(ang)
    # reference rays and arc
    for deg in (15, 30):
        a = math.radians(deg)
        rx_, ry_ = ex - 150 * math.cos(a), ey - 150 * math.sin(a)
        s.line(ex, ey, rx_, ry_, stroke=ACCENT, sw=0.8, extra=' stroke-dasharray="4,3"')
        s.text(rx_ - 3, ry_ + 3, f'{deg}\u00b0', 8.5, bold=True, fill=ACCENT, anchor='end')
    r = 100
    a15, a30 = math.radians(15), math.radians(30)
    s.add(f'<path d="M{ex - r * math.cos(a15):.1f},{ey - r * math.sin(a15):.1f} A{r},{r} 0 0 1 '
          f'{ex - r * math.cos(a30):.1f},{ey - r * math.sin(a30):.1f}" fill="none" stroke="{ACCENT}" stroke-width="1.6"/>')
    # needle and holder
    s.add(f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{tipx:.1f}" y2="{tipy:.1f}" stroke="#6f7881" stroke-width="3.2"/>')
    hx, hy = bx - 40 * math.cos(ang), by - 40 * math.sin(ang)
    s.add(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#4a6fa5" stroke-width="13"/>')
    s.text(hx + 2, hy - 10, 'Tube holder', 7.5, fill=MUTED)
    s.text(ex + 14, skin_y - 22, 'Entry point', 7.5, fill=MUTED)
    s.line(ex + 12, skin_y - 20, ex + 2, skin_y - 2, stroke=MUTED, sw=0.6)
    # thumb anchoring below (distal to) the site
    tx = ex - 74
    s.add(f'<ellipse cx="{tx}" cy="{skin_y - 5}" rx="20" ry="7" fill="#e8c4a8" stroke="#8a6a55" stroke-width="0.9"/>')
    s.text(tx, skin_y + 14, 'Thumb pulls the skin taut', 7.5, fill=INK, anchor='middle')
    s.text(tx, skin_y + 23.5, 'below the site', 7.5, fill=INK, anchor='middle')
    # close-up of bevel
    s.rect(342, 6, 120, 188, fill=PANEL, stroke=PANEL_EDGE)
    s.text(402, 22, 'Close-up: bevel up', 8.5, bold=True, anchor='middle')
    s.add('<path d="M350,92 L414,92 L452,104 L350,104 Z" fill="#a3abb3" stroke="#3c4650" stroke-width="0.8"/>')
    s.add('<ellipse cx="433" cy="97.8" rx="15" ry="2.6" transform="rotate(17.5 433 97.8)" fill="#2b333b"/>')
    s.arrow([(432, 62), (432, 90)], stroke=WARN, sw=1.1)
    s.lines(432, 46, ['bevel opening', 'faces up'], 7.5, 9, fill=WARN, anchor='middle')
    s.lines(352, 124, ['The slanted face of', 'the needle tip, with', 'its opening, faces', 'up, away from the', 'arm, as it goes in.'], 7.5, 9.5)
    s.rect(6, 202, W - 12, 32, fill='#fff8e6', stroke='#d9b25c')
    s.para(14, 215, 'Insert bevel up at 15 to 30 degrees in one quick, smooth motion, then follow the line of the '
           'vein. The WHO guideline states the angle as 30 degrees or less. Follow your facility\'s procedure.',
           W - 28, 7.5)
    s.save('f07-bevel-angle.svg')


# ---------------------------------------------------------------- F4 centrifuged tubes
def f8():
    W, H = 400, 300
    s = Svg(W, H, 'F4. Two spun tubes compared: an anticoagulant tube separating into plasma, a buffy coat '
            'and red cells, and a gel serum tube separating into serum, gel and clot. Original drawing')

    def spun(x, y, layers, title, cap, cap_label):
        w, h = 46, 220
        s.text(x + w / 2, y - 18, title[0], 8.5, bold=True, anchor='middle')
        s.text(x + w / 2, y - 8, title[1], 7.5, fill=MUTED, anchor='middle')
        s.rect(x - 3, y, w + 6, 16, fill=CAP[cap], stroke='#333', rx=2, sw=0.8)
        s.text(x + w + 8, y + 11, cap_label, 7.5, bold=True)
        yy = y + 16
        s.add(f'<path d="M{x},{yy} L{x},{yy + h - w / 2} A{w / 2},{w / 2} 0 0 0 {x + w},{yy + h - w / 2} '
              f'L{x + w},{yy} Z" fill="#fbfbfb" stroke="#555" stroke-width="0.8"/>')
        top = yy + 14
        out = []
        for frac, color, label in layers:
            hh = (h - 14) * frac
            out.append((top, hh, label))
            s.add(f'<clipPath id="c{int(x)}{int(top)}"><path d="M{x + 0.8},{yy} L{x + 0.8},{yy + h - w / 2} '
                  f'A{w / 2 - 0.8},{w / 2 - 0.8} 0 0 0 {x + w - 0.8},{yy + h - w / 2} L{x + w - 0.8},{yy} Z"/></clipPath>')
            s.add(f'<rect x="{x}" y="{top:.1f}" width="{w}" height="{hh + 30 if frac == layers[-1][0] else hh:.1f}" '
                  f'fill="{color}" clip-path="url(#c{int(x)}{int(top)})"/>')
            top += hh
        return out
    a = spun(70, 40, [(0.55, '#f2d98c', 'p'), (0.02, '#f7f7f2', 'b'), (0.43, BLOOD, 'r')],
             ('Anticoagulant tube, spun', 'dark green (no-gel) tubes separate the same way'), 'lavender', 'Lavender cap')
    b = spun(250, 40, [(0.50, '#f2d98c', 's'), (0.06, '#e2ddc6', 'g'), (0.44, '#8c1218', 'c')],
             ('Gel serum tube, clotted then spun', 'clot activator and gel, no anticoagulant'), 'gold', 'Gold cap')

    def lab(px, py, tx, ty, lines, anchor):
        s.line(px, py, tx + (3 if anchor == 'end' else -3), ty - 3, stroke=MUTED, sw=0.7)
        s.add(f'<circle cx="{px}" cy="{py}" r="1.8" fill="{INK}"/>')
        for i, ln in enumerate(lines):
            s.text(tx, ty + i * 9.5, ln, 8 if i == 0 else 7.5, bold=(i == 0), anchor=anchor)
    pt, ph, _ = a[0]
    bt, bh, _ = a[1]
    rt, rh, _ = a[2]
    lab(90, pt + ph / 2, 60, pt + ph / 2 - 10, ['PLASMA', 'about 55%', 'liquid that still', 'has fibrinogen'], 'end')
    lab(92, bt + bh / 2, 60, bt + bh / 2 + 18, ['BUFFY COAT', 'thin layer: white', 'cells, platelets'], 'end')
    lab(92, rt + rh / 2, 60, rt + rh / 2 + 10, ['RED CELLS', 'about 45%'], 'end')
    st, sh, _ = b[0]
    gt, gh, _ = b[1]
    ct, ch, _ = b[2]
    lab(276, st + sh / 2, 306, st + sh / 2 - 10, ['SERUM', 'liquid left after', 'clotting; fibrinogen', 'used up in the clot'], 'start')
    lab(278, gt + gh / 2, 306, gt + gh / 2 + 6, ['GEL BARRIER', 'separates serum', 'from cells'], 'start')
    lab(278, ct + ch / 2, 306, ct + ch / 2 + 10, ['CLOT', 'cells trapped', 'in fibrin'], 'start')
    s.save('f08-centrifuged-tubes.svg')


# ---------------------------------------------------------------- F6 chain of infection
def f9():
    import math
    W, H = 468, 302
    s = Svg(W, H, 'F6. Chain of infection as six linked steps in a loop, each with a phlebotomy example '
            'and one way to break the link. Original drawing')
    links = [
        ('Infectious agent', 'e.g. hepatitis B virus, HIV, bacteria', 'Break it: clean and disinfect'),
        ('Reservoir', 'infected person, soiled surface', 'Break it: clean work surfaces'),
        ('Portal of exit', 'blood, body fluids, a cough', 'Break it: cover wounds, contain spills'),
        ('Mode of transmission', 'hands, needlestick, droplets', 'Break it: hand hygiene, safety needles'),
        ('Portal of entry', 'broken skin, eyes, mouth', 'Break it: gloves, face protection'),
        ('Susceptible host', 'anyone without immunity', 'Break it: hepatitis B vaccine'),
    ]
    cx, cy, R = W / 2, 150, 120
    bw, bh = 160, 48
    pos = []
    for i in range(6):
        a = math.radians(-90 + i * 60)
        pos.append((cx + R * 1.38 * math.cos(a), cy + R * math.sin(a)))
    # ring
    s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{R * 1.38}" ry="{R}" fill="none" stroke="{RULE}" stroke-width="7"/>')
    for i in range(6):
        a0 = math.radians(-90 + i * 60 + 20)
        a1 = math.radians(-90 + i * 60 + (31 if i in (2, 5) else 40))
        p0 = (cx + R * 1.38 * math.cos(a0), cy + R * math.sin(a0))
        p1 = (cx + R * 1.38 * math.cos(a1), cy + R * math.sin(a1))
        s.arrow([p0, p1], stroke=ACCENT, sw=1.6, head=6)
    for i, ((x, y), (name, ex, brk)) in enumerate(zip(pos, links)):
        s.rect(x - bw / 2, y - bh / 2, bw, bh, fill='#ffffff', stroke=ACCENT, rx=10, sw=1.2)
        s.badge(x - bw / 2 + 11, y - bh / 2 + 11, i + 1, r=7.5)
        s.text(x - bw / 2 + 22, y - bh / 2 + 14, name, 8.5, bold=True)
        s.text(x - bw / 2 + 8, y - bh / 2 + 27, ex, 7.5, fill=MUTED)
        s.text(x - bw / 2 + 8, y - bh / 2 + 39, brk, 7.5, fill=SAFE, bold=True)
    s.text(cx, cy - 4, 'Infection spreads only', 8.5, bold=True, anchor='middle')
    s.text(cx, cy + 8, 'when every link holds.', 8.5, bold=True, anchor='middle')
    s.text(cx, cy + 22, 'Break any one link to stop it.', 7.5, fill=MUTED, anchor='middle')
    s.save('f09-chain-of-infection.svg')


# ---------------------------------------------------------------- F7 PPE
def f10():
    W, H = 468, 300
    s = Svg(W, H, 'F7. Order for putting on and taking off personal protective equipment, paraphrased from '
            'the CDC sequence, with hand hygiene after removal. Original drawing')
    on = [('Gown', 'covers neck to knees; tie at neck and waist'),
          ('Mask or respirator', 'fit the nose band; snug under the chin'),
          ('Goggles or face shield', 'adjust to fit over the eyes'),
          ('Gloves', 'pull cuffs over the gown wrists')]
    off = [('Gloves', 'outside is contaminated; peel off inside out'),
           ('Goggles or face shield', 'handle by the band or ear pieces'),
           ('Gown', 'touch only the inside; roll it up inside out'),
           ('Mask or respirator', 'ties or bands only; respirator after leaving the room'),
           ('Hand hygiene', 'wash or use hand sanitizer right away')]

    def column(x, title, items, color):
        s.rect(x, 6, 220, 22, fill=color, stroke=color, rx=4)
        s.text(x + 110, 21, title, 9, bold=True, fill='#ffffff', anchor='middle')
        y = 38
        for i, (name, note) in enumerate(items):
            fill = '#eaf5ee' if name == 'Hand hygiene' else PANEL
            s.rect(x, y, 220, 40, fill=fill)
            s.badge(x + 15, y + 20, i + 1, r=9, fill=color)
            s.text(x + 32, y + 17, name, 9, bold=True)
            s.text(x + 32, y + 30, note, 7.5, fill=MUTED)
            if i < len(items) - 1:
                s.arrow([(x + 110, y + 41), (x + 110, y + 49)], stroke=color, sw=1.2, head=4)
            y += 50
        return y
    column(10, 'PUTTING ON (donning)', on, ACCENT)
    yb = column(238, 'TAKING OFF (doffing)', off, WARN)
    s.rect(10, 244, 220, 42, fill='#fff8e6', stroke='#d9b25c')
    s.para(18, 257, 'Clean your hands between steps whenever they become contaminated. CDC also describes '
           'removing the gown and gloves together. Follow your facility\'s procedure.', 204, 7.5)
    assert yb <= H
    s.save('f10-ppe-sequence.svg')


# ---------------------------------------------------------------- F5 hemostasis
def f12():
    W, H = 468, 170
    s = Svg(W, H, 'F5. Hemostasis in the four stages used in phlebotomy texts: vascular phase, platelet '
            'phase, coagulation phase ending in a fibrin clot, and fibrinolysis after the vessel heals. '
            'Original drawing')
    steps = [('Vascular phase', 'The injured vessel constricts (spasm) to slow blood loss.'),
             ('Platelet phase', 'Platelets stick to the torn wall and to each other, forming a plug.'),
             ('Coagulation phase', 'A cascade of clotting factors ends in a stable fibrin clot.'),
             ('Fibrinolysis', 'Once the vessel heals, plasmin breaks the clot down.')]
    pw, gap = 106, 10
    wall = '#b03a2e'
    for i, (name, note) in enumerate(steps):
        x = 6 + i * (pw + gap)
        s.rect(x, 6, pw, 142)
        s.badge(x + 12, 18, i + 1, r=7.5)
        s.text(x + 24, 21, name, 8.5 if i != 2 else 8, bold=True)
        vy = 44
        narrow = 7 if i == 0 else 0
        top, bot = vy + narrow, vy + 56 - narrow
        s.rect(x + 8, top, pw - 16, bot - top, fill='#f6c9c4', stroke='none', rx=0)
        if i < 3:
            s.line(x + 8, top, x + 46, top, stroke=wall, sw=4)
            s.line(x + 62, top, x + pw - 8, top, stroke=wall, sw=4)
        else:   # healed wall
            s.line(x + 8, top, x + pw - 8, top, stroke=wall, sw=4)
        s.line(x + 8, bot, x + pw - 8, bot, stroke=wall, sw=4)
        for cx, cy in [(22, 22), (40, 36), (74, 28), (88, 40), (58, 44)]:
            s.add(f'<ellipse cx="{x + cx}" cy="{vy + cy}" rx="5" ry="3" fill="{BLOOD}"/>')
        if i == 0:
            s.arrow([(x + 54, vy - 4), (x + 54, top + 1)], stroke=WARN, sw=1, head=3.5)
            s.arrow([(x + 54, vy + 62), (x + 54, bot - 1)], stroke=WARN, sw=1, head=3.5)
        if i in (1, 2):
            for k in range(6):
                s.add(f'<ellipse cx="{x + 48 + (k % 3) * 5}" cy="{top - 2 + (k // 3) * 5}" rx="3.2" ry="2.2" '
                      f'fill="#e8b84a" stroke="#8a6a20" stroke-width="0.5"/>')
        if i == 2:
            for k in range(5):
                s.line(x + 40 + k * 4, top - 8, x + 52 + k * 3, top + 10, stroke='#4a3a1a', sw=0.8)
                s.line(x + 68 - k * 4, top - 8, x + 50 - k * 2, top + 10, stroke='#4a3a1a', sw=0.8)
            s.add(f'<ellipse cx="{x + 55}" cy="{top + 6}" rx="4" ry="2.5" fill="{BLOOD}"/>')
        if i == 3:
            for k in range(4):   # fibrin fragments breaking up
                s.line(x + 42 + k * 7, top - 9, x + 45 + k * 7, top - 4, stroke='#4a3a1a', sw=0.8,
                       extra=' stroke-dasharray="1.5,1.5"')
        s.para(x + 7, 120, note, pw - 14, 7.5)
        if i < 3:
            s.arrow([(x + pw + 1, 70), (x + pw + gap - 1, 70)], stroke=ACCENT, sw=1.2, head=4)
    s.text(8, 162, 'Some physiology sources group or split these stages differently.', 7.5, fill=MUTED,
           italic=True)
    s.save('f12-hemostasis.svg')


# ---------------------------------------------------------------- F8 gauge
def f13():
    W, H = 468, 230
    s = Svg(W, H, 'F8. Needle gauge compared with outer diameter drawn to scale: a higher gauge number '
            'means a thinner needle, with typical uses. Original drawing')
    data = [(16, 1.651, 'Blood donation'), (18, 1.270, 'Blood donation'),
            (21, 0.819, 'Routine adult draw'), (22, 0.718, 'Adults; also smaller veins'),
            (23, 0.641, 'Winged set: small or fragile veins, children, older adults'),
            (25, 0.514, 'Usually avoided for blood: hemolysis risk')]
    scale = 34  # units per mm
    s.text(6, 14, 'Outer diameter, drawn to the same scale', 8.5, bold=True)
    s.text(462, 14, 'Higher gauge number = thinner needle', 8.5, bold=True, fill=ACCENT, anchor='end')
    colw = 456 / len(data)
    for i, (g, d, use) in enumerate(data):
        cx = 6 + colw * (i + 0.5)
        r = d * scale / 2
        s.add(f'<circle cx="{cx:.1f}" cy="60" r="{r:.1f}" fill="#9aa3ab" stroke="#3c4650" stroke-width="0.8"/>')
        s.text(cx, 104, f'{g} G', 10, bold=True, anchor='middle')
        s.text(cx, 116, f'{d:.2f} mm', 7.5, fill=MUTED, anchor='middle')
        s.lines(cx, 132, wrap(use, 7.5, colw - 6), 7.5, 9.2, anchor='middle')
    s.arrow([(16, 176), (452, 176)], stroke=ACCENT, sw=1.2)
    s.text(16, 190, 'wider needle', 7.5, fill=MUTED)
    s.text(452, 190, 'narrower needle: more risk of hemolysis', 7.5, fill=MUTED, anchor='end')
    s.rect(6, 198, W - 12, 26, fill='#fff8e6', stroke='#d9b25c')
    s.para(14, 211, 'Read the gauge printed on the package; do not rely on hub or cap color. Diameters are '
           'nominal outer sizes.', W - 28, 7.5)
    s.save('f13-needle-gauge.svg')


# ---------------------------------------------------------------- F14 blood culture bottles
def f14():
    W, H = 468, 252
    s = Svg(W, H, 'F14. Blood-culture bottle sequence for a winged set or tube holder compared with a needle '
            'and syringe, with the reason for each and a facility-procedure hedge. Original drawing')
    panels = [
        ('Winged set (butterfly) or tube holder', [('AEROBIC', False), ('ANAEROBIC', True)],
         ['1  Aerobic bottle', '2  Anaerobic bottle', '3  Other tubes, in the usual order of draw'],
         'Why: air in the winged-set tubing enters the first bottle filled. Oxygen does no harm in the '
         'aerobic bottle but would spoil the anaerobic one.'),
        ('Needle and syringe (transfer device)', [('ANAEROBIC', True), ('AEROBIC', False)],
         ['1  Anaerobic bottle', '2  Aerobic bottle', '3  Other tubes, through the transfer device'],
         'Why: this keeps air out of the anaerobic bottle and gives it its full volume. If the draw is '
         'short, the aerobic bottle gets the blood first. Some laboratories fill the aerobic bottle first '
         'with a syringe as well.'),
    ]
    for k, (title, bots, steps, why) in enumerate(panels):
        x = 6 + k * 234
        s.rect(x, 6, 222, 200)
        s.text(x + 111, 22, title, 8.5, bold=True, anchor='middle')
        for j, (l1, striped) in enumerate(bots):
            bx = x + 22 + j * 76
            bottle(s, bx, 34, [l1], striped=striped)
            s.badge(bx - 4, 40, j + 1, r=8)
            if j == 0:
                s.arrow([(bx + 51, 70), (bx + 71, 70)], stroke=ACCENT)
        s.arrow([(x + 149, 70), (x + 172, 70)], stroke=MUTED)
        tube(s, x + 182, 46, 'bottle', w=12, h=34)
        s.text(x + 188, 104, 'tubes', 7.5, fill=MUTED, anchor='middle')
        yy = 112
        for st in steps:
            s.text(x + 12, yy, st, 8, bold=st[0].isdigit())
            yy += 11.5
        s.para(x + 12, yy + 6, why, 198, 7.5, fill=MUTED)
    s.text(18, 220, 'Striped body = anaerobic bottle in this figure (a drawing convention, not a real bottle marking).',
           7.5, fill=MUTED)
    s.para(18, 232, 'Bottle cap colors differ by maker. Read the bottle label. Published procedures differ on '
           'the syringe order: follow your facility\'s procedure.', W - 36, 7.5, fill=MUTED)
    s.save('f14-blood-culture-bottles.svg')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for fn in (f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f12, f13, f14):
        fn()
