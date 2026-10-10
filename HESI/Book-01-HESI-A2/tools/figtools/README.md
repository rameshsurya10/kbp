# figtools: Servier figure extraction and labelling

This folder holds the tooling that built `figures/servier/*.png` (Task 6, fix round 4). The rules these tools enforce are in `.superpowers/sdd/CONVENTIONS.md` §9d.

| file | what it does |
|---|---|
| `extract_shape.py` | Extracts chosen shapes from ONE slide of a Servier `.pptx` into a padded single-slide deck, renders it (LibreOffice to PDF, then `pdftoppm`), and trims white borders. It raises an error if any ink touches the canvas edge. |
| `annotate.py` | `draw_labels` draws callout labels: text, a leader line and a dot. `proof_crop` makes the crosshair crop used to prove each label's endpoint. `pad_canvas` adds white margins. |
| `figtext.py` | Step badges and wrapped caption columns (used for mitosis and meiosis). |
| `build_legibility_test.py` | Regenerates `figures/_legibility-test.html` from the files on disk and the `modified` column in SOURCES.md. |
| `builds/` | The round-4 per-figure build scripts, kept for reference. Their inputs (`ext/…`, `../round4/…`) point at a session scratchpad that no longer exists. Re-create those inputs with `extract_shape.py pipeline` before reusing a script. |

Requirements: `python-pptx`, `lxml`, `Pillow`, `numpy`, LibreOffice (`soffice`) and `pdftoppm` (poppler).

## Usage

```bash
# list the shapes on slide 4 (0-based) of a deck
python3 tools/figtools/extract_shape.py list SMART-Neural-cells.pptx 4

# extract shapes 0,2..16 -> padded, edge-checked PNG at 300 dpi
python3 tools/figtools/extract_shape.py pipeline SMART-Neural-cells.pptx 4 0,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16 out/neuron.png 300

# after changing any figure
python3 tools/figtools/build_legibility_test.py
python3 qa/fig_credit_check.py figures/_legibility-test.html --sources figures/SOURCES.md
```

To pick a dpi, compute placed width = min(6.9 in, 9.0 in × w/h). True ppi = pixel width ÷ placed width, and it must be at least 200. Vector art can be re-rendered at a higher dpi. Never upsample a raster.

## Known pitfalls

These bugs have all been hit before. Do not reintroduce them.

1. **Picture shapes drop when XML is copied to a new Presentation.** Do not deep-copy a shape's XML into a fresh `Presentation()`. A `PICTURE` shape's `<a:blip r:embed="rIdN">` resolves only inside the source package's relationships. In a new file the picture silently renders as nothing, with no error. (This dropped the tRNA icons and the polypeptide chain from protein-synthesis.) Always delete shapes in place inside a copy of the source deck.
2. **Slide indices shift when you delete slides inside a loop.** Take one snapshot with `list(p.slides._sldIdLst)` before the loop, and compare against the snapshot's indices. If you re-query the list after each removal, every later index shifts. The loop then deletes the wrong slides, which can include the target slide itself.
3. **Rotated groups.** `shape.left/top/width/height` in python-pptx is the unrotated frame. A group with `rot` renders outside that frame, so sizing the canvas from it truncates the art. (The neuron is rot = -57.9°, and that is how it lost its dendrites and axon terminals.) `_shape_bbox` uses the rotated bounding box.
4. **Master/layout shapes.** Setting the slide background to white hides the template wedge but not the master's other shapes. Once the canvas is large enough, the licence footer line ("All SMART images are licensed…") shows up. The extractor sets `showMasterSp="0"`.
5. **Leader lines through labels.** A leader must leave the text edge nearest its point, and all leaders must be drawn before the text. `draw_labels` does both, by default (`anchor='auto'`).
6. **Malformed intermediate decks.** An intermediate `.pptx` saved by an older version of the tool can contain duplicate slide parts, which makes LibreOffice silently produce no PDF. Re-extract from the original Servier deck instead.
