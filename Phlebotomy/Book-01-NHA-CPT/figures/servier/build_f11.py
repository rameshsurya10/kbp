#!/usr/bin/env python3
"""Build F11 (capillary bed and vein valves) from two Servier Medical Art
extractions, with labels added by the author.

Sources (CC BY 4.0, https://smart.servier.com), SMART-Veins.pptx deck:
  originals/servier-veins-capillaries-1.png  slide "Capillaries (1)", shape "Group 3", 300 dpi
  originals/servier-veins-2-valves.png        slide "Veins (2)", shapes "Group 94" + "Group 139", 400 dpi
Both were extracted per shape with tools/figtools/extract_shape.py (no slide
chrome, no logo, not cropped or masked).

Usage (from the book root):  python3 figures/servier/build_f11.py
Writes figures/servier/f11-capillary-bed-vein-valve.png and proof crops in
figures/servier/proofs/.
"""
import pathlib
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
BOOK = HERE.parents[1]
sys.path.insert(0, str(BOOK / 'tools' / 'figtools'))
import annotate  # noqa: E402

SANS = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
SANS_BOLD = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
annotate.FONT_REG = SANS
annotate.FONT_BOLD = SANS_BOLD

ART_H = 1250          # both panels scaled to this height (downscale only)
FONT_PX = 46          # 8.5 pt at the 6.9 in placed width of a 2760 px canvas
TITLE_PX = 54

cap = Image.open(HERE / 'originals' / 'servier-veins-capillaries-1.png').convert('RGB')
val = Image.open(HERE / 'originals' / 'servier-veins-2-valves.png').convert('RGB')
s1, s2 = ART_H / cap.height, ART_H / val.height
assert s1 <= 1 and s2 <= 1, 'never upsample'
cap = cap.resize((round(cap.width * s1), ART_H), Image.LANCZOS)
val = val.resize((round(val.width * s2), ART_H), Image.LANCZOS)

PAD_L, GAP, TOP, BOTTOM = 30, 300, 110, 220
W = PAD_L + cap.width + GAP + val.width + 40
H = TOP + ART_H + BOTTOM
im = Image.new('RGB', (W, H), (255, 255, 255))
cx0, vx0 = PAD_L, PAD_L + cap.width + GAP
im.paste(cap, (cx0, TOP))
im.paste(val, (vx0, TOP))


def cp(x, y):   # capillary-art coordinates (original 1899 x 1426) -> canvas
    return round(cx0 + x * s1), round(TOP + y * s1)


def vp(x, y):   # valve-art coordinates (original 1014 x 1439) -> canvas
    return round(vx0 + x * s2), round(TOP + y * s2)


d = ImageDraw.Draw(im)
title = ImageFont.truetype(SANS_BOLD, TITLE_PX)
d.text((cx0 + 20, 20), 'Capillary bed', font=title, fill=annotate.INK)
d.text((vx0 - 20, 20), 'Vein valves', font=title, fill=annotate.INK)
# "toward the heart" cue for the valve panel (up = toward the heart)
small = ImageFont.truetype(SANS, FONT_PX)
ax = vx0 - 150
d.line([ax, TOP + 560, ax, TOP + 380], fill=annotate.INK, width=6)
d.polygon([(ax - 18, TOP + 395), (ax + 18, TOP + 395), (ax, TOP + 365)], fill=annotate.INK)
d.multiline_text((ax, TOP + 580), 'toward\nthe\nheart', font=small, fill=annotate.INK, spacing=6, align='center', anchor='ma')

base = TOP + ART_H + 40
labels = [
    {'text': 'Arteriole: oxygen-rich\nblood flows in', 'point': cp(120, 920), 'text_xy': (cx0 + 10, base + 30)},
    {'text': 'Capillaries: exchange\nwith the tissues', 'point': cp(1020, 1000), 'text_xy': (cx0 + 560, base + 30)},
    {'text': 'Venule: blood flows\nout toward the veins', 'point': cp(1760, 470), 'text_xy': (cx0 + 1170, base + 30)},
    {'text': 'Open: blood moves\ntoward the heart', 'point': vp(90, 330), 'text_xy': (vx0 - 60, base + 30)},
    {'text': 'Closed: backflow\nis blocked', 'point': vp(820, 345), 'text_xy': (vx0 + 520, base + 30)},
]
annotate.draw_labels(im, labels, font_size=FONT_PX)
out = HERE / 'f11-capillary-bed-vein-valve.png'
im.save(out, dpi=(400, 400))
for i, lab in enumerate(labels):
    annotate.proof_crop(Image.open(out), *lab['point'], HERE / 'proofs' / f'f11-label{i + 1}.png')
print('wrote', out, im.size)
