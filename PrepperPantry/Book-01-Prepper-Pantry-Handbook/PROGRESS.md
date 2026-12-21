# The Prepper Pantry Handbook — progress

Spec: docs/superpowers/specs/2026-12-07-prepper-pantry-book1-design.md (DRAFT)

| Step (spec §9) | State |
|---|---|
| 1. Scaffold from High-Protein pipeline | DONE 2026-12-07. Schema: 8 pantry chapters, main_staple, water_cups, `fresh: true` add-ins, shelf-stable gate, home-canning ban. Recipe pages have no pictures; nutrition excludes optional add-ins. 20 unit tests pass; tests/test_book_promise.py stays red until 100 recipes exist (content gate). |
| 2. foods.yaml → nutrients.yaml | DONE. 100 foods matched exactly to USDA SR Legacy (reused CSV, no download). |
| 3. Claims register + Parts 1–3 prose | DONE 2026-12-07. FoodKeeper v128 (current release) downloaded with OK; chapters 00–10, 13–20 intros, 96 sources, 99 about written. CLAIMS.yaml: every quote verbatim in research/sources/*.txt (test_claims); every long quote in prose verified + banned-word scan (test_prose_claims). Worksheets (tools/worksheets.py), sources list (tools/sources_list.py) generated at build. Tags enforced: no-cook⇒cook 0, low-water⇒≤1 cup, 30-min⇒≤30 min. |
| 4. 100 recipes | DONE 2026-12-07: 13/13/13/13/12/12/12/12; content gate green (count, ≥10/chapter, USDA rows, 85–535 kcal, banned words). Water must equal listed water (unrounded, ±0.01 cup); printed as kitchen measures (fmt_water). Fixed: overnight-oats room-temp tip (Ready.gov 2-hour rule), 'Depression-era' claim removed. |
| 5. Diagrams, worksheets, build | worksheets + diagrams (ladder ch01, bucket ch06, shelf ch09; tools/diagrams.py, eyeballed) + grayscale CSS DONE. Running header was still 'The Budget High-Protein Cookbook' (copied CSS) → now injected from TITLE (tests/test_style.py). BUILT 2026-12-07: 175 pp PDF (B&W print ≈ $3.98 → royalty ≈ $9.22 at $21.99) + Kindle DOCX (178 TOC links, 3 diagram JPGs, page numbers stripped). TOC added (27 rows, verified vs PDF); spill 0 (spill_check now reads chapter names from schema); margins OK; PDF claims scan = only verified quotes + FoodKeeper chart; US spelling clean. |
| 6. Cover | ✅ APPROVED by the user 2026-12-08. Wavy orange/teal layout recreated in code from the user's own ChatGPT mockup (`cover/concepts/user-approved-design-ref.png`); art = photorealistic ChatGPT pantry image `cover/front-art.png` (AI images = Yes). Pexels photo and flat-vector versions were rejected. Outputs: `output/PrepperPantry-Book1-Cover-Wrap.pdf` + `-Cover-eBook.jpg`; audit all-pass |
| 7. Listing + gates G1–G4 | KDP-LISTING.md drafted 2026-12-08 (description 2,693 chars, claims scan clean; subtitle cut to 193 chars total — was 206, over KDP's 200, now test-enforced). Keywords = unverified candidates pending G3; category 3 = Quick & Easy (user OK 2026-12-08; replaced Canning & Preserving). G1–G4 = user's manual Amazon checks |
| 8. Upload | SUBMITTED 2026-12-08, both formats In review. Paperback E3AN0V0HH9E (ISBN 9798150081918, $21.99); Kindle ALBVK8HAE3XXT ($9.99, 70%, Select). **TODO once live: untick Expanded Distribution on the paperback** (user decision). Series 'Plain Pantry Kitchen' still to link |

## Rebuild order (do not shortcut)

```
python3 ../../build_toc.py PrepperPantry/Book-01-Prepper-Pantry-Handbook --include-back   # from kbp/
python3 -m tools.index_build        # rebuilds the PDF twice, fills index + glance pages
python3 generate_book.py --docx     # Kindle; resets glance pages to 000 in manuscript/ (PDF already final)
```
Never run `generate_book.py --pdf` alone for upload: the glance Page column would print 000.
