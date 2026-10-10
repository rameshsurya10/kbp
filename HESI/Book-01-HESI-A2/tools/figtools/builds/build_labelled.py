"""Re-render the remaining author-labelled figures with the fixed annotate
(auto leader anchor, leaders under text). Endpoints are the ones the
round-3 re-review verified by crosshair; each is re-proven here."""
from PIL import Image
from annotate import pad_canvas, draw_labels, proof_crop

R4 = '../round4/'


def build(name, src, points, pads, labels, font, shift=(0, 0)):
    """shift: old-render px -> re-extracted (padded, trimmed) px offset."""
    im = Image.open(src if src.startswith('ext/') else R4 + src).convert('RGB')
    points = {k: (x + shift[0], y + shift[1]) for k, (x, y) in points.items()}
    for k, (x, y) in points.items():
        proof_crop(im, x, y, f'proof/{name}-{k}.png')
    canvas, (ox, oy) = pad_canvas(im, **pads)
    labs = [{"text": t, "text_xy": xy, "point": (points[k][0] + ox, points[k][1] + oy)}
            for k, t, xy in labels]
    draw_labels(canvas, labs, font_size=font).save(f'final/{name}.png')
    print(name, canvas.size, {k: im.getpixel(v) for k, v in points.items()})


# skin: vertical strip at x=180 clear of follicles (re-review rows 6-8)
build('skin-layers', 'skinlayers_solo2-1.png',
      {'epidermis': (180, 450), 'dermis': (180, 700), 'hypodermis': (180, 1040)},
      dict(left=480, right=20, top=20, bottom=20),
      [('epidermis', 'Epidermis', (20, 400)), ('dermis', 'Dermis', (20, 670)),
       ('hypodermis', 'Hypodermis\n(subcutaneous fat)', (20, 990))], 34)

build('heart-chambers', 'heart_chambers_solo-1.png',
      {'svc': (195, 220), 'aorta': (490, 110), 'pa': (620, 290), 'ra': (220, 650),
       'rv': (325, 975), 'la': (730, 580), 'lv': (700, 950)},
      dict(left=420, right=420, top=20, bottom=20),
      [('svc', 'Superior vena cava', (20, 190)), ('ra', 'Right atrium', (20, 620)),
       ('rv', 'Right ventricle', (20, 920)), ('aorta', 'Aorta', (1470, 60)),
       ('pa', 'Pulmonary artery', (1470, 260)), ('la', 'Left atrium', (1470, 560)),
       ('lv', 'Left ventricle', (1470, 920))], 36)

build('endocrine-pituitary', 'ext/re_pituitary_trim.png',
      {'infundibulum': (500, 400), 'gland': (500, 800)},
      dict(left=0, right=520, top=0, bottom=0),
      [('infundibulum', 'Infundibulum\n(pituitary stalk)', (1081, 393)),
       ('gland', 'Pituitary gland', (1081, 793))], 38, shift=(13, 13))

build('endocrine-pancreas', 'pancreas_solo-1.png',
      {'pancreas': (500, 250)},
      dict(left=20, right=0, top=140, bottom=0),
      [('pancreas', 'Pancreas', (400, 10))], 48)

build('protein-synthesis', 'ext/re_protsynth_trim.png',
      {'mrna': (700, 1260), 'polypeptide': (1200, 210)},
      dict(left=0, right=0, top=140, bottom=0),
      [('mrna', 'mRNA (codons)', (513, 10)),
       ('polypeptide', 'Growing polypeptide chain', (1093, 10))], 40, shift=(13, -9))
