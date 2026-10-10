# ATI TEAS 7 Study Guide — Book 1 — Design

**Date:** 2026-09-28 · **Status:** DESIGN (awaiting user review)
**Working dir (to create):** `/home/development1/Desktop/kbp/TEAS/Book-01-TEAS7/`
**Pen name:** `Leah Brennan`. It returned zero Amazon book results on 2026-09-28. The other names checked were all taken, apart from Ivy Castellan with one hit. Keep this name separate from every other pen name we use, and from the colleague's McCabe.

## 1. Why this book (decision record)

The demand scan on 2026-09-28 found the ATI TEAS shelf has the highest demand of the 22 exams scanned:
- Mometrix is #842.
- Smart Edition is #2.7k.
- The official ATI guide is #3.6k.
- The top indie book, Learning Press (full colour, 142pp, $39.84, 496 reviews), is #10k.

About half of the top 10 are indie. The Journeyman Electrician book was the #1 pick but is PAUSED at Gate 0, because the NFPA free viewer is image-only (memory `nfpa-free-viewer-limits`). The user switched to TEAS.

**Weaknesses of the indie competitors that this book targets.** These come from their 1–3★ reviews:
- wrong or missing answer keys, and math errors;
- bonus questions locked behind a QR code ("3600+ questions" not printed in the book);
- generic stock diagrams with unreadable labels;
- shallow explanations;
- an over-casual or childish tone.

## 2. Verified exam facts (ATI primary sources, 2026-09-28)

| Fact | Value |
|---|---|
| Version | TEAS 7, since 2022-06-03. No new version announced; ATI only updates its study-guide editions |
| Items | 170 = 150 scored + 20 unscored pretest |
| Time | 209 min, 4 separately timed sections, 10-min break after Math |
| Reading | 39 scored / 55 min: Key Ideas & Details 15, Craft & Structure 9, Integration of Knowledge & Ideas 15 |
| Math | 34 / 57 min: Numbers & Algebra 18, Measurement & Data 16 |
| Science | 44 / 60 min: Human A&P 18, Biology 9, Chemistry 8, Scientific Reasoning 9 |
| English & Language Usage | 33 / 37 min: Conventions of Standard English 12, Knowledge of Language 11, Vocabulary Acquisition 10 |
| Calculator | 4-function calculator on screen (+ %, √, memory) for the whole exam; personal calculators not allowed |
| Scoring | Scaled % + national percentile + Academic Preparedness Level. There is **no universal passing score**; each program sets its own |
| Delivery | TEAS at ATI (remote, $120 + tax), TEAS at PSI (test centre or remote, $120 + tax), or at the school (school sets the price). No wait between retakes; full fee each time |

**Sources:**
- help.atitesting.com: what-is-on-the-ati-teas-version-7; specific-content-and-sub-content-areas; do-i-need-to-bring-a-calculator; individual-performance-profile; cost-of-the-teas-exam
- atitesting.com/teas/study-manual

**Sub-domain counts are corroborated, not read from ATI's own page.** ATI's own content outline is an image. The counts come from a college-hosted copy of ATI's official outline (mcfattertechnicalcollege.edu ATI_TEAS7_content_outline.pdf) and agree with several prep sites. Gate 0 re-confirms them.

**Not verified:** annual candidate numbers. Never state a figure.

## 3. Claims and trademark safety

- The words "ATI TEAS" are used only to name the exam.
- The copyright page and back cover carry: "TEAS® and ATI TEAS® are registered trademarks of Assessment Technologies Institute, LLC, which does not sponsor or endorse this product."
- Never claim "real exam questions", a guaranteed score or a universal passing score. Never imply ATI endorsement.
- The cover, subtitle and listing claim only counts and features present in the built book, checked against the built PDF (the ASVAB lesson).
- No edition year on the cover. "TEAS 7" names the current version accurately.
- **No QR-gated or online-only content.** Everything advertised is printed in the book.

## 4. Accuracy model

- **Science** facts are verified against the OpenStax textbooks *Anatomy & Physiology 2e*, *Biology 2e* and *Chemistry 2e*, used strictly as a free, public fact-check reference — not as a figure or text source *(amended 2026-09-28: OpenStax's own licence is CC BY-NC-SA, not CC BY 4.0 as originally stated here; nothing is reused from it, only read for accuracy — see EXAM-FACTS.md)*.
  - Two manuscripts: `manuscript/` carries `[VERIFY: OpenStax <book> <section>]` tags on science claims; `manuscript-publish/` is produced by `strip_verify.py`.
  - `SME-PUNCHLIST.md` gate: nothing publishes while any row is uncleared.
- **Math:** `qa/calc_check.py`, plus an independent agent that re-solves every math item without seeing the key. Zero disagreements allowed.
- **Reading and English:** every passage is original. Grammar rules follow standard American usage, and each rationale explains the rule.
- **Answer-key gates**, measured per file (`qa/measure.py`):
  - each letter A–D keyed about 25% of the time;
  - no run of the same letter longer than 2;
  - the keyed option is the longest in no more than 35% of items;
  - near-duplicate stem check across the whole book;
  - ascending numeric ladders are never permuted.
- US spelling, checked by grepping the built PDF.

## 5. Interior architecture (~320pp, 8.5×11, full colour, 800 printed items)

| Part | Content | Items |
|---|---|---|
| 00 | Front matter: how to use the book; study plans (6-week / 2-week / weekend); every plan must exist in the book | — |
| 01 | Exam decoded: sections and timing, the on-screen calculator, "your school sets the cutoff", test-day plan, and an "as of 2026, confirm with ATI" note | — |
| 02 | Reading: Key Ideas & Details, Craft & Structure, Integration of Knowledge & Ideas (original passages) | 105 |
| 03 | Math: Numbers & Algebra, Measurement & Data, calculator strategy | 110 |
| 04 | Science A: Human Anatomy & Physiology, organised by body system | 85 |
| 05 | Science B: Biology, Chemistry, Scientific Reasoning | 85 |
| 06 | English & Language Usage: Conventions, Knowledge of Language, Vocabulary (incl. medical prefixes and roots) | 95 |
| 07 | Mixed review | 20 |
| 08 | Practice Test 1: 150 items at the official scored counts (39 / 34 / 44 / 33), with timing guidance | 150 |
| 09 | Practice Test 2: 150 items | 150 |
| 99 | Back matter: formula sheet, prefix/root glossary, figure credits | — |

- **Total:** 105 + 110 + 85 + 85 + 95 + 20 + 150 + 150 = **800**.
- The science split follows the outline weights: A&P 18/44 ≈ 41% of Science, so ~70 of Chapter 4's items plus A&P items in Chapter 5 reviews.
- Chapter items are allocated to sub-domains in proportion to the outline counts.
- Every item has four options (A–D), one key, and a rationale that explains the concept and why each wrong option is wrong.
- The practice tests reuse no chapter stems. They are checked by `intra_overlap.py` plus a cross-file fingerprint check.
- Answer explanations appear at the end of each chapter or test (the `generate_book.py` answers-at-chapter-end behaviour).

## 6. Figures (colour)

> *(amended 2026-09-28: OpenStax figures are CC BY-NC-SA — see EXAM-FACTS.md)*

- **About 25 anatomy and biology figures from Servier Medical Art** (`smart.servier.com`, CC BY 4.0: commercial use and modification both allowed with attribution).
  - Each figure carries a credit line: "Figure: Servier Medical Art (smart.servier.com), CC BY 4.0".
  - A full figure-credits page sits in the back matter, carrying Servier's required verbatim attribution sentence.
  - Figures may be cropped or relabelled; note "modified" where they are.
  - Each is checked for legibility at print size: labels at least 7pt equivalent at 8.5×11.
- **Charts, graphs, the periodic-table excerpt and chemistry diagrams** are drawn as original SVG in code (WeasyPrint renders SVG).
- **No AI-generated images anywhere** (account posture; Burrow & Bond lesson).
- The source URL and licence of each figure are recorded in `figures/SOURCES.md`.

## 7. Format, price, listing

- **Format:** 8.5×11, KDP standard colour ink, white paper, target about 320pp.
- **Price:** paperback $39.99, Kindle $12.99, KDP Select, Expanded Distribution.
- **Print-cost gate:** before the listing is finalised, enter the built page count into KDP's printing-cost calculator (standard colour, 8.5×11). If the royalty at $39.99 is under $12, trim pages or bring it back to the user.
- **Title:** `ATI TEAS 7 Study Guide`.
- **Subtitle:** `Full-Color Review, 800 Practice Questions & 2 Full-Length Practice Tests`. The count must match the build exactly.
- **Description:** plain text, no `<…>` notation.
- **Kindle:** upload the DOCX, not the EPUB. Run `/fix_docx_toc.py` first. Kindle renders colour figures.
- **AI questionnaire:** answer it fresh; do not trust KDP's prefill.

## 8. Build tooling

- Clone `RealEstate-PSI/Book-01-National/`. It is already 8.5×11 and has the full `qa/` suite, `generate_book.py` with `MANUSCRIPT_DIR_OVERRIDE`, `strip_verify.py` and `compose_cover.py`.
  - Add colour styling to `kdp_style.css`: section-coloured headings and callout boxes, tested for contrast in greyscale too.
  - Do **not** introduce `format_cover.py`.
- Always rebuild HTML and PDF together.
- Drafting runs subagent-driven, with an independent review per task.
- Every task ends at a **REVIEW STOP**. Claude never runs `git commit` or `git add` and never uploads; the user does both.

## 9. Cover

- A text-free, brand-free stock photo from Pexels or Unsplash: a nursing student studying, stethoscope and books, or scrubs. Record the ID in `cover/front-art-SOURCE.txt`.
- Live text composited at 300 DPI.
- Show three directions side by side at thumbnail size, and let the user pick.
- Spine text at least 0.375in from the trimmed edges, measured in pixels.
- Barcode corner kept clear of text, with no white box.
- Render the cover and look at it.

## 10. Roadmap

1. **Book 1:** ATI TEAS 7 (this spec).
2. **Book 2:** HESI A2 edition, reusing the Reading, Math, English and Science cores, re-weighted to the HESI outline. Build it only after Book 1 shows sales.
3. **Later:** a TEAS practice-tests-only companion.

## 11. Risks

| Risk | Mitigation |
|---|---|
| Colour print cost erodes royalty | Page-count gate at the KDP calculator |
| Servier attribution done wrong | Per-figure credit line + credits page + `SOURCES.md` |
| Science factual errors | OpenStax-verified punch list gate |
| Answer-key or math errors (competitors' top complaint) | calc_check + blind re-solve + measure gates |
| Brand competitors (Mometrix, ATI) | Compete on printed volume, colour and accuracy; price matches the top indie |
| Suspicious review velocity on competitors | Never use review tactics ourselves; compete on quality |
| ATI changes the exam | Gate 0 re-check + "as of 2026" wording |

## 12. Gate 0 (before drafting)

1. Re-confirm the TEAS 7 section and sub-domain counts on ATI's help pages or official outline.
2. Confirm the Servier Medical Art licence (done 2026-09-28) — see EXAM-FACTS.md.
3. The user confirms the pen name `Leah Brennan`.
