# Build — CWI Part A Fundamentals, Illustrated

```
python3 tools/build_book.py            # release gates + paperback PDF + Kindle DOCX
python3 tools/build_book.py --gates    # gates only
```

Outputs (in `output/`):
- `CWI-PartA-Illustrated-Paperback.pdf`: 8.5 × 11 in, black & white, no bleed, 441 pages (2026-12-21)
- `CWI-PartA-Illustrated-Kindle.docx`: upload the DOCX to KDP (our pandoc EPUBs were rejected before; DOCX works)

No pandoc needed: python-markdown → HTML → WeasyPrint (PDF); the same HTML → python-docx (Kindle).

## What the build does
- **Gates (build stops on any):** a `[VERIFY]` tag anywhere, British spellings, a missing image, a question/answer count mismatch.
- **Images:** a checked ChatGPT redraw in `images/diagrams-gpt/` replaces the same-named code diagram. Radiographs and the ch06 charts stay code (no GPT version exists, by design).
- **Symbol drills:** the "Symbol N" label is erased at build time; the source images keep it.
- **Order:** front matter (title, copyright/disclaimer, contents) → Ch 0–12 → Practice Exams 1–2 → Answer Keys.
- **Picture-question figures** print smaller (2.7 in max) than teaching figures (4.8 in max).

## Before upload
1. Title, pen name (Wade Kessler) and slug live in `tools/book_meta.py` — change them there only, then rebuild the interior and the cover.
2. Rebuild, then render pages and look at them (`pdftoppm`). A passing build does not mean a good-looking book.
3. Margins are mirrored, 0.875 in inside and 0.6 in outside. That meets KDP's gutter rule up to 700 pages.
4. Print cost at 441 pp (8.5×11 B&W): $1 + 0.017 × 441 = $8.50 → royalty at $39.99 ≈ $15.49.
