"""meiosis.png -- Genetics deck, slide "Meiosis", shapes 0-5,7-32.
Round 5: re-extracted with the rotation-aware, padded, edge-checked
extractor (round 3's right column was clipped at x=1785); one step badge
per stage in a row ABOVE the art (outside every cell, so no badge can touch
a chromosome); captions in four columns directly under the four art columns."""
from PIL import Image, ImageDraw
from figtext import badge, caption_block

art = Image.open('ext/meiosis_trim.png').convert('RGB')
W, H = art.size
TOP = 100
cols = [198, 703, 1205, 1680]                 # art column centres (px)
bounds = [(15, 440), (470, 940), (975, 1432), (1462, W - 10)]
caps = [
    ("Diploid parent cell", "2 pairs of homologous chromosomes (4 total), not yet replicated."),
    ("Replication and synapsis", "Each chromosome copies itself into two sister chromatids (X shape); homologous pairs come together and swap segments (crossing over)."),
    ("Meiosis I", "Homologous pairs separate; each new cell gets one chromosome from each pair."),
    ("Meiosis II", "Sister chromatids separate, giving four haploid gametes with one set of chromosomes each."),
]
canvas = Image.new('RGB', (W, TOP + H + 420), 'white')
canvas.paste(art, (0, TOP))
d = ImageDraw.Draw(canvas)
bottom = 0
for i, (cx, (x0, x1), (head, body)) in enumerate(zip(cols, bounds, caps), 1):
    badge(d, cx, 48, i, (107, 63, 160))
    bottom = max(bottom, caption_block(d, x0, TOP + H + 30, x1 - x0, f"{i}. {head}", body, 32, 30))
canvas = canvas.crop((0, 0, W, bottom + 20))
canvas.save('final/meiosis.png')
print('meiosis', canvas.size, 'body pt', 30 / (W / 6.9) * 72)
