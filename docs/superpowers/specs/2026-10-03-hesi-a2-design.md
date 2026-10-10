# HESI A2 Study Guide — Book 2 of the nursing-entrance line — Design

**Date:** 2026-10-03 · **Status:** DESIGN (awaiting user review)
**Working dir (to create):** `/home/development1/Desktop/kbp/HESI/Book-01-HESI-A2/`
**Pen name:** `Leah Brennan`, the same author as the TEAS sibling. **Format:** full colour, 8.5×11, $41.99 paperback / $12.99 Kindle (user decision, 2026-10-03).

## 1. Why this book

- The TEAS sibling (`TEAS/Book-01-TEAS7/`) went live on 2026-10-01 in both formats. Kindle ASIN: B0HLPZZBDC.
- HESI A2 is the other major nursing-school entrance exam.

Amazon shelf on 2026-10-03:

| Title | Best Sellers Rank | Price | Notes |
|---|---|---|---|
| HESI official | #6.1k | $37.71 | |
| Smart Edition (full colour) | #10.3k | $35.99 | |
| Mometrix | #16.1k | — | |
| Learning Press (full colour, 174pp) | #88.6k | $37.89 | indie, May 2026 |
| Lydia Morrison | #88.7k | $28.99 | indie, May 2026 |

The two May-2026 indie books are already ranking, so new entrants can still break in. This book also reuses the TEAS toolchain, figures, QA gates and cover system, which makes it the fastest build available.

## 2. Exam facts

The primary source is Elsevier's HESI A2 brochure (hosted by UC Davis), corroborated by school pages, which are secondary sources. Full notes with URLs: scratchpad `hesi-facts.md`, to be copied to `EXAM-FACTS.md` at Gate 0.

| Section | Items (scored + pilot) | Time (Elsevier recommended) | Official topics |
|---|---|---|---|
| Mathematics | 55 (50+5) | 50 min | add/subtract/multiply/divide, fractions, decimals, ratio & proportion, household measures, general math facts |
| Reading Comprehension | 55 (50+5) | 60 min | main idea, meaning of words in context, inference |
| Vocabulary & General Knowledge | 55 (50+5) | 50 min | general and health-care vocabulary |
| Grammar | 55 (50+5) | 50 min | parts of speech, common grammatical errors |
| Biology | 30 (25+5) | 25 min | water, biological molecules, metabolism, cells, cellular respiration, photosynthesis |
| Chemistry | 30 (25+5) | 25 min | matter, equations & reactions, periodic table, atomic structure, nuclear chemistry, bonding |
| Anatomy & Physiology | 30 (25+5) | 25 min | terminology, structures and systems |
| Learning Style / Personality Profile | 14 / 15 | 15 / 15 min | ungraded; described only, no practice items |

**General facts:**
- Each school chooses which sections its applicants take.
- Scores are a percentage per section plus composites.
- Each school sets its own cutoff; 75–80% is typical (secondary sources).
- A basic on-screen calculator in Math is school-controlled (secondary source).
- Delivery: Prometric (in person or ProProctor remote) or the school's own lab.
- The fee and retake rules are set by the school (secondary: $51–$125).

**Never state as universal:** cutoffs, which sections are required, calculator availability outside Math, fees, retake rules.

**Excluded:** Physics. It is absent from Elsevier's brochure and from Elsevier's own review book (user decision). Chapter 1 notes that some schools may add sections; readers should check with their program.

**UNVERIFIED (Gate 0 must resolve or keep hedged):**
- whether the HESI NG platform changes content or item types;
- whether military time and conversions are official Math topics (teach them as "commonly tested" without claiming they are official);
- the HESI® trademark registration status.

## 3. Claims and trademark

- Name the exam ("HESI A2", "HESI Admission Assessment") only to identify what the book prepares for.
- **Disclaimer** on the copyright page and back cover: "HESI is a registered trademark of Elsevier Inc., which does not sponsor or endorse this product."
  - Use the ® symbol only if Gate 0 confirms the registration on USPTO. Otherwise use the wording without ®.
- **Never claim:** real exam questions, a guaranteed score, a universal cutoff, or Elsevier endorsement.
- **No QR or online-only content.**
- Every count on the cover and in the listing must equal the built book.

## 4. Content independence from TEAS (account-safety rule)

KDP penalizes substantially duplicated content across books, and the account is one strike from termination. Therefore:

- **Every question, rationale and passage is NEW.** No TEAS item, stem, option set or explanation may be reused or lightly paraphrased.
- `qa/cross_dupe.py` runs over the HESI manuscript **and** the TEAS manuscript together, including the number-swap and same-numbers rules. The result must be 0.
- **Teaching prose:** may cover the same concepts, but must be freshly written. A cross-book n-gram check (`qa/source_overlap.py` pointed at the TEAS manuscript as a second reference corpus) must find **no shared runs of 12 or more words**.
- **What may be reused freely:** the toolchain, QA gates, CSS and cover system. Figures may also be reused; they are licensed (Servier CC BY 4.0) or original, and are credited the same way.

## 5. Interior architecture (~300pp, 800 printed items)

| # | Chapter | Items |
|---|---|---|
| 00 | Front matter: how to use the book; study plans (6-week / 2-week / weekend) | — |
| 01 | Exam decoded: sections, times, school-chosen sections, scoring and cutoffs, on-screen calculator, test-day plan, "confirm with your program" | — |
| 02 | Mathematics: whole numbers, fractions, decimals, percents, ratio & proportion, household and metric measures, dosage-style problems, military time and Roman numerals (commonly tested) | 85 |
| 03 | Reading Comprehension: main idea, words in context, inference, author's purpose, fact vs opinion (original passages, health-themed) | 85 |
| 04 | Vocabulary & General Knowledge: high-frequency health-care vocabulary in context (original sentences) | 85 |
| 05 | Grammar: parts of speech, agreement, pronoun case, tense, commonly confused words, punctuation | 85 |
| 06 | Biology | 43 |
| 07 | Chemistry | 43 |
| 08 | Anatomy & Physiology (Servier figures) | 44 |
| 09 | Full-length practice exam: 330 items, Math 55 / Reading 55 / Vocab 55 / Grammar 55 / Bio 30 / Chem 30 / A&P 30, timed per Elsevier's recommended times | 330 |
| 99 | Back matter: formula & conversion sheet, vocabulary word list (words taught in Ch 4), figure credits, about the author | — |

- **Total:** 85+85+85+85+43+43+44+330 = **800**.
- Chapter allocation is proportional to scored counts (50/50/50/50/25/25/25).
- Every item has four options (A–D), one key, and a rationale explaining why the key is right and what is wrong with each other option.
- The practice exam carries its answer key at the end, plus a scoring guide by section (percent correct; the program sets its own cutoff; no pass/fail claim).

## 6. Accuracy model (same as TEAS)

- **Science facts:** tagged `[VERIFY: OpenStax <book> <section>]`, fetched and confirmed, cleared in `SME-PUNCHLIST.md` before publish. OpenStax is a fact-check reference only; it is CC BY-NC-SA, so nothing is copied from it.
- **Vocabulary meanings:** checked against a standard dictionary (Merriam-Webster or MedlinePlus), with a source URL in the punch list.
- **Math:** `calc_check`, `answer_check` and `distractor_check`, plus an independent blind solve.
- **Every chapter and the exam:** an independent opus blind solve. Target agreement: 100%.
- **Gates (copied from TEAS `qa/`):** measure (numeric items exempt), punct_tell, outlier_tell, padding_tell, cross_dupe, giveaway_check, source_overlap, fig_credit_check, page_split_check.
- **US spelling**, checked by grep on the PDF.

## 7. Figures

- Reuse the TEAS figure library (Servier CC BY 4.0 plus original SVGs) where it fits A&P, Biology and Chemistry, with the same credit lines and a SOURCES.md entry for each.
- New original SVGs only where needed, e.g. a household-measure conversion chart or a military-time clock.
- No AI-generated images. No OpenStax images.

## 8. Format, price, listing

- **Format:** 8.5×11, standard colour, white paper, ~300pp.
- **Price:** $41.99 / $12.99, KDP Select, Expanded Distribution if KDP's minimum price allows it.
- **Print-cost gate:** the royalty at $41.99 must be **≥ $12**. If it isn't, trim pages or ask the user.
- **Title:** `HESI A2 Study Guide`.
- **Subtitle:** `Full-Color Review, 800 Practice Questions & a Full-Length Practice Exam`. The final count must match the built book.
- **Kindle:** upload the DOCX, after running `fix_docx_toc`.
- **AI questionnaire:** answered honestly per KDP's definition, the same as TEAS: text = entire work with extensive editing; images = one or a few; tool = Claude.
- **Australian market:** excluded for the paperback, since standard colour is not available there.

## 9. Cover

- Use the same series system as TEAS cover G2: white background, dark panel, chevron ribbon, no photo.
- Give HESI a **distinct accent palette**, e.g. deep plum or navy panel with a teal or coral ribbon, so the two books read as siblings without being confused.
- Present the user with 2 palette options.
- Run the full audit: KDP dimensions, spine clearance, folds, barcode corner kept clear, contrast, and a 150px read.

## 10. Build tooling

- Clone `TEAS/Book-01-TEAS7/`: `generate_book.py`, `strip_verify.py`, `kdp_style.css`, `compose_cover.py`, `qa/`, `tools/`.
- Retitle everything, and reset any book-specific constants (for example, the expected item count in `strip_verify`).
- Every task ends at a **REVIEW STOP**. Claude never runs `git commit` or `git add`. KDP upload happens only with explicit user confirmation at each irreversible step.

## 11. Risks

| Risk | Mitigation |
|---|---|
| Cross-book duplication with TEAS | Cross-book `cross_dupe` and n-gram gates, run over both manuscripts |
| Vocabulary errors | Every vocabulary word has a dictionary source in the punch list |
| Exam-fact drift (HESI NG) | Gate 0 re-check; hedged "confirm with your program" wording |
| Print cost | ~300pp target and the cost gate |
| No sales data yet for TEAS | Accepted by the user (2026-10-03) |

## 12. Gate 0

1. Re-confirm the section counts and times against Elsevier's material.
2. Check the HESI trademark status on USPTO, which decides whether the disclaimer uses ®.
3. Copy the exam facts to `EXAM-FACTS.md` with source URLs.
4. The user confirms this spec.
