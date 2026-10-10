"""mitosis.png -- Genetics deck, slide "Mitosis", shapes 0,1,2,4-26.
Round 5: re-extracted with padding + edge check (round 3's art touched the
top and left canvas edges); badges moved OFF the chromatin to each cell's
bounding-box corner and pixel-checked against the art; stage 3 relabelled
"Late prophase" because the art shows condensed rods inside an INTACT
nuclear envelope (N16) -- the envelope has not broken down yet."""
import numpy as np
from PIL import Image, ImageDraw
from figtext import badge, caption_block

art = Image.open('ext/mitosis_trim.png').convert('RGB')
PAD, LEG = 50, 660
W, H = art.size
canvas = Image.new('RGB', (W + 2 * PAD + LEG, H + 2 * PAD), 'white')
canvas.paste(art, (PAD, PAD))
ink = np.asarray(canvas).min(axis=2) < 245           # art pixels, before badges
R = 28
# cell bboxes (trimmed-art px, from scipy.ndimage.label) -> badge at corner
badges = {1: (109, 393), 2: (467, 12), 3: (836, 387), 4: (836, 762),
          5: (467, 1169), 6: (308, 800)}             # 6 = above the daughter pair
d = ImageDraw.Draw(canvas)
for n, (x, y) in badges.items():
    cx, cy = x + PAD, y + PAD
    yy, xx = np.ogrid[:canvas.height, :canvas.width]
    hit = ink[(xx - cx) ** 2 + (yy - cy) ** 2 <= (R + 3) ** 2].sum()
    assert hit == 0, f'badge {n} overlaps art ({hit} px)'
    badge(d, cx, cy, n, (178, 58, 72), R=R)
legend = [
    ("Interphase", "DNA is loosely coiled as chromatin; the nuclear envelope is intact."),
    ("Early prophase", "Chromatin begins to condense into a dense tangle inside the nucleus."),
    ("Late prophase", "Chromosomes are now separate, condensed rods; the nuclear envelope is still present but is about to break down."),
    ("Metaphase", "The envelope is gone; chromosomes line up at the cell's midline on the spindle."),
    ("Anaphase", "Sister chromatids are pulled apart toward opposite poles."),
    ("Telophase", "Two nuclear envelopes re-form and the cell divides into two daughter cells."),
]
y = PAD
x0 = W + 2 * PAD
for i, (head, body) in enumerate(legend, 1):
    y = caption_block(d, x0, y, LEG - 30, f"{i}. {head}", body, 34, 32) + 18
assert y < canvas.height
canvas.save('final/mitosis.png')
print('mitosis', canvas.size, 'body pt', 32 / (canvas.width / 6.9) * 72)
