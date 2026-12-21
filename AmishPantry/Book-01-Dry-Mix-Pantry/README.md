# The Amish-Style Dry Mix Pantry Cookbook (Book 1, Plain Pantry Kitchen)

Pen name: Ruth Ann Harlow. Design: `docs/superpowers/specs/2026-11-27-amish-pantry-book1-design.md`. Build plan: `docs/superpowers/plans/2026-11-27-amish-pantry-book1.md`.

## Layout
- `recipes/*.yaml`: recipe data, one file per chapter. This is the single source for the book, the index, the finder table and the counts.
- `prose/`: hand-written chapters and intros.
- `tools/`: loader, ratio check, renderer, jar diagrams, back matter, index, art tracker.
- `art/raw/`: the 96 colour images generated from `ART-TRACKER.html` (file name = card name).
- `qa/run_all.sh`: the gate. Run it before any upload.

## Build
```bash
python3 -m pytest -q                 # tool tests
python3 -m tools.ratio_check recipes/*.yaml
python3 generate_book.py --all       # PDF + Kindle DOCX
python3 -m tools.index_build         # fills index + finder page numbers
bash qa/run_all.sh
```
The user commits to git; the build never commits.
