# figtools: figure labeling and legibility helpers

Cloned 2026-10-13 from the Phlebotomy Book 1 toolchain (SIE), carried to CCMA and
to CRCST Book 1 (2026-11-03) and EPA608 Book 1 (2026-11-12). The book prints original
code-drawn SVG line art only (plan "Figures"), so the clone source's slide-deck
extraction tool was not copied. The figure rules are in `CONVENTIONS.md`
section 7.

| file | what it does |
|---|---|
| `annotate.py` | `draw_labels` draws callout labels: text, a leader line and a dot. `proof_crop` makes the crosshair crop used to prove each label's endpoint. `pad_canvas` adds white margins. For raster proofs only. |
| `figtext.py` | Step badges and wrapped caption columns (raster helpers). |
| `build_legibility_test.py` | Regenerates `figures/_legibility-test.html`: every SVG at its design width from `figures/design-widths.json`, with its credit line. |

Requirements: `Pillow` (annotate.py, figtext.py).

## Usage

```bash
# after changing any figure
python3 tools/figtools/build_legibility_test.py
python3 qa/fig_credit_check.py figures/_legibility-test.html --sources figures/SOURCES.md
python3 qa/fig_width_check.py manuscript/*.md
```

## Known pitfalls

1. **Leader lines through labels.** A leader must leave the text edge nearest its point, and all leaders must be drawn before the text. `draw_labels` does both, by default (`anchor='auto'`).
2. **Color carrying meaning.** The interior is black and white. Use greyscale fills and hatching; never let a tone be the only way to tell two things apart.
