# WeldPass Book 3 — CWI Part C: Code Book Navigation (D1.1 & API 1104)

**Date:** 2026-07-02
**Series:** WeldPass CWI exam-prep line, Book 3 of 3 (final book). Follows Book 1 (Part A — Fundamentals, publish-ready) and Book 2 (Part B — Practical, built, SME-gated).
**Pen name:** Cole Brandt (consistent with Book 2).
**Status:** Design approved 2026-07-02. Next step: implementation plan (writing-plans).

---

## 1. Decision record — why hybrid D1.1 + API 1104

Two brutal-verification research passes (competition census + demand verification) produced:

- **Demand (MEASURED — Sumble organizational-adoption, real job/company data):** D1.1 = 855 orgs; API 1104 = 163 orgs (~5x smaller but 6–35x any niche code); ASME / D1.5 / D1.2 / D17.1 = 19–29 each (noise floor).
- **Competition:** The generic "CWI Study Guide 2026-2027" combo shelf is an AI-clone bloodbath — **DEAD ZONE, avoid.** Code-specific Part-C navigation guides (Field 2) are near-empty of self-published titles — **the open door.** Within Field 2: D1.1 most contested (AWS official Code Clinic owns it + generic flood claims it); API 1104 near-empty; ASME emptiest but tiny CWI-exam demand.
- **Decisive finding:** experienced CWIs routinely advise testing Part C on **API 1104 even for structural workers**, because it is ~50 pages vs D1.1's 600+ and far easier to navigate open-book under the clock. So API 1104 over-indexes in *actual exam selection* well above its employment share. The recurring #1 candidate question in every forum is literally "D1.1 or API 1104 — which do I pick?" — and **no existing book answers it.**

**Choice (user, 2026-07-02):** Hybrid. Rationale: a single book that (a) resolves the D1.1-vs-1104 decision, (b) drills both codes in self-contained tracks, and (c) captures both keyword audiences — lands in crowd-free Field 2 while owning the decision keyword. Dilution risk is neutralized by keeping each code's track fully self-contained so either buyer feels it is "their" book.

**Codes covered:** AWS D1.1 (Structural Steel) + API 1104 (Pipeline). ASME/niche codes NOT covered (may get a brief mention in the decision chapter only).

## 2. HARD RULE — copyright (account is one strike from termination)

Reproduce **NO** copyrighted code/standard text (AWS D1.1, API 1104, and any A2.4/A3.0/ASME referenced). The "enacted code = public domain" loophole was refuted in prior research — do not rely on it.

**Copyright-safe navigation apparatus:**
1. **All drills reference clause/table/figure *numbers* + paraphrased scenarios only.** Clause locations and topic-of-a-clause are functional facts, not protected expression (e.g. "which table sets preheat, and how do you reach it in under 90 seconds?"). Never quote or closely paraphrase code sentences.
2. **Zero reproduced code text** anywhere in the book. Whole-book copyright scan must pass clean (same gate as Book 2).
3. **Original "WeldPass Practice Clause Set" appendix** — an invented, format-mimicking mini-code (same tactic as Book 2's "WeldPass Sample Specification Rev.A") so readers who do not yet own the code can rehearse the lookup *motion*. All values invented; clearly labeled WeldPass-original; carries its own end-of-file VALUES-INDEX comment as source of truth for any accept/reject numbers used in drills against it.
4. Front matter carries the AWS non-affiliation disclaimer.

## 3. Architecture — Approach A (universal method + two clean parallel tracks + decision guide)

- **Part 1 — Universal navigation method (code-agnostic, shared):**
  - How Part C really works: open-book, timed, ~2.5–3.3 min/question, "navigate, don't memorize."
  - Anatomy of a welding code: clauses, annexes, tables, figures, commentary.
  - The tab & index system: setting up your code for speed.
  - Reading tables and figures under the clock.
  - The repeatable find-the-clause method (a fixed 4-step lookup).
  - Mixed Review 1.
- **Part 2 — Decision:** "D1.1 vs API 1104 — which code should you pick?" — honest decision guide (page count, navigability, endorsement portability, sector fit). Owns the forum debate.
- **Part 3 — D1.1 track (self-contained):** structure map by clause # · high-frequency lookups & traps · worked navigation drills (find-the-clause bank) · Mixed Review 2.
- **Part 4 — API 1104 track (self-contained):** same shape as Part 3 for API 1104 · Mixed Review 3.
- **Part 5 — Exams & drill:** simulated Part C exam for D1.1 + simulated Part C exam for API 1104 (original scenarios, clause/table numbers only) · rapid-fire clause-location flashcard drill.
- **Back matter:** glossary, cross-sell to Books 1 (Part A) & 2 (Part B), AWS non-affiliation disclaimer.

## 4. Scope & content targets

- **~600 practice items total** (largest in the series; Book 1 = 580, Book 2 = 498). Indicative split:
  - Part 1 shared method (incl. Mixed Review 1): ~150
  - D1.1 track (drills + Mixed Review 2 + Sim Exam 1): ~200 (slight lean to the larger audience)
  - API 1104 track (drills + Mixed Review 3 + Sim Exam 2): ~170
  - Rapid-fire clause-location flashcards: ~80
- **~300–340 pp** PDF.
- **Item format (mirrors series):** teaching beats = *what it is / why it matters / on the test / memory hook*; drill block of MCQs (4 options, no all/none-of-above) + answer key with one-line rationales; navigation drills phrased as timed find-the-clause tasks. `**Q1.**` stems / `**Q1: B**` keys / `A.`–`D.` options force-broken by build regex. Rebalance MCQ answer keys to ~25% A/B/C/D (re-run the rebalance script on every new MCQ file — drafters skew B).

## 5. Build & tooling (clone from Book 2)

- **Folder:** `WeldPass-CWI/Book-03-CodeNav/`. **SLUG:** `CWI-PartC-CodeNav`. **AUTHOR:** Cole Brandt.
- Copy `generate_book.py`, `compose_cover.py`, `kdp_style.css` from `Book-02-Practical/`; edit constants only (SLUG, AUTHOR, PAGE_COUNT, cover strings, manuscript file list). Do NOT introduce `format_cover.py`.
- Build: `python3 generate_book.py` → KDP PDF + EPUB + DOCX. EPUB cover file must be named to match SLUG before EPUB build.
- **Cover:** live-text-on-text-free-photo pattern (no AI-baked lettering → no KDP scan-rejection risk). Blue/steel palette (series-consistent). Front: WELDPASS eyebrow, "CWI EXAM STUDY GUIDE 2026 / Certified Welding Inspector / Part C · Code Book Navigation / AWS D1.1 & API 1104 / ~600 practice Qs / Cole Brandt". Spine: "PART C CODE NAVIGATION". Back: WHAT'S INSIDE + AWS disclaimer; barcode corner kept clear (KDP overlays its own white-backed barcode). Re-run compose_cover.py if page count changes (spine depends on PAGE_COUNT).

## 6. Pricing & listing

- **Paperback: $41.99** (user-set 2026-07-02; premium — most content in the line). **Kindle: $9.99** + KDP Select.
- **KDP-LISTING.md:** title "CWI Part C Exam Study Guide 2026" (or close), keyword-rich subtitle naming both codes + "code book navigation", 7 long-tail keywords (must include "CWI Part C", "AWS D1.1", "API 1104", "code clinic", "welding code navigation"), categories (Tech & Eng › Welding; Study Aids › Professional Exams), HTML description leading with the "which code + pass either" hook.

## 7. Gates before publish (same discipline as Books 1 & 2)

1. **SME GATE** — `SME-PUNCHLIST.md`: every clause-location fact and the practice-clause-set plausibility tagged [VERIFY]; a real CWI/SME must clear all before KDP upload. Not a certified inspector on this end.
2. **Copyright scan** — whole-book, must be clean (no D1.1/API 1104 text).
3. **Answer-key balance** + build-clean (0 blank pages, force-broken Q/A rendering).
4. **KDP-LISTING.md** finalized (keywords/categories/pricing).
5. **Cover** eBook + wrap generated at final page count.
6. User commits git manually (never auto-commit kbp/ books). Conservative KDP posture throughout.

## 8. Out of scope (YAGNI)

- ASME Section IX / B31.x and niche codes (D1.2/D1.5/D17.1) — mentioned only in the decision chapter, no tracks.
- Any reproduced or closely-paraphrased standard text.
- A generic all-three-parts combo edition (that shelf is the dead zone).
- Book 4 / API-1104-standalone — the line is capped at 3 books.
