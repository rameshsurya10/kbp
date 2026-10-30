# CONVENTIONS — NHA CCMA Exam Study Guide 2027 (CCMA Book 1)

Written 2026-10-28 at the scaffold. This is a **real, tracked file in the book
folder** (never a symlink: the Phlebotomy book's CONVENTIONS.md is a dangling
symlink into a gitignored ledger, and SIE lost its ledger copy in a restore).
Modeled on SIE Book 1's rebuilt CONVENTIONS.md.

Precedence: **parser > ITEM-FORMAT.md > this file > PLAN.md.** Exam facts come
only from EXAM-FACTS.md.

## 1. Voice, spelling, layout

- **Author:** Leah Brennan (shared pen name with the NHA CPT/Phlebotomy book).
  Plain, adult, second person; warm but not cute. Honest about limits ("ranges
  vary by source; your facility's policy rules"). No hype, no exclamation marks.
- **US spelling only:** license, center, color, behavior, labor, program,
  anemia, edema, hemoglobin, esophagus, feces, pediatric, orthopedic,
  anesthesia, gynecology, hematology, leukocyte, diarrhea, fetus, ischemia,
  sulfate, catalog, gauze roll (not "bandage roll"). Grep the built PDF for
  `licence|colour|haem|anaem|oedema|oesoph|paediat|orthopaed|faec|foetus|-ise\b`.
- **Units:** US customary first with metric where clinical practice uses it
  (°F with °C; lb with kg; in with cm); mL (capital L), mg, mcg (never µg — a
  "Do Not Use"-adjacent error-prone form), mm Hg, bpm. A leading zero always
  (0.5 mL), never a trailing zero (5 mg, not 5.0 mg) — the book models the TJC
  rule it teaches.
- **B&W interior:** no color wrappers, no meaning carried by color. Tube
  closures are named in words ("light blue top") and figures label every tube
  by name, never by shade alone.
- **Never start a paragraph with `**1. `** (FLASH_RE). Steps are `1. ` lists or
  `**Step 1:**`.

## 2. Exam facts (copy from EXAM-FACTS.md only)

150 scored + 30 pretest = 180 items; 3 hours; scaled 200-500, pass **390 —
never a percent**; domains d1 15, d2 8, d3a 14, d3b 28, d3c 15, d3d 9, d3e 12,
d3f 6, d4 12, d5 12, d6 12, d7 7; current exam launched January 10, 2024 (2022
job analysis); delivery at school, PSI test center or live remote proctoring;
fee $169 (Oct 2026, dated); retakes 30 days / 3 attempts / then 1 year; renew
every 2 years with 10 CE.

**Never state:** a percent equivalent of 390; an item-type claim beyond
"multiple choice"; that this book's questions match the exam's; a pass rate
except the one dated, attributed 2024 NHA figure in Ch1 (EXAM-FACTS §4).

## 3. Claims and trademark (EXAM-FACTS section 9)

- **Never print "CCMA®" or "NHA®".** "National Healthcareer Association®" may
  carry ® (registered, Reg. 4707613). First use in front matter and Ch1:
  "Certified Clinical Medical Assistant (CCMA)"; plain "CCMA" after.
- **Never call the CCMA a "Certified Medical Assistant" or "CMA"** — that is
  the AAMA's live registered mark. If the AAMA credential is mentioned at all,
  once, nominatively: "the CMA (AAMA)", with no claim this book covers it.
- **CPT® (procedure codes) is the American Medical Association's registered
  mark** (Reg. 2384405 / 2793786, Phlebotomy EXAM-FACTS §8). Ch14 is the only
  place procedure codes are taught: first use "Current Procedural Terminology
  (CPT®) codes, maintained by the American Medical Association", plain "CPT
  codes" after. Never reproduce AMA code descriptors; never use a real code
  number + descriptor pair as an example.
- Disclaimer verbatim from EXAM-FACTS §9 on the copyright page, in Ch1, and on
  the back cover. (`qa/source_overlap.py` exempts exactly that text.)
- Allowed: "follows NHA's published CCMA test plan (2022 job analysis)".
- **Banned:** official, NHA-approved, NHA-aligned, endorsed, real/actual exam
  questions, guarantee, pass rate (outside Ch1's dated fact), pass on your first
  try, #1, best, ultimate, proven. No NHA logo.
- **Not medical advice.** Every clinical statement is "what the exam expects a
  CCMA to know"; scope-of-practice and procedures defer to "your facility's
  policy, your state's rules and the provider's order".
- Metadata: no dollar/income figures in title, subtitle, keywords or cover. No
  QR codes, no online-only content. Every count on the cover/listing equals the
  built book (`qa/listing_consistency.py --final`).

## 4. Sources

**Tier 1 — clears a tag alone (government / the exam owner):**
- NHA (nhanow.com, the test plan and the candidate handbook) — **exam facts only**.
- CDC (incl. NIOSH, ACIP schedules, MMWR), OSHA (osha.gov) and eCFR
  (29 CFR 1910.1030, 1910.1200, 1910.151; 21 CFR 1306/1308; 42 CFR 493; 45 CFR
  160/164), CMS (cms.gov, medicare.gov, qpp.cms.gov), HHS/OCR (hhs.gov),
  HRSA/telehealth.hhs.gov, ASTP/ONC (healthit.gov), VAERS.
- FDA (fda.gov, DailyMed), DEA (via eCFR or dea.gov).
- NIH and NLM: MedlinePlus, NHLBI, NIMH, NIDDK, NCI SEER Training, NIH ODS.
  NCBI Bookshelf/PMC articles (StatPearls etc.) are authored by third parties:
  they clear a tag only for clinical-procedure detail no agency page states,
  and the fact is cross-checked against a second source (as in the CPT book).
- USDA/HHS Dietary Guidelines; AHRQ; DOJ ADA.

**Tier 2 — professional and standards bodies, for clinical norms no government
source states:** American Heart Association (CPR/BLS/AED sequence, blood-pressure
categories, ECG norms), The Joint Commission ("Do Not Use" list, National Patient
Safety Goals, two-identifier rule), CLSI (order of draw — proprietary, **never
read or quoted**; teach the published sequence attributed to CLSI), ISMP
(look-alike/sound-alike and error-prone abbreviations), American Academy of
Pediatrics only via CDC/HHS, **World Health Organization** (controller ruling
2026-10-28: WHO *Guidelines on Drawing Blood* (2010) is an intergovernmental
public-health guideline — tier 2; attribute in print, e.g. "WHO's phlebotomy
guidelines"; never quote), and **peer-reviewed articles on NIH PMC** only when no
tier-1/2 page states a technical value (cross-checked by a second source, attributed). A tier-2 fact is **attributed in print** ("per the
American Heart Association") and cached first; it never overrides tier 1.

**Tier 3 — fact-check only, never cited:** hospital or university laboratory
manuals and specimen-collection guides (the CPT book used several); they may
confirm a procedure detail but the printed tag cites a tier-1/2 file.

**Never** cleared or named: prep vendors and competitors (Mometrix, Kaplan,
MED PREP, Clinical Prep Academy, Test Prep Books, Apex, Union Test Prep, Smart
Edition, Ascencia, Newstone…), the AAMA's CMA materials, NHA's paid practice
tests, Wikipedia, consumer-health sites (Healthline, WebMD, Verywell, Medical
News Today), nursing/MA blogs (Nurseslabs, RegisteredNurseRN), Quizlet,
Study.com, Chegg.

- Cache before citing: `python3 tools/fetch_refcache.py tools/refcache` (+
  `index.json`). Several cdc.gov/hhs.gov/fda.gov pages refuse scripted fetches:
  writers fetch them in a browser (or WebFetch for reading) and save the page
  text with line 1 `<URL>\tfetched <date>`, listing the row in
  `tools/refcache/_pending/<NN-file>.json`. Never bypass a site's bot check.
- Tag form: `[VERIFY: <refcache stem> <section>]` on the same line as the claim
  (teaching sentence or key line), never in a stem or distractor.

### 4b. Calculations

Dosage, conversion and BMI arithmetic is written in the forms
`qa/calc_check.py` and `qa/answer_check.py` parse (ITEM-FORMAT §1d). A stated
number equals the true value rounded to the decimals written. Dosage answers
are rounded the way the stem says (to the tenth of a mL, whole tablets).

## 5. Brand / secondary-domain list

Mirrors `qa/source_domain_check.py` BRAND_RE; add to both together:
Wikipedia, Healthline, WebMD, Verywell, Medical News Today, Nurseslabs,
RegisteredNurseRN, Quizlet, Study.com, Chegg; Mometrix, Kaplan, Newstone, MED
PREP, Clinical Prep Academy, Test Prep Books, TPB Publishing, Apex Test Prep,
Practice Test Geeks, Union Test Prep, Smart Edition, Ascencia, For Dummies,
GoCert, "Medical Assistant Test Prep"; and the marks "CCMA®", "NHA®",
"Certified Medical Assistant (CCMA)".

## 6. Real-name grep list (reviewer grep; 0 hits as examples)

No real patient, provider, clinic, hospital, EHR vendor or drug **brand** name
as an example. Generic drug names are fine (and preferred). Agencies, statutes
and standards bodies are allowed.

```
grep -nEi "\b(epic|cerner|athena(health)?|eclinicalworks|nextgen|meditech|kaiser|mayo clinic|cleveland clinic|hca|walgreens|cvs|tylenol|advil|motrin|lipitor|zoloft|xanax|norco|vicodin|ozempic|humira|eliquis|synthroid|glucophage|lasix|coumadin)\b" manuscript/*.md
```

## 7. Figures

Original code-drawn SVG line art in `figures/src/` only (≤ 10, PLAN.md §4); B&W;
labels ≥ 7 pt at placed width; numbered F1–F10 by first reference; placement
lines and the credit line `*Figure: original illustration by the author.*`
exactly as in `figures/SOURCES.md`. No stock, CC-licensed (OpenStax is
CC BY-NC-SA — never), AI or Servier images in this book. The CPT book's
order-of-draw and venipuncture diagrams are **re-drawn from scratch** (no
copied SVG text or labels). Every SVG validates as XML.

## 8. Fictional name registry

Fictional names only. Prefer roles ("a patient", "the provider", "a 6-year-old
patient"). Register every new person, clinic or practice here **before** using
it. No name is reused across the two practice exams; chapter names may not
appear in either exam. Reserved for ITEM-FORMAT's example only: **Mr. Quinby
Tallis**. Names used in the CPT book are not reused here.

| Name | Kind | Used in |
|---|---|---|
| (none yet) | | |

## 9. Clinical currency (print exactly this, dated or hedged)

- **Immunization schedules** change every year: teach the system (CDC/ACIP
  schedules, VIS before each dose, VAERS, state registries) and key items only
  on stable facts; any age/interval printed names the schedule year.
- **Normal ranges** (vital signs, BP categories, lab values, BMI) print the
  cited source's numbers with "typically"; never present one cut-off as
  universal.
- **Order of draw:** attributed to CLSI; never quoted.
- **CPR/BLS/AED** steps: attributed to the American Heart Association with the
  guideline year; keep items at MA scope (recognize, call, start CPR, AED).
- **Scope of practice:** MA scope varies by state; items never key on a
  state-specific scope rule.
- **HIPAA/CLIA/OSHA/CSA values:** from eCFR text only.
- **Fee, retake, renewal:** dated, "check nhanow.com".
- **2027 re-check:** before upload, re-run `tools/fetch_refcache.py`, re-read
  the NHA CCMA page for a new test plan, and re-check every row in
  `sme/00-high-risk.md`.

## 10. Items (summary — ITEM-FORMAT.md is the contract)

- 4 options, one key; rationale "Correct: … Why not the others: A …; B …; D …"
  naming a concrete error per distractor.
- Key letters ≈ 25% each per file; max run 2; no repeated 4-window; keyed option
  is the longest in ≤ 35% of items (and ≥ 12% book-wide, no inverse tell); no
  lone hedged / two-clause / "generally" key.
- Prefer scenario and application stems; each exam ≥ 50% application/analysis.
- **NO TEXT REUSE** with the CPT book or any source (cross_dupe 0,
  source_overlap 0, shared_runs 7 read by hand). Phlebotomy and infection-control
  items are written fresh even where the CPT book covers the same fact.
- **Allocation** (domain_mix.py is the authority; 600 = 4 x the 150 split):

| File | Domain | Items |
|---|---|---|
| 02 Health care systems, roles, terminology | d1 | 30 |
| 03 Pharmacology, nutrition, psychology | d1 | 30 |
| 04 Anatomy, physiology and disease | d2 | 32 |
| 05 Patient intake and vital signs | d3a | 56 |
| 06 Exam room, positioning and procedures | d3b | 40 |
| 07 Medication administration and injections | d3b | 44 |
| 08 Emergencies, prescriptions, EHR and telehealth | d3b | 28 |
| 09 Infection control and safety | d3c | 60 |
| 10 Point-of-care testing and lab procedures | d3d | 36 |
| 11 Phlebotomy | d3e | 48 |
| 12 EKG and cardiovascular testing | d3f | 24 |
| 13 Care coordination and patient education | d4 | 48 |
| 14 Administrative assisting | d5 | 48 |
| 15 Communication and customer service | d6 | 48 |
| 16 Medical law and ethics | d7 | 28 |
| **Chapters** | | **600** |
| 17 Practice Exam 1 (Q1-75 part a, Q76-150 part b) | all | 150 |
| 18 Practice Exam 2 | all | 150 |
| **Book** | | **900** |

  Exam halves (domain_mix.PART_MIX): a = d1 8, d2 4, d3a 7, d3b 14, d3c 7,
  d3d 4, d3e 6, d3f 3, d4 6, d5 6, d6 6, d7 4; b = d1 7, d2 4, d3a 7, d3b 14,
  d3c 8, d3d 5, d3e 6, d3f 3, d4 6, d5 6, d6 6, d7 3.

## 11. Process

- No agent `git add` / `git commit` (the user commits).
- One writer per file; fix rounds queued.
- Reports never print key letters or key sequences.
- Every chapter and exam gets a blind solve of a keyless copy.
- Build traps (memory): `generate_book.py` defaults to `manuscript/` — publish
  builds use `MANUSCRIPT_DIR_OVERRIDE=manuscript-publish` after
  `strip_verify.py`; never `--pdf` alone on stale HTML; grep the publish PDF for
  `[VERIFY` (must be 0); render covers and look.
- KDP: the user confirms every irreversible step; click nothing on a pricing
  page before the user's explicit Publish OK.
