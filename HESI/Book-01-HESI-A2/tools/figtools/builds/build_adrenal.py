"""endocrine-adrenal.png -- Endocrinology deck, "Kidney with adrenal gland"
group. Round 5: 'Adrenal gland' re-pointed onto the gland body (round 3's
dot was in white space); the group's own blue caption text is cut away
below the art (clean white gap y 1117-1227, no art touched) because it
duplicated the book's figure caption."""
from PIL import Image
from annotate import pad_canvas, draw_labels, proof_crop

im = Image.open('../round4/adrenal_solo-1.png').convert('RGB')
im = im.crop((0, 0, im.width, 1140))          # art ends at y=1116
P = {'adrenal': (580, 150), 'kidney': (350, 700)}
for k, (x, y) in P.items():
    proof_crop(im, x, y, f'proof/adrenal-{k}.png')
canvas, (ox, oy) = pad_canvas(im, left=240, right=300, top=20, bottom=20)
pt = lambda k: (P[k][0] + ox, P[k][1] + oy)
labels = [
    {"text": "Adrenal gland", "text_xy": (240 + im.width + 40, 100), "point": pt('adrenal')},
    {"text": "Kidney", "text_xy": (20, 850), "point": pt('kidney')},
]
canvas = draw_labels(canvas, labels, font_size=38)
canvas.save('final/endocrine-adrenal.png')
print('adrenal', canvas.size, {k: im.getpixel(v) for k, v in P.items()})
