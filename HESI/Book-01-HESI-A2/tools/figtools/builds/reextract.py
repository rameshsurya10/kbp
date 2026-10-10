"""Re-extract figures from their round-4 single-slide decks with the
rotation-aware bbox + 0.3in pad + trim/edge check. Prints the offset that
maps old render px -> new trimmed px (same dpi)."""
import json, sys
from pptx import Presentation
from extract_shape import extract_shapes_to_pptx, render, trim_white
PAD_IN = 0.3
JOBS = {  # name: (solo deck, dpi)
    'cell-organelles': ('../round4/cellorganelles_solo.pptx', 300),
    'digestive-tract': ('ext/digestive.pptx', 300),
    'pituitary': ('../round4/pituitary_solo.pptx', 300),
    'cardiac': ('../round4/cardiac_cycle_solo.pptx', 300),
    'lungs-alveoli': ('../round4/lungs_alveoli_solo.pptx', 400),
    'lungs-overview': ('../round4/lungs_overview_solo.pptx', 380),
    'protsynth': ('../round4/proteinsynth_solo2.pptx', 300),
    'skeleton-overview': ('../round4/skeleton_solo.pptx', 380),
}
out = {}
for name in (sys.argv[1:] or JOBS):
    src, dpi = JOBS[name]
    n = len(Presentation(src).slides[0].shapes)
    extract_shapes_to_pptx(src, 0, list(range(n)), f'ext/re_{name}.pptx', pad_emu=int(PAD_IN * 914400))
    png = render(f'ext/re_{name}.pptx', dpi)
    try:
        _, box = trim_white(png, f'ext/re_{name}_trim.png')
    except RuntimeError as e:
        print('EDGE', name, e); continue
    pad = round(PAD_IN * dpi)
    out[name] = (pad - int(box[0]), pad - int(box[1]))
    print(name, 'box', [int(b) for b in box], 'old->new offset', out[name])
json.dump(out, open('ext/reextract_offsets.json', 'w'))
