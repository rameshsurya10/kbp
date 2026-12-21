# CWI Fundamentals, Illustrated — Design (Brother account, Book 1)

Date: 2026-12-19 · Status: DESIGN — awaiting approval of the "Open decisions" below before any writing.

## Decisions already made (user, 2026-12-19)
- **New book, new text.** Same exam (AWS CWI Part A Fundamentals), but every explanation and every
  question is written fresh. Do NOT copy or paraphrase from our live books
  (WeldPass Book-01/02/03, CWI-Complete). Reason: KDP text-matches new books against live ones.
- **Images = mix.** Technical diagrams drawn in code (accurate); AI-generated realistic photos only for
  scenes where a small detail being wrong can't mislead the reader.
- **Scope = Part A first.** Finish, check image quality and sales, then decide on B and C.
- Built on this laptop; **published by brother from his own laptop, network, KDP account, name, bank, tax.**

## Positioning — why a buyer picks this over the crowded shelf
"The visual CWI Part A book": every concept is shown, not just told.
1. A diagram on every key concept (joint, symbol, discontinuity, test, process).
2. **Picture questions** — identify the discontinuity in a cross-section, read the weld symbol, read the
   gauge. Almost no competitor has these; it's the differentiator and the listing hook.
3. Short, plain-English explanations (US spelling) with a "what the exam asks" box per topic.

## Content structure (new — deliberately different from WeldPass Book-01's layout)
| # | Section | Images (approx) | Questions |
|---|---|---|---|
| 0 | How Part A works + 30-day plan | 1 | — |
| 1 | The inspector's job & ethics | 2 photo | 30 |
| 2 | Welding & cutting processes (SMAW, GMAW, FCAW, GTAW, SAW, OFC, PAC) | 8 schematic + 2 photo | 50 |
| 3 | Joints, welds & positions | 12 diagram | 40 |
| 4 | Weld & NDE symbols | 25 diagram | 60 (mostly picture Qs) |
| 5 | Metallurgy & heat (HAZ, preheat, PWHT, carbon equivalent) | 6 diagram | 45 |
| 6 | Discontinuities & defects | 20 cross-section | 60 (mostly picture Qs) |
| 7 | Destructive testing | 8 diagram | 35 |
| 8 | NDT methods (VT, PT, MT, UT, RT, ET) | 10 diagram | 50 |
| 9 | Procedures & qualification (WPS/PQR/WPQ concepts — no code text) | 3 diagram | 35 |
| 10 | Inspection tools & measurement (fillet gauge, bridge cam, calipers) | 8 diagram | 30 |
| 11 | Fabrication math & conversions | 4 diagram | 35 |
| 12 | Safety | 3 photo | 30 |
| 13–14 | Two full practice exams (150 Q each, Part A format) | some reused | 300 |
| — | Answer keys with explanations; index | — | — |
**Totals ≈ 110–120 images, ≈ 800 questions, ≈ 280–320 pages.**

## Image pipeline
- **Code diagrams** (matplotlib → 300-DPI PNG, B&W-safe, consistent line style/fonts):
  one script per family — `img/joints.py`, `img/symbols.py`, `img/discontinuities.py`,
  `img/processes.py`, `img/ndt.py`, `img/tests.py`, `img/gauges.py`. Each image has a test that it
  renders at ≥300 DPI and a visual check (render + look, per kbp build traps).
- **AI photos** (~15: chapter openers, process/safety scenes): ChatGPT batch in ONE chat, no text in
  images, each QA'd before use; disclosed as AI-generated on KDP.
- Every technical image reviewed against the exam body of knowledge; anything unsure → `[VERIFY]`,
  and the build refuses to ship with tags.

## Originality & safety gates (must pass before upload)
1. **Similarity check:** script compares every chapter against our 4 live CWI books (word n-gram
   overlap); any chapter above a low threshold is rewritten. Confirms the text is genuinely new.
2. No reproduced AWS/API/ASME code text, tables, or figures (forms/concepts only).
3. 0 `[VERIFY]` tags, US spelling grep, rendered-page visual check, TOC present.
4. Disclaimer: independent study guide, not affiliated with AWS; "CWI" used descriptively.

## Format
- 8.5 × 11 in, **black & white** interior (diagrams are designed B&W; color print would cost ~3×).
- Paperback + Kindle (DOCX for Kindle upload, per KDP EPUB issue).

## Open decisions (need user/brother OK)
1. **Pen name** — DECIDED 2026-12-21: **Wade Kessler** (differs from all of ours; no existing welding author found by that name). Set in tools/book_meta.py.
2. **Title** — APPROVED 2026-12-19: *CWI Part A Fundamentals, Illustrated: 800 Practice Questions with
   110+ Diagrams, Picture Questions & 2 Full-Length Exams*.
3. **Price** — APPROVED 2026-12-19: paperback $39.99, Kindle $12.99.
4. Cover style — proposal: same "bestseller" style as our covers (big title, photo, badge) but a
   different color scheme and photo so it doesn't look like a WeldPass book.

## Build order
1. Approve this design → 2. write the outline + image list → 3. build the diagram scripts →
4. write chapters (fresh) → 5. picture questions → 6. practice exams → 7. similarity + QA gates →
8. interior PDF/DOCX → 9. cover → 10. KDP listing for brother.
