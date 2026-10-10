"""nephron.png -- Urinary-system deck, slide "Nephron (1)", Picture 5 (WMF).
Round 5: Glomerulus re-pointed onto the capillary tuft inside Bowman's
capsule; Distal convoluted tubule re-pointed onto the coiled segment that
continues from the thick ascending limb; labels via fixed annotate."""
from PIL import Image
from annotate import pad_canvas, draw_labels, proof_crop

SRC = '../round4/nephron_solo2-1.png'
im = Image.open(SRC).convert('RGB')
P = {  # source-pixel endpoints
    'proximal': (380, 52), 'bowmans': (310, 200), 'glomerulus': (286, 288),
    'distal': (664, 300), 'loop': (588, 1182), 'collecting': (925, 1350),
}
for k, (x, y) in P.items():
    proof_crop(im, x, y, f'proof/nephron-{k}.png')
L, T = 520, 20
canvas, (ox, oy) = pad_canvas(im, left=L, right=140, top=T, bottom=20)
pt = lambda k: (P[k][0] + ox, P[k][1] + oy)
labels = [
    {"text": "Proximal convoluted\ntubule", "text_xy": (20, 20), "point": pt('proximal')},
    {"text": "Bowman's capsule", "text_xy": (20, 190), "point": pt('bowmans')},
    {"text": "Glomerulus", "text_xy": (20, 400), "point": pt('glomerulus')},
    {"text": "Distal convoluted\ntubule", "text_xy": (1390, 440), "point": pt('distal')},
    {"text": "Loop of Henle", "text_xy": (20, 1170), "point": pt('loop')},
    {"text": "Collecting duct", "text_xy": (1150, 1450), "point": pt('collecting')},
]
canvas = draw_labels(canvas, labels, font_size=32)
canvas.save('final/nephron.png')
print('nephron', canvas.size, {k: im.getpixel(v) for k, v in P.items()})
