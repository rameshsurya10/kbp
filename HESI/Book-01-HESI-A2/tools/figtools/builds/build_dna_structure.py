"""dna-structure.png -- Nucleic-acids deck, "DNA and RNA (1)", Group 3.
Round 5: fixed annotate (no leader strikes through its label); labels split
left/right so each leader is short; canvas no wider than the text needs."""
from PIL import Image
from annotate import pad_canvas, draw_labels, proof_crop

im = Image.open('../round4/dnastructure_solo-1.png').convert('RGB')
P = {'backbone': (113, 339), 'basepair': (360, 494)}
for k, (x, y) in P.items():
    proof_crop(im, x, y, f'proof/dna-{k}.png')
canvas, (ox, oy) = pad_canvas(im, left=300, right=230, top=20, bottom=20)
pt = lambda k: (P[k][0] + ox, P[k][1] + oy)
canvas = draw_labels(canvas, [
    {"text": "Sugar-phosphate\nbackbone", "text_xy": (20, 250), "point": pt('backbone')},
    {"text": "Base pair", "text_xy": (300 + im.width + 50, 560), "point": pt('basepair')},
], font_size=34)
canvas.save('final/dna-structure.png')
print('dna', canvas.size, {k: im.getpixel(v) for k, v in P.items()})
