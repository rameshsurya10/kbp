# NHA Phlebotomy Exam Study Guide (Certified Phlebotomy Technician) — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a publish-ready, full-color, 8.5×11 *NHA Phlebotomy Exam Study Guide* by Leah Brennan. It has **650 printed items**: 450 chapter drills plus two full-length 100-item practice exams. Every item is new relative to the TEAS, HESI and PTCB siblings and is independently blind-verified. Live on Amazon **Tue Dec 15, 2026**.

**Architecture:** Clone the HESI A2 toolchain (the sibling full-color book that shipped 2026-10-06) from `HESI/Book-01-HESI-A2/`: `generate_book.py`, `strip_verify.py`, `kdp_style.css`, the full `qa/` gate suite with tests, `tools/` (`merge_exam.py`, `build_figure_credits.py`, `figtools/`), `compose_cover.py` (the audit and constants module that v2 imports), `compose_cover_v2.py` and `cover_waves.py`. The cross-book gates are extended to compare against **three** sibling manuscripts (TEAS, HESI, PTCB). A new `qa/domain_mix.py` enforces the 26/20/28/12/14 exam split.

**Tech Stack:** Python 3, pandoc, WeasyPrint, Pillow/NumPy, pytest, Playwright MCP (KDP upload).

**Spec:** `docs/superpowers/specs/2026-10-08-phlebotomy-cpt-design.md` (APPROVED by the user 2026-10-08: full color, $34.99 / $12.99, 650 items, Leah Brennan, live Dec 15).
**Exam facts:** `Phlebotomy/Book-01-NHA-CPT/EXAM-FACTS.md` (Gate 0 PASS).
**Model plan:** `docs/superpowers/plans/2026-10-03-hesi-a2-book1.md`. **Lessons ledger:** `.superpowers/sdd/2026-10-03-hesi-a2-book1/progress.md`.
**Book dir (all paths below are relative to it unless stated):** `Phlebotomy/Book-01-NHA-CPT/`.
**Ledger for this build:** `.superpowers/sdd/2026-10-08-phlebotomy-cpt-book1/progress.md` (repo root).

## Global Constraints

**Exam facts** (verbatim from EXAM-FACTS; Chapter 1 and every scoring or logistics sentence must trace to a row there):

| Fact | Value |
|---|---|
| Version | Introduced **Jan 7, 2026**; test plan based on NHA's 2024 job analysis |
| Items / time | **100 scored + 20 unscored pretest = 120**, **2 hours**, multiple choice, computer-based, proctored |
| Domains | D1 Safety and Compliance **26** · D2 Patient Preparation **20** · D3 Routine Blood Collections **28** · D4 Special Collections **12** · D5 Processing **14** |
| Scoring | Scaled **200–500**, pass **390**. NOT a percentage. Never print a "390 = X%" conversion |
| Fee / delivery | $134 at NHA's store as of Oct 2026 (hedged); school, PSI test center, or live remote proctoring. ATI is the owner, not a delivery option |
| Calculators | Built-in exam calculator allowed as needed; personal calculators and the computer's own calculator are banned (Candidate Handbook updated 10/05/2026, p.25) |

UNVERIFIED (never state as fact): options per item (A–D is house style only), percent equivalent of 390, national pass rate, school-bundled fees, CLSI wording.

**Item allocation** (see the table below). Chapter drills 450 = 30 Core + 420 split 26/20/28/12/14. Exams 2 × 100 at exactly 26/20/28/12/14 each. **Total 650.** `strip_verify.EXPECTED_TOTALS = {"stems": 650, "keys": 650, "flash": 0}`.

**Tags** (one per item, `<!-- TAG: x -->`): `core`, `d1`, `d2`, `d3`, `d4`, `d5`. Exam items carry only `d1`–`d5` (Core Knowledge is woven into domain items, as on the real exam).

**NO TEXT REUSE FROM SIBLINGS (TEAS, HESI, PTCB)**
- Every stem, option set, rationale, teaching sentence, worked example and figure caption is new.
- `qa/cross_dupe.py --also <sibling>` reports **0** for each of the three siblings.
- `qa/source_overlap.py --ref <sibling>` (×3) and the free-source refcache: **0** runs of 12+ words.
- `qa/shared_runs.py 7 <files> <sibling>` (×3): **0 runs ≥ 7 words** apart from stock exam stems ("which of the following", "what should the phlebotomist do first") and the mandated credit/disclaimer lines. MANDATORY in every content task's verify step AND in its review (HESI ruling, ledger line 57).
- **Mandatory hand comparison** in every content review: side-by-side option skeletons against the sibling files that cover overlapping topics (template copies with swapped nouns pass every automated gate — HESI ledger line 28):
  - TEAS `04-science-anatomy.md`, `08/09-practice-test-*.md`; HESI `06-biology.md`, `08-anatomy-physiology.md`, `09-practice-exam.md` (circulatory A&P, blood components, hemostasis);
  - PTCB `part-03-patient-safety.md`, `part-05-federal-2026.md`, `part-07-practice-tests.md` (infection control, HIPAA, OSHA, safety, QC);
  - names, scenario framings ("first clinical morning"), and person names grepped across all three books.

**Claims and trademark** (spec §3)
- First use: "National Healthcareer Association® (NHA)" and "Certified Phlebotomy Technician (CPT)". Never print "NHA®", "CPT®", "CPT code(s)", or "CPT" alone in the title.
- Disclaimer verbatim from EXAM-FACTS §8 on the copyright page and back cover.
- No "real/actual exam questions", "official", guaranteed pass, endorsement, or "updated for" claims. Allowed: "organized around the five domains of NHA's current CPT test plan (introduced January 2026)."
- Do not copy or near-paraphrase the test plan's task or knowledge statements; domain names and counts only.
- No QR codes, download links, email gates, superlatives, or device/tube brand names (generic terms only: "evacuated tube system", "gel separator tube", "winged collection set").
- Every count on the cover and in the listing equals the built book.

**Accuracy** (spec §5)
- Every procedural number or rule carries `[VERIFY: <source> <section>]` in the draft, FETCHED, not from memory.
- The 19 SME-care facts (spec §5 list) need **two independent free sources** each, with a hedge where sources differ, logged in `SME-PUNCHLIST.md` with URLs.
- **CLSI GP41/GP42 is never quoted, paraphrased or cited as a table.** The order of draw is taught as "the sequence commonly published by U.S. clinical laboratories, based on CLSI guidance", verified against ≥2 free lab sources (VCU 2025 guide, Michigan MLabs, Rush, WHO 2010 — fact-check only), with "always follow your facility's procedure".
- Facility-specific values (critical values, POC ranges, inversion counts) are taught as concepts with "follow the manufacturer / your facility"; no universal numbers.
- Sharps container: "the manufacturer's fill line", not a bare "¾ full".
- Approved sources and copy status: spec §5 table. Fact-check-only sources (MedlinePlus, StatPearls, WHO, lab sheets) must have nothing copied: `source_overlap` against the refcache proves it.

**Gates** (all must pass per file): measure, punct_tell, outlier_tell, padding_tell, absolutes, intra_overlap, cross_dupe (in-book + ×3 siblings), source_overlap (refcache + ×3 siblings), shared_runs 7 (×3), giveaway_check (reads rationales), fig_credit_check, answer_check, distractor_check, calc_check (any numeric item), domain_mix (exams + chapter tags), exam_sections (exams), page_split_check (any build containing an exam).

**Writing standards**
- 4 options A–D, one key; rationale says why the key is right and why each distractor is wrong (a real error, not "is incorrect").
- Scenario stems preferred ("A phlebotomist ... What should the phlebotomist do first?"); entry-level difficulty (spec §5 "too hard" complaint).
- Answer-key letters about 25% each; max run 2; no repeated 4-letter window; keyed option longest in ≤35% of items, second-longest checked too (HESI Task 11); the key must not be the only hedged option or the only two-clause option (HESI Task 5/10a patterns).
- No template copies: no identical option skeleton with swapped content, inside this book or against the siblings.
- **strip_verify FLASH_RE trap:** never start a paragraph with `**1. ` (bold number-dot-space). Procedure steps (venipuncture, heel stick, blood culture, PPE sequence) use a plain Markdown ordered list `1. ` or `**Step 1:**`. A single `**1. ...**` paragraph makes strip_verify count a flashcard and FAIL (HESI Task 13).
- Never put `-->` inside an HTML comment. Validate every SVG as XML.
- **US spelling** (color, hemoglobin, anemia, hematoma, center, liter, fetal, license, practice as verb). Grep the built PDF.
- Adult, plain tone. Generic equipment names only.

**Figures:** original SVG, or Servier Medical Art CC BY 4.0 with the verbatim credit line. No AI images, no OpenStax, WHO, StatPearls, lab or manufacturer art. Every tube cap is **labeled in text** (never color alone); every color figure passes a greyscale and a deuteranopia/protanopia simulation check.

**Format and price:** 8.5×11, standard color, white paper, no bleed, ~**265 pp**. Paperback **$34.99** (royalty ≈ $9.34 at 265 pp; the HESI ≥$12 rule is WAIVED by the user for this shelf), Kindle **$12.99** (70%, KDP Select). Expanded Distribution **OFF**. Australia excluded for the paperback.

**Process**
- NO agent `git commit` / `git add` (standing user rule). Every task ends at a REVIEW STOP with a `taskNN-review.md` in the ledger dir.
- Content-drafting tasks (4–13) use an **opus implementer** (HESI ruling, ledger line 34).
- Every chapter and both exams get an independent **opus blind solve** at review (keyless copy, target 100%), plus a fact-check sample and the sibling hand comparison.
- **Reports never print key letters or key sequences** — not implementer reports, not reviewer reports, not ledger lines. A printed key sequence compromises the next blind solve (HESI ledger line 73).
- KDP actions only with explicit user confirmation at each irreversible step. **On KDP pricing pages, click nothing — not even "Save as Draft" — before the user's Publish OK** (HESI Kindle auto-submitted, ledger line 119). Previewer **Approve auto-advances** to pricing and can publish: finalize files first.

## Item allocation

| File | Chapter | Domain | Items | Tag(s) |
|---|---|---|---|---|
| `00-front-matter.md` | Front matter | — | — | — |
| `01-exam-decoded.md` | Ch1 The CPT exam decoded | — | — | — |
| `02-core-knowledge.md` | Ch2 Core knowledge | Core | **30** | `core` |
| `03-safety-compliance.md` | Ch3 Safety & compliance | D1 (26%) | **109** | `d1` |
| `04-patient-preparation.md` | Ch4 Patient preparation | D2 (20%) | **84** | `d2` |
| `05-equipment-tubes-order.md` | Ch5 Routine I: equipment, tubes, order of draw | D3 (28%) | **58** | `d3` |
| `06-draw-capillary-complications.md` | Ch6 Routine II: the draw, capillary, complications | D3 | **60** | `d3` |
| `07-special-collections-poct.md` | Ch7 Special collections & POCT | D4 (12%) | **50** | `d4` |
| `08-processing.md` | Ch8 Processing | D5 (14%) | **59** | `d5` |
| `09-practice-exam-1.md` | Practice Exam 1 (one timed section, 100 min) | 26/20/28/12/14 | **100** | `d1`–`d5` |
| `10-practice-exam-2.md` | Practice Exam 2 (one timed section, 100 min) | 26/20/28/12/14 | **100** | `d1`–`d5` |
| `99-back-matter.md` | Answer keys (exams), worksheet, quick reference, glossary, credits, about | — | — | — |

Check: chapters 30 + 109 + 84 + 58 + 60 + 50 + 59 = **450** (domain 420 = 109 + 84 + 118 + 50 + 59 ≈ 420 × .26/.20/.28/.12/.14). Exams 2 × (26 + 20 + 28 + 12 + 14) = **200**. **Total 650.**
Exam drafting parts (if drafted in parts): Part a = Q1–50 at 13/10/14/6/7, Part b = Q51–100 at 13/10/14/6/7.

**Page budget (target 265, hard ceiling 280):** front + TOC 6 · Ch1 6 · Ch2 12 · Ch3 36 · Ch4 28 · Ch5 24 · Ch6 24 · Ch7 20 · Ch8 20 · Exam 1 26 · Exam 2 26 · back matter 14 (incl. exam keys at 9.5 pt, worksheet, quick reference, glossary, credits) ≈ **262**. Each task reports its chapter's page count from a build.

## Schedule (back-planned from live Dec 15)

| Task | Work | Start | Due | Stop |
|---|---|---|---|---|
| 1 | Scaffold from HESI | Mon Oct 12 | Mon Oct 12 | REVIEW |
| 2 | Cross-book gates ×3, domain_mix (TDD), CONVENTIONS, ITEM-FORMAT, refcache | Tue Oct 13 | Wed Oct 14 | REVIEW |
| 3 | Front matter + Ch1 | Thu Oct 15 | Fri Oct 16 | REVIEW |
| 4 | Figures F1–F14 (original SVG + Servier) | Thu Oct 15 | Tue Oct 20 | REVIEW |
| 5 | Ch2 Core knowledge (30) | Thu Oct 15 | Mon Oct 19 | REVIEW |
| 6 | Ch3 Safety & compliance (109) | Mon Oct 19 | Fri Oct 23 | REVIEW |
| 7 | Ch4 Patient preparation (84) | Tue Oct 20 | Tue Oct 27 | REVIEW |
| 8 | Ch5 Equipment, tubes, order of draw (58) | Wed Oct 21 | Fri Oct 30 | REVIEW |
| 9 | Ch6 Draw, capillary, complications (60) | Mon Oct 26 | Tue Nov 3 | REVIEW |
| 10 | Ch7 Special collections & POCT (50) | Thu Oct 29 | Thu Nov 5 | REVIEW |
| 11 | Ch8 Processing (59) | Fri Oct 30 | Fri Nov 6 | REVIEW |
| 12 | Practice Exam 1 (100) | Mon Nov 2 | Tue Nov 10 | REVIEW |
| 13 | Practice Exam 2 (100) | Mon Nov 9 | Fri Nov 13 | REVIEW + **Exam-2 size decision deadline** |
| 14 | Back matter + SME punch list + figure audit | Mon Nov 9 | Fri Nov 20 | REVIEW |
| 15 | Final QA, publish edition, build, TOC, print-cost gate | Mon Nov 23 | Tue Nov 24 | REVIEW / STOP if >280 pp |
| 16 | Cover: 3 concepts → user pick → up to 3 iteration rounds → final | Wed Nov 18 | Tue Dec 1 | USER PICK |
| 17 | KDP listing | Mon Nov 30 | Wed Dec 2 | REVIEW |
| 18 | Final verification + sign-off package | Thu Dec 3 | **Fri Dec 4** | **USER SIGN-OFF GATE** |
| 19 | KDP upload (paperback + Kindle) | **Tue Dec 8** | Thu Dec 10 (resubmit day) | USER Approve / Publish |
| — | KDP review → **LIVE** | Dec 8 | **Tue Dec 15** | |

Parallelism (HESI pattern, ledger line 73): Tasks 3/4/5 run together; 6 and 7 overlap; 8–11 overlap pairwise; 12 and 14 overlap. Ch6 (Task 9) may start drafting before Task 8 is approved but must re-run giveaway and cross_dupe after Task 8's fix round. Thanksgiving (Thu Nov 26) is assumed a no-review day. Slack ≈ 4 working days (Nov 25–Dec 1 buffer between Task 15 and the listing). **Slip rule (spec §10):** if drafting slips past Nov 13, cut Exam 2 to 50 items (total 600) rather than move the upload; the user decides at the Task 13 stop, because the cover badge, subtitle, `EXPECTED_TOTALS` and listing all change.

## Review Focus

1. **An item, rationale or teaching sentence that echoes TEAS, HESI or PTCB.** shared_runs 7 + hand comparison at every review; cross-book cross_dupe from Task 2 onward.
2. **A wrong clinical procedure fact** (order of draw, capillary order, blood-culture bottle order, inversions, 9:1 citrate, tourniquet time, heel-stick zones, special handling temperatures). Two-source VERIFY; reviewer re-fetches a sample.
3. **Exam domain counts not exactly 26/20/28/12/14**, or a key run/repeat window across the Q50/Q51 merge seam. domain_mix + exam_sections after every merge.
4. **Trademark and claims slips** ("NHA®", "CPT®", "CPT code", "official", "390 = %", brand names). Grep source and built PDF in Tasks 3, 15, 17, 18.
5. **A cover or listing count that differs from the built book.** Recount the publish edition at Tasks 15, 17 and 18.
6. **An exam item split across pages.** page_split_check after every build containing an exam.

---

### Task 1: Scaffold from HESI (due Mon Oct 12)

**Files:** create in `Phlebotomy/Book-01-NHA-CPT/` by copying from `HESI/Book-01-HESI-A2/`: `generate_book.py`, `strip_verify.py`, `kdp_style.css`, `compose_cover.py`, `compose_cover_v2.py`, `cover_waves.py`, `qa/` (with `tests/`), `tools/merge_exam.py`, `tools/build_figure_credits.py`, `tools/figtools/`, `ITEM-FORMAT.md` (to rewrite in Task 2), `figures/SOURCES.md` (header only), and HESI's `.superpowers/sdd/.../CONVENTIONS.md` into the new ledger dir (to adapt in Task 2). Keep the existing `EXAM-FACTS.md`.

- [ ] **Step 1:** Copy the files. Do NOT copy `manuscript/`, `manuscript-publish/`, `drafts/`, `output/`, `cover/` images, `tools/refcache/`, `figures/servier/`, `figures/src/`, HESI `EXAM-FACTS.md`, `KDP-LISTING.md`, `SME-PUNCHLIST.md`, or `__pycache__/`. Create empty `manuscript/`, `drafts/`, `figures/src/`, `figures/servier/`, `cover/`, `output/`, `tools/refcache/`.
- [ ] **Step 2: Retitle.** Every HESI/Elsevier/TEAS string in code or printable text:

  ```bash
  grep -rniE "hesi|elsevier|teas|ati |assessment technologies|HESIA2|seven .*sections|310|800" \
    --include=*.py --include=*.css --include=*.md --include=*.sh . | grep -v EXAM-FACTS
  ```

  Expected: 0 hits except deliberate cross-book sibling paths in `qa/run_all.sh` and comments that name the clone source.
  - `TITLE = "NHA Phlebotomy Exam Study Guide"`
  - `SUBTITLE = "Full-Color Review for the Certified Phlebotomy Technician (CPT) Exam, with 650 Practice Questions and 2 Full-Length Practice Exams"` — identical in `generate_book.py`, `compose_cover.py` (and v2's `SUB1 + SUB2` assert), and later `KDP-LISTING.md`.
  - `AUTHOR = "Leah Brennan"`; `SLUG = "NHACPT"` (outputs `output/NHACPT-KDP.pdf`, `NHACPT-Kindle.docx`, `NHACPT-Cover-...`).
  - `compose_cover_v2.py`: remove the HESI-only constants (`KICKER` "ALL 7 ACADEMIC SECTIONS", `SECTIONS` list, `CREDIT_B`, photo paths A/B/W) or set them to phlebotomy placeholders that the cover audit fails on until Task 16 (HESI Task 1 fix round 1 pattern).
- [ ] **Step 3: Reset book-specific constants.**
  - `strip_verify.EXPECTED_TOTALS = {"stems": 650, "keys": 650, "flash": 0}`.
  - `generate_book.PAGE_COUNT = 265` and `compose_cover.PAGE_COUNT = 265` (placeholders; set to the real count in Task 15).
  - `generate_book.TEACHING_CHAPTER_FILE = ^(0[2-8])-.*\.md$` (answers move to chapter end). Exclude `00`, `01`, `09`, `10`, `99`.
  - `generate_book.EXAM_KEYED_FILE` and `PRACTICE_TEST_FILE` = `^(09|10)-.*\.md$` (wrap_test_items keeps each item on one page; keys relocated).
  - **Exam-key location (spec §6: "exam keys are in the back matter"):** extend the HESI key relocation so each exam's `## Answer key` block is emitted at the start of the 99- back matter as "Answers and Explanations: Practice Exam 1/2", inside `::: {.answers}`. Source keys stay in 09-/10- so measure keeps working. Fallback if this costs more than half a day: the HESI behavior (keys after the exam on a new page). Record the choice as a ledger Ruling.
  - Keep the **answers-section 9.5 pt trick** (`.answers p { font-size: 9.5pt; line-height: 1.3 }`, `generate_book` wraps every relocated answers section in `::: {.answers}`); teaching text stays 11 pt. HESI went 320 → 300 pp with it (ledger line 101).
  - `qa/page_split_check.py`: `HEADER = re.compile(r'Practice Exam')`, `DEFAULT_PDF = output/NHACPT-KDP.pdf`. Both exam h1s must contain "Practice Exam".
  - `qa/giveaway_check.py`: `TEACH_GLOB = "0[2-8]*.md"`; `EXAM_GLOB` → both `09-*.md` and `10-*.md` (make it a list); `CHECK_TAGS` provisional `None` (calibrated in Task 2); keep the rationale-lines-in-haystack behavior.
  - `qa/exam_sections.py` / **exam-file sequence gate for 100-item single-section exams:** each exam file has exactly one section heading `## Practice Exam N (100 questions, 100 minutes)`. Because a single timed section IS the whole exam, the max-run ≤ 2 / 0 repeated 4-windows rule applies to the whole 100-key sequence (97 windows < 256 patterns, so the HESI pigeonhole exemption does not arise). `run_all.sh` case for `09-*|10-*`: `measure.py` WITH sequence gates + `exam_sections.py` (heading count = 100). Do not use `--no-sequence-gates` for this book.
  - `tools/merge_exam.py`: `DRAFTS` and `HEAD` become arguments (`--exam 1|2`, drafts `drafts/exam1-a.md`, `drafts/exam1-b.md` → `manuscript/09-practice-exam-1.md`; same for exam 2 → `10-`). The merged file has one section heading; the merge renumbers nothing (part b is drafted as Q51–100).
  - `qa/run_all.sh`: replace the TEAS lines with the three-sibling block (paths from the book dir):
    ```
    for SIB in ../../TEAS/Book-01-TEAS7/manuscript ../../HESI/Book-01-HESI-A2/manuscript ../../PTCB-Exam-Prep/manuscript; do
      python3 qa/cross_dupe.py manuscript/*.md --also "$SIB" || rc=1
      python3 qa/source_overlap.py manuscript/*.md --ref "$SIB" || rc=1
    done
    python3 qa/domain_mix.py manuscript || rc=1
    ```
    (shared_runs is reported, not exit-coded; it is read by hand in every task.)
- [ ] **Step 4: Stubs.** `00-front-matter.md` (title, author, verbatim disclaimer), `01-exam-decoded.md` (one heading), `02-core-knowledge.md` (one sample item, tag `core`), `09-practice-exam-1.md` (one sample item under the section heading). Build `python3 generate_book.py --html --pdf`. Expected: 612×792 pt pages, color headings render, the sample exam key appears in the back matter (or after the exam under the fallback).
- [ ] **Step 5:** `python3 -m pytest qa/tests -q`. Expected: all pass with paths adjusted (figure-credit tests may skip until the back matter exists; record which, re-enable in Task 14). Cover audit must FAIL on placeholders by design.
- [ ] **Step 6 (REVIEW STOP):** `task01-review.md`: retitle grep output, constants diff, stub page screenshot, pytest summary, exam-key-location ruling.

### Task 2: Cross-book gates ×3, domain_mix (TDD), conventions, ITEM-FORMAT, refcache (due Wed Oct 14)

**Files:** `qa/cross_dupe.py`, `qa/source_overlap.py`, `qa/domain_mix.py`, `qa/tests/test_crossbook.py`, `qa/tests/test_domain_mix.py`, `qa/run_all.sh`, `ITEM-FORMAT.md`, `<ledger>/CONVENTIONS.md`, `tools/refcache/`.

- [ ] **Step 1: Failing tests.**
  - `test_crossbook.py`: HESI's four tests, re-pointed (sibling fixture dir vs `phleb` dir), plus: (a) `--also` given **twice** flags a copy in the second dir; (b) a PTCB-format item (`**Q1.**` + `**Q1: B**`) is parsed (PTCB manuscripts hold 694 such stems in `part-0*`); (c) `source_overlap --ref A --ref B` flags a 12-word run from B.
  - `test_domain_mix.py`: an exam file tagged 26/20/28/12/14 passes; 27/19/28/12/14 fails; a missing tag fails; a `core` tag in an exam fails; chapter files report counts against the allocation table (02 = 30 core, 03 = 109 d1, 04 = 84 d2, 05 = 58 d3, 06 = 60 d3, 07 = 50 d4, 08 = 59 d5) and fail on mismatch only when `--strict` (used from Task 15).
- [ ] **Step 2:** `python3 -m pytest qa/tests -q`. Expected: the new tests FAIL.
- [ ] **Step 3: Implement.** Make `cross_dupe --also` repeatable (compare book×sibling pairs only, never sibling×sibling). `source_overlap --ref` is already repeatable — confirm. Write `qa/domain_mix.py`. Confirm each sibling dir parses > 0 items (print counts: TEAS, HESI 800, PTCB ≥ 690); a sibling that parses 0 items is a silent-pass trap — STOP if so.
- [ ] **Step 4:** pytest all pass; `bash qa/run_all.sh` runs without a traceback (item-count FAILs on stubs are expected).
- [ ] **Step 5: giveaway_check calibration.** Fixtures: an exam stem whose scenario and key appear verbatim in a chapter teaching example or rationale → BLOCKING; a chapter item that practices a fact its own chapter teaches → ADVISORY (HESI ruling, ledger line 26). Choose `CHECK_TAGS` (None vs a subset) so the exam probes cover every domain without drowning in advisory noise; record the Ruling. Exact-form matching only — close forms are still checked by hand.
- [ ] **Step 6: Refcache.** Fetch and cache as plain text in `tools/refcache/` (one file per source, URL + fetch date on line 1) every free source the book will fact-check against: OSHA 29 CFR 1910.1030; Pub. L. 106-430 summary; CDC hand hygiene, 2007 Isolation Precautions (relevant sections), CDC PPE sequence; CDC "Ready? Set? Test!"; HHS HIPAA Privacy Rule summary; Joint Commission NPSG patient-ID page; MedlinePlus venipuncture, heel stick, blood culture, GTT, PKU/newborn screening, drug/alcohol testing pages; FDA 21 CFR 630.10; CDC/HRSA newborn screening; VCU order-of-draw guide 2025; Michigan MLabs order-of-draw sheet; Rush tube guide; WHO *Guidelines on Drawing Blood* 2010 (text); Howie 2011; StatPearls pages used. Set `source_overlap.DEFAULT_CORPUS` to this refcache. Do not cache the NHA test plan text as teaching material — cache it only as a **reference corpus** so source_overlap proves no task statement is transcribed.
- [ ] **Step 7: CONVENTIONS.md** (adapted from HESI): tags; item format; the no-sibling-reuse rule and mandatory hand comparison list; shared_runs 7 rule; VERIFY/two-source rule and the 19 SME-care facts; CLSI rule; trademark/claims rules; generic-equipment rule; FLASH_RE trap; key-letter rules; "reports never print key letters"; US spelling list; figure rules (label every cap in text); every HESI lesson in this plan's Global Constraints.
- [ ] **Step 8: ITEM-FORMAT.md** rewritten for phlebotomy: stem/option/key/rationale Markdown, `<!-- TAG: dN -->`, VERIFY placement, `<!-- FACT-CHECK: ... -->` for scenario facts, rationale template ("Correct: ... Why not the others: A ..., B ..., D ..."), one worked phlebotomy example (not reused in the book).
- [ ] **Step 9 (REVIEW STOP):** `task02-review.md`: pytest output, sibling parse counts, giveaway ruling, refcache list with URLs.

### Task 3: Front matter and Ch1 "The CPT exam decoded" (due Fri Oct 16)

- [ ] **Step 1: Front matter.** Title page; copyright page with the verbatim disclaimer, AI-assistance-free claims only, "always follow your facility's procedure and your instructor"; "every question is printed in this book — no downloads, links or email sign-ups"; how to use the book; 4-week, 2-week and weekend study plans that reference only real chapters (02–10, 99). New prose: the HESI front matter was itself flagged for paraphrasing TEAS (HESI Task 3) — do not reuse either sibling's front-matter sentences; shared_runs 7 vs all three = 0 apart from the mandated disclaimer pattern.
- [ ] **Step 2: Chapter 1.** Version (Jan 7, 2026; 2024 job analysis); 120/100/20 items, 2 h; domain table with counts; the scaled score explained (200–500, pass 390, form-equated, NOT a percent; domain bands Above/Near/Below); eligibility (HS/GED + pathway + 30 venipunctures and 10 capillary sticks); delivery (school, PSI, live remote); fee "$134 at NHA's store as of October 2026; check nhanow.com, since fees change"; retakes; renewal (2 years, 10 CE); built-in exam calculator allowed, personal calculators banned; test-day plan; "follow your facility's procedure". No pass rate, no options-per-item claim.
- [ ] **Step 3:** Build; render and look at pages 1–10. Greps on source and PDF: `NHA®|CPT®|CPT code|official|actual exam|guarantee` = 0; UK spelling = 0; every Ch1 fact maps to an EXAM-FACTS row (reviewer table).
- [ ] **Step 4:** Gates: punct_tell, padding_tell, absolutes, shared_runs 7 ×3, source_overlap (refcache incl. the test plan + ×3).
- [ ] **Step 5 (REVIEW STOP):** reviewer fact-checks every claim against EXAM-FACTS (claims table: claim / row / verdict).

### Task 4: Figures F1–F14 (due Tue Oct 20)

Figures are built before the procedure chapters cite them (the spec's Nov 9–20 window becomes the Task 14 audit). Facts in figures are VERIFY'd first.

- [ ] **Step 1: Two-source VERIFY for figure facts** (SME-care items 1–3, 4, 7, 8, 9, 13 of spec §5): venipuncture order of draw incl. red vs gold placement and yellow ACD / royal-blue variants; discard tube with a winged set; capillary order; commonly published inversion numbers ("follow the manufacturer"); gauge/color conventions and insertion angle range; heel-stick safe zones and depth limit; blood-culture bottle order for syringe vs winged set; antecubital vein ranking. Write the rows straight into `SME-PUNCHLIST.md` (two URLs each, Y/N, hedge text where sources differ).
- [ ] **Step 2: Original SVGs** in `figures/src/` → rendered for print: F1 order-of-draw chart; F2 tube guide table (cap, additive, action, inversions, sample type, common tests); F3 antecubital H and M patterns with first-choice ranking; F4 dorsal hand veins; F5 infant heel-stick safe zones; F6 finger-stick site and lancet orientation (across the fingerprint whorls); F7 bevel-up and insertion angle; F8 centrifuged tube (serum vs plasma, buffy coat, gel); F9 chain of infection; F10 PPE donning/doffing (CDC sequence, paraphrased); F12 hemostasis; F13 gauge vs diameter; F14 blood-culture bottle sequence.
- [ ] **Step 3: Servier:** F11 capillary bed and vein valve; search the remaining Servier vein pages for upper-limb vein art and use one for F3 only if it fits. Store originals in `figures/servier/` with the verbatim credit line.
- [ ] **Step 4: Checks.** Every SVG parses as XML (`python3 -c "import xml.dom.minidom,sys;[xml.dom.minidom.parse(f) for f in sys.argv[1:]]" figures/src/*.svg`); every cap labeled in text; greyscale + deuteranopia + protanopia renders (Pillow matrix) viewed side by side; `tools/figtools/build_legibility_test.py` at print size (minimum label size legible); no figure resembles a sibling figure (HESI Fig 8.x hearts/vessels) or a lab/manufacturer chart layout; `figures/SOURCES.md` row per figure; captions new (HESI captions echoed TEAS — ledger line 72).
- [ ] **Step 5 (REVIEW STOP):** reviewer views every figure at print size and in the color-blind renders, re-fetches 5 VERIFY rows, and checks F1/F2/F14 against both sources.

### Task 5: Ch2 Core knowledge (30) (due Mon Oct 19)

- [ ] **Step 1:** Teaching: circulatory A&P for phlebotomy (heart flow only as needed, arteries/veins/capillaries, F11), arm/hand/foot veins (cross-ref F3/F4), blood components and serum vs plasma (F8), ABO/Rh, hemostasis and coagulation (F12), terminology (prefixes/suffixes used in the lab), pre-analytical error. 30 items tagged `core`, scenario-flavored where possible. FETCHED VERIFY tags.
- [ ] **Step 2: Highest sibling-overlap risk in the book** (TEAS 04, HESI 06/08 cover the same A&P). Before drafting, the implementer reads those sections and lists the sibling framings to avoid (examples, analogies, option sets on blood components, valves, ABO). Every sentence written fresh.
- [ ] **Step 3: Gates:** measure, punct_tell, outlier_tell, padding_tell, absolutes, cross_dupe ×3 = 0, source_overlap (refcache + ×3) = 0, **shared_runs 7 ×3 = 0** (stock stems excepted), giveaway (advisory), fig_credit_check, domain_mix (30 core).
- [ ] **Step 4:** Self blind check (keyless copy). Report agreement count only, never letters.
- [ ] **Step 5 (REVIEW STOP):** **Opus blind solve** of all 30 (target 30/30); fact-check every VERIFY'd claim against its fetched source; **hand comparison** against TEAS 04, HESI 06 and 08 option skeletons; build and view the chapter pages.

### Task 6: Ch3 Safety & compliance — D1 (109) (due Fri Oct 23)

- [ ] **Step 1:** Teaching: OSHA Bloodborne Pathogens Standard (exposure control plan, HBV vaccine, engineering and work-practice controls), Needlestick Safety and Prevention Act, sharps and biohazard disposal (manufacturer's fill line), exposure response (needlestick, splash, spill), standard and transmission-based precautions (airborne/droplet/contact), PPE donning/doffing (F10), hand hygiene, chain of infection (F9), HIPAA/PHI, scope of practice and ethics (no copied NHA code text), QC logs (fridge/freezer, POC), CPR/codes and first aid (bleeding, falls, syncope, hypo/hyperglycemia), incident reporting. 109 items `d1`.
- [ ] **Step 2:** May be drafted in two parts (`drafts/ch3-a.md` Q1–55, `drafts/ch3-b.md` Q56–109) by two opus implementers in parallel; the controller concatenates and re-runs measure on the whole file (key windows across the seam).
- [ ] **Step 3: Gates:** as Task 5, plus domain_mix (109 d1). Hand-comparison list: PTCB `part-03-patient-safety.md`, `part-05-federal-2026.md`, `part-07-practice-tests.md` (HIPAA, infection control, OSHA items).
- [ ] **Step 4 (REVIEW STOP):** Opus blind solve of 109 (two reviewers in parallel OK), fact-check sample of 30 VERIFY'd claims re-fetched (OSHA/CDC/HHS), sibling hand comparison, page view.

### Task 7: Ch4 Patient preparation — D2 (84) (due Tue Oct 27)

- [ ] **Step 1:** Teaching: requisitions (STAT, timed, routine, fasting); patient ID with two identifiers (Joint Commission NPSG, fact-check only); outpatient vs inpatient ID; consent types (implied, informed, expressed) and guardians, refusal; fasting/basal state, medication timing; interviewing for allergies (latex, antiseptic), fainting history, mastectomy, fistula/graft; positioning; venipuncture site selection (F3, F4; sites to avoid; below an IV); non-blood specimen instructions (urine clean catch, stool, sputum, semen); registration, insurance and ICD-10-CM basics (never "CPT codes"); communication, diversity, pronouns. 84 items `d2`.
- [ ] **Step 2: Gates:** as Task 5, plus domain_mix (84 d2), trademark grep for "CPT code" = 0.
- [ ] **Step 3 (REVIEW STOP):** Opus blind solve of 84; fact-check sample 20; sibling hand comparison (PTCB patient-safety ID items); page view.

### Task 8: Ch5 Routine collections I — equipment, tubes, order of draw — D3 (58) (due Fri Oct 30)

- [ ] **Step 1:** Teaching: needles, gauges and lengths (F13), holders, winged sets, syringes and transfer devices, safety devices; tube colors, additives and actions, tests per tube (F2); **order of draw** (F1) and carryover; discard tube; fill and the 9:1 citrate ratio; inversions ("follow the manufacturer"); equipment QC (expiry, vacuum). CLSI rule: "commonly published by U.S. clinical laboratories, based on CLSI guidance"; no CLSI quotation. Generic names only (brand grep = 0: `Vacutainer|Microtainer|BD |Becton|Greiner|Sarstedt|Monoject|Tempus|BacT|Bactec`).
- [ ] **Step 2:** Any volume/ratio arithmetic in `calc_check` form; answer_check, distractor_check, calc_check PASS.
- [ ] **Step 3: Gates:** as Task 5, plus domain_mix (58 d3) and brand grep.
- [ ] **Step 4 (REVIEW STOP):** Opus blind solve of 58; **every** order-of-draw, additive and inversion claim re-checked against both punch-list sources; tube-color items must be solvable from the printed label text alone (no color-only cue); page view incl. F1/F2 in context.

### Task 9: Ch6 Routine collections II — the draw, capillary puncture, complications — D3 (60) (due Tue Nov 3)

- [ ] **Step 1:** Teaching (procedures as plain ordered lists — FLASH_RE trap): tourniquet placement and ≤1-minute limit, palpation, antisepsis and drying, anchoring, bevel-up and angle (F7), tube changes, blood-flow troubleshooting (needle position, tube vacuum, collapsed vein); capillary/dermal puncture (finger site F6, heel zones F5, depth, wiping the first drop, capillary order of draw); complications (hematoma, syncope, petechiae, nerve injury, arterial puncture, seizures, diaphoresis/nausea) and responses; post-care; labeling at the bedside. 60 items `d3`.
- [ ] **Step 2:** After Task 8's fix round, re-run giveaway and in-book cross_dupe across 05+06 (same domain, highest internal-echo risk).
- [ ] **Step 3: Gates:** as Task 5, plus domain_mix (05 + 06 = 118 d3).
- [ ] **Step 4 (REVIEW STOP):** Opus blind solve of 60; fact-check sample 20 incl. all heel-stick/tourniquet numbers; sibling hand comparison; page view incl. F5–F7.

### Task 10: Ch7 Special collections and POCT — D4 (50) (due Thu Nov 5)

- [ ] **Step 1:** Teaching: blood cultures (skin prep and contact time, aerobic/anaerobic bottle order per collection method — F14, two-source hedge, volumes); pediatric and geriatric collections and volume limits (Howie 2011, fact-check only; any % calculation in calc_check form); line draws (assist role); newborn screening on filter paper; donor phlebotomy (FDA 21 CFR 630.10 thresholds); throat, nasal and wound swabs; POCT (glucose, Hgb/Hct, urine hCG, urinalysis) with QC — concepts, no universal critical values; tolerance tests (GTT timing and instructions, 2-h postprandial); blood alcohol (non-alcohol antiseptic, chain of custody); drug screens. 50 items `d4`.
- [ ] **Step 2: Gates:** as Task 5, plus domain_mix (50 d4), calc gates.
- [ ] **Step 3 (REVIEW STOP):** Opus blind solve of 50; fact-check every blood-culture, donor and pediatric-volume claim against both sources; sibling hand comparison (PTCB for POCT/CLIA); page view incl. F14.

### Task 11: Ch8 Processing — D5 (59) (due Fri Nov 6)

- [ ] **Step 1:** Teaching: specimen handling (temperature, light, time — bilirubin light protection, ammonia/lactate chilling, cold agglutinins/cryoglobulins at 37 °C); clotting time before centrifuging, separation limits; centrifuging and balance; aliquoting; rejection criteria (hemolysis, QNS, unlabeled, wrong tube, underfilled citrate); chain of custody; transport and packaging (specimen bag, research air waybill concepts); LIS entry; critical values (concept, facility-defined) and reporting; recollection. 59 items `d5`.
- [ ] **Step 2: Gates:** as Task 5, plus domain_mix (59 d5).
- [ ] **Step 3 (REVIEW STOP):** Opus blind solve of 59; fact-check sample 20 (all special-handling temperatures); hand comparison; page view. After approval: **all chapters 02–08 complete = 450**; `domain_mix` chapter report matches the allocation table.

### Task 12: Practice Exam 1 — 100 items, single timed section (due Tue Nov 10)

- [ ] **Step 1: Banned-target list.** The controller compiles, from approved 02–08: every chapter item's scenario+key pair and every teaching worked example. Exam items must not reuse a chapter scenario or have its key stated in a chapter rationale (giveaway_check reads rationales — HESI ledger line 89; close word forms still hand-checked).
- [ ] **Step 2: Draft in two parts** (parallel opus implementers): `drafts/exam1-a.md` Q1–50 and `drafts/exam1-b.md` Q51–100, each 13 d1 / 10 d2 / 14 d3 / 6 d4 / 7 d5, mixed order (no domain blocks), entry-level scenarios, Core Knowledge woven in. Each part passes all gates standalone (incl. its own max run ≤ 2, rep4 0).
- [ ] **Step 3: Merge** with `python3 tools/merge_exam.py --exam 1` → `manuscript/09-practice-exam-1.md` (h1 contains "Practice Exam"; one heading `## Practice Exam 1 (100 questions, 100 minutes)`; intro: time it at 100 minutes ≈ the real pace, answer on a separate sheet, keys in the back matter). Then on the merged file: `measure.py` **with** sequence gates (the Q49–Q52 seam must not create a run of 3 or a repeat window — fix by swapping option order inside an item, never by changing content), `exam_sections.py` (100/100), `domain_mix.py` (exactly 26/20/28/12/14).
- [ ] **Step 4: Gates:** full `run_all.sh` ALL PASS; shared_runs 7 ×3 = 0; giveaway_check (exam vs teaching + glossary + all rationales) = 0 BLOCKING. Build; `page_split_check` = 0; check the 9.5 pt key pages are legible.
- [ ] **Step 5 (REVIEW STOP):** **Opus blind solve of all 100** (keyless copy, target 100/100); key-integrity check (rationale letters match options, by script and by hand); fact-check sample 25; sibling hand comparison (TEAS/HESI practice exams, PTCB part-07). Reviewer report states agreement only — no keys.

### Task 13: Practice Exam 2 — 100 items, all new (due Fri Nov 13)

- [ ] **Step 1:** As Task 12, but every item new against Chapters 2–8 **and Exam 1** (in-book cross_dupe incl. 09; banned-target list extended with Exam 1 scenarios). Drafts `drafts/exam2-a.md`, `drafts/exam2-b.md` → `merge_exam.py --exam 2` → `manuscript/10-practice-exam-2.md` with `## Practice Exam 2 (100 questions, 100 minutes)`.
- [ ] **Step 2:** Same gates as Task 12 Step 3–4 on 10-, plus a cross-exam check: no scenario frame or patient name shared with Exam 1.
- [ ] **Step 3 (REVIEW STOP):** Opus blind solve of 100; key integrity; fact-check sample 25; hand comparison. **User decision point (spec §10 slip rule):** if this task is not approvable by Nov 13, the user chooses between (a) holding 650 and compressing Tasks 14–15, or (b) cutting Exam 2 to 50 items → 600 total, which changes `EXPECTED_TOTALS`, SUBTITLE, cover badge, listing and domain_mix targets (13/10/14/6/7). Decide before cover concepts lock their counts (Nov 18).

### Task 14: Back matter, SME punch list, figure audit (due Fri Nov 20)

- [ ] **Step 1: Back matter** (`99-back-matter.md`, budget ≤ 14 pp incl. exam keys):
  - Answer keys with rationales and domain tags for both exams (relocated from 09/10 at build; 9.5 pt).
  - Score-by-domain worksheet: count correct per domain → percent per domain; no pass/fail line, no 390 conversion.
  - Tube & order-of-draw quick reference (F1/F2 reprinted compactly or a new summary table — same facts, new wording).
  - Glossary — giveaway-scanned (`# Glossary` heading runs to the next `# `).
  - Sources (approved free sources by name and URL; CLSI named only as the basis of lab practice, never quoted) and figure credits via `tools/build_figure_credits.py` (Servier line verbatim).
  - About the author (Leah Brennan, consistent with TEAS/HESI, no credentials invented).
  - Re-enable any skipped figure-credit tests.
- [ ] **Step 2: SME-PUNCHLIST.md:** one row per VERIFY tag and per FACT-CHECK comment across 02–10 and 99; each fetched fresh and cleared with evidence (URL, quote location, Y/N). The 19 SME-care facts each show two independent sources and the hedge text actually printed. `grep -c '| N |' SME-PUNCHLIST.md` = 0. Citation corrections are applied as same-line tag edits (HESI ledger line 102). Optional external CPT/PBT reviewer runs in parallel on the 19 rows (not a gate).
- [ ] **Step 3: Figure audit:** every figure referenced in text and discussed; fig_credit_check = 0; SOURCES.md chapter numbers current; color-blind/greyscale renders re-viewed in the built PDF; unused figure files left unprinted.
- [ ] **Step 4:** giveaway_check incl. glossary + quick reference vs both exams = 0 BLOCKING; run_all ALL PASS; full build; page count recorded against the 265 budget (if > 275 here, flag now, before Task 15).
- [ ] **Step 5 (REVIEW STOP):** reviewer re-fetches 30 random punch-list rows, all 19 SME-care rows, and views every back-matter page.

### Task 15: Final QA, publish edition, build, TOC, print-cost gate (due Tue Nov 24)

- [ ] **Step 1:** `bash qa/run_all.sh` → ALL GATES PASS (incl. ×3 cross-book). `python3 -m pytest qa/tests -q` → all pass. `python3 qa/domain_mix.py manuscript --strict` → PASS. shared_runs 7 ×3 → 0 (stock stems excepted, listed).
- [ ] **Step 2:** `python3 strip_verify.py` → VERIFY count 0 in `manuscript-publish/`, keys byte-identical, totals `650/650/0`. If `flash` ≠ 0, find the `**1. ` paragraph (FLASH_RE trap) and relabel it in `manuscript/` (e.g. `**Step 1:**`), never by editing the publish copy.
- [ ] **Step 3: Publish build:**
  ```bash
  MANUSCRIPT_DIR_OVERRIDE=manuscript-publish python3 generate_book.py --html --pdf --docx
  python3 ../../build_toc.py . --src manuscript-publish --include-back
  python3 ../../fix_docx_toc.py output/NHACPT-Kindle.docx
  ```
  Always rebuild HTML and PDF together (`--pdf` alone renders stale HTML — memory trap). TOC includes back matter (quick reference, glossary) via `--include-back`. DOCX: TOC links > 0, media count = unique figures.
- [ ] **Step 4: Checks on the built PDF** (`pdftotext`):
  - page_split_check = 0;
  - leak grep (case-sensitive) = 0: `VERIFY|FACT-CHECK|PLACEHOLDER|TODO|TARGET|TAG:|SRC:|<!--`;
  - UK spelling grep = 0: `colour|haemo|anaem|haemat|centre|licence|practise|litre|foetal|oedema|oesoph`;
  - trademark/claims grep = 0: `NHA®|CPT®|CPT code|official|actual exam|guarantee|proven|#1`;
  - brand grep = 0 (Task 8 list);
  - stem count in PDF = 650.
- [ ] **Step 5: Print-cost gate.** Page count from `pdfinfo`. Royalty = 0.6 × 34.99 − (1.00 + 0.0402 × pages); confirm in KDP's calculator (standard color, 8.5×11, white). Reference: 265 pp → $11.65 print / **$9.34**; 275 pp → $8.94; 280 pp → $8.74.
  - ≤ 275 pp: PASS.
  - 276–280 pp: report; trim (answers 9.5 pt already, remove forced page breaks before exam intros, tighten figure sizes) before proceeding.
  - **> 280 pp: STOP** and report options to the user: trim, cut Exam 2 to 50, or price.
  - Set `PAGE_COUNT` in `generate_book.py` and `compose_cover.py` to the real count; the spine width follows (pages × 0.002252 in).
- [ ] **Step 6:** Visual pass: title, copyright, TOC, Ch1 opener, every figure page, 15 random pages, both exam openers, a key page at 9.5 pt, worksheet, quick reference, credits.
- [ ] **Step 7 (REVIEW STOP):** report page count, royalty, gate outputs.

### Task 16: Cover — concepts, user pick, iteration (due Tue Dec 1)

House cover rules (memory): bestseller style — huge title, bold band, true-count badge, big confident stock photo; code-composited live text at 300 DPI on a text-free Pexels/Unsplash photo (license logged in `cover/*-SOURCE.txt`); no ChatGPT covers; no white barcode box (keep the bottom-right back corner clear); spine text 0.375 in from trimmed top/bottom **measured in rendered pixels** (rotated text pivots on its center); show every concept at full size AND at 150 px, side by side with the TEAS (G2) and HESI (P) covers to prove distinctness.

- [ ] **Step 1 (start Wed Nov 18, PAGE_COUNT 265 placeholder): 3 concepts** in `compose_cover_v2.py` styles: **C1** crimson/burgundy + teal photo hero (spec P1: huge "NHA PHLEBOTOMY", teal "EXAM STUDY GUIDE" band, "650 PRACTICE QUESTIONS" starburst, charcoal subtitle band, gloved hands with a rack of evacuated tubes, no visible brand logos, no faces without a model release); **C2** plum/mint photo hero; **C3** deep-teal/coral premium code-drawn (HESI-P-like quality, distinct palette and shape, via `cover_waves.py` techniques). Badge and every count = the built book. Back cover: description copy (new — not TEAS/HESI back-cover lines, HESI ledger line 107), verbatim disclaimer, no QR.
- [ ] **Step 2 (USER PICK, by Mon Nov 23):** present full-size + 150 px comparison. The user picks one.
- [ ] **Step 3: Up to 3 iteration rounds in the user's style** (Nov 24 – Dec 1; HESI took 6 concepts across 2 days, so budget for rejection): each round = revised render at full size + 150 px + the full audit. If the user rejects the direction entirely, start a new 3-concept round in the bestseller style within the same window.
- [ ] **Step 4: Final:** set the real PAGE_COUNT from Task 15; build wrap PDF + eBook JPG; full audit ALL PASS (KDP dimensions for the real page count, spine clearance in pixels, barcode corner clear, contrast, 150 px legibility); render and LOOK at the wrap and the eBook cover (geometry checks miss unreadable covers — memory). Delete unchosen concept files and photos on the user's say-so; keep `compose_cover.py` (v2 imports it).
- [ ] **Step 5 (USER REVIEW STOP).**

### Task 17: KDP listing (due Wed Dec 2)

- [ ] **Step 1: `KDP-LISTING.md`:**
  - Title `NHA Phlebotomy Exam Study Guide`; subtitle = SUBTITLE exactly; author Leah Brennan.
  - Description (≤ 4,000 chars; **no angle brackets** — KDP blocks them; counts = book; "organized around the five domains of NHA's current CPT test plan (introduced January 2026)"; no superlatives, no "official/actual", no brand names; disclaimer line).
  - 7 keywords from amazon.com autocomplete (record the query and date per keyword); no trademark-only stuffing, no "CPT codes".
  - 3 categories verified in KDP's picker (paperback and Kindle separately).
  - Pricing: paperback $34.99 (royalty from the Task 15 page count), Kindle $12.99 70% KDP Select; Expanded Distribution OFF; Australia excluded for the paperback.
  - AI questionnaire answers written out (text / images / translation / tool) — **KDP prefills from the last book; re-check every field**.
  - Upload file list (exact filenames from `output/`).
  - Pre-publish checklist (title ID check by h1 + uploaded filename; DOCX not EPUB for Kindle; read the "Uploaded on …" stamp; previewer 0 issues).
- [ ] **Step 2:** Consistency check script/grep: cover badge count = subtitle count = description counts = PDF stem count (650) = exam counts (2 × 100); the same for "2 full-length".
- [ ] **Step 3 (REVIEW STOP):** user reviews the listing.

### Task 18: Final verification and sign-off package (due Fri Dec 4 — USER SIGN-OFF GATE)

- [ ] **Step 1 (Thu Dec 3):** Clean rebuild from `manuscript-publish/` (strip_verify re-run if any source changed since Task 15); re-run Task 15 Steps 1–4 and the cover audit at the final page count; DOCX TOC fixed.
- [ ] **Step 2:** Sign-off packet in the ledger dir: final page count and royalty; gate summary; SME punch-list totals (rows, Y, N = 0); blind-solve totals per chapter/exam (agreement only); upload file list with sizes and checksums; cover and eBook thumbnails; listing.
- [ ] **Step 3 (Fri Dec 4, USER SIGN-OFF GATE):** no upload without the user's explicit sign-off on all files.

### Task 19: KDP upload — Claude drives, the user confirms every irreversible step (Tue Dec 8; resubmit Thu Dec 10)

Submit Tue–Thu, US business hours (account posture). Confirm the title ID on every page (h1 + filename) before any upload.

- [ ] **Step 1: Paperback** (Tue Dec 8): details (title, subtitle, author, description via CKEditor, keywords, categories), content (standard color, white, 8.5×11, no bleed, glossy; interior `NHACPT-KDP.pdf`; cover wrap PDF; AI questionnaire re-checked field by field), previewer → **STOP and ask before Approve** (Approve auto-advances to pricing). Pricing page: enter nothing and **click nothing — including Save as Draft — until the user's explicit Publish OK**; then set $34.99, Expanded Distribution OFF, Australia excluded, and Publish on the user's word.
- [ ] **Step 2: Kindle:** create from the paperback's title; upload `NHACPT-Kindle.docx` (not EPUB) and the eBook cover; verify the "Uploaded on …" stamp and conversion complete; previewer flags explained. Pricing page: same rule — **no clicks before the Publish OK**; then $12.99, 70%, KDP Select.
- [ ] **Step 3:** Record title IDs, ISBN, ASIN, print cost and royalties in memory (`project_phlebotomy_cpt_book1.md` + MEMORY.md line). Monitor review Dec 8–11; if rejected, fix and resubmit Thu Dec 10 with user approval. Target live **Tue Dec 15**.

---

## Self-Review

**Spec coverage:**

| Spec section | Task(s) |
|---|---|
| §1 positioning (honest counts, color, weighting) | 3, 12, 13, 16, 17 |
| §2 exam facts | 3 (Ch1), Global Constraints |
| §3 claims and trademark | 2, 3, 15, 16, 17, 18 |
| §4 content independence | 2 (gates), every content task (shared_runs + hand comparison) |
| §5 accuracy (VERIFY, 19 SME-care facts, CLSI rule, blind solve, domain_mix) | 4, 5–13, 14 |
| §6 interior architecture and counts | 1 (constants), 5–14, 15 (recount) |
| §7 figures | 4, 14 |
| §8 format and price | 15 (print-cost gate), 17 |
| §9 cover | 16 |
| §10 schedule | Schedule table |
| §11 risks | Review Focus, slip rule in Task 13 |

**HESI lessons folded in:** sibling hand comparison (L28) → Global Constraints + every review; shared_runs 7 mandatory (L57) → every content task; giveaway reads rationales (L89) → Tasks 2, 12–14; per-section sequence gates (L93) → Task 1 ruling (single 100-item section = whole-file gates); answers 9.5 pt (L101) → Task 1; build_toc `--include-back` (L105) → Task 15; FLASH_RE trap (L105) → Global Constraints + Task 15; merge_exam (L93/98) → Tasks 1, 12, 13; no key letters in reports (L73) → Process; opus implementers (L34) → Process; cover rejection cycles (L109–116) → Task 16; pricing-page auto-submit (L119) → Task 19; front matter / captions / back-cover copy echoing the sibling (L31, L72, L107) → Tasks 3, 4, 16.

**Counts:** 30 + 109 + 84 + 58 + 60 + 50 + 59 = 450; exams 2 × 100 = 200 at 26/20/28/12/14; total **650** ✓.
