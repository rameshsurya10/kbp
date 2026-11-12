# CONVENTIONS — CRCST Exam Study Guide 2027 (CRCST Book 1)

Written 2026-11-03 at the scaffold, ported from CCMA Book 1's CONVENTIONS.md
(itself modeled on SIE Book 1). This is a **real, tracked file in the book
folder** (never a symlink: the Phlebotomy book's CONVENTIONS.md is a dangling
symlink into a gitignored ledger, and SIE lost its ledger copy in a restore).

Precedence: **parser > ITEM-FORMAT.md > this file > PLAN.md.** Exam facts come
only from EXAM-FACTS.md.

## 1. Voice, spelling, layout

- **Author:** Leah Brennan (shared pen name with the NHA CPT/Phlebotomy and NHA
  CCMA books). Plain, adult, second person; warm but not cute. Honest about
  limits ("follow the manufacturer's IFU and your department's policy"). No
  hype, no exclamation marks.
- **US spelling only:** sterilize, sterilization, organization, color, labor,
  center, program, catalog, aluminum, gray, odor, fiber, aerosolize, disinfect,
  esophageal, hemostat, orthopedic, gynecology, anesthesia, sulfate, mold.
  Grep the built PDF for
  `licence|colour|centre|catalogue|aluminium|grey|odour|fibre|haem|oesoph|orthopaed|-ise\b|-isation\b`.
- **Units:** US customary first with metric where sterile processing practice
  uses it (°F with °C; lb with kg; in with cm); psi, % relative humidity (RH),
  air changes per hour (ACH), mL (capital L), ppm. Temperatures and exposure
  times print exactly as the cited source states them, never rounded into a
  "rule of thumb". A leading zero always (0.5 mL), never a trailing zero.
- **B&W interior:** no color wrappers, no meaning carried by color. Color-coded
  items (chemical indicator color changes, biohazard labels, tray tags) are
  named in words ("the indicator changes from its initial color to the color
  the manufacturer specifies"); figures label every element by name, never by
  shade alone.
- **Never start a paragraph with `**1. `** (FLASH_RE). Steps are `1. ` lists or
  `**Step 1:**`.

## 2. Exam facts (copy from EXAM-FACTS.md only)

150 multiple-choice items = 125 scored + 25 unscored pretest (indistinguishable);
3 hours (optional 15-minute tutorial before the clock); computer-based at
Prometric centers, English only; items can be marked for review; scoring is the
number of scored items correct, pass/fail by a criterion-referenced standard
(Angoff with Beuk compromise) — **HSPA publishes no passing percentage**.
Sections (S1, November 2023, 2023 job task analysis): s1 Departmental
Considerations 15%, s2 Cleaning, Decontamination and Disinfection 21%, s3
Preparation and Packaging 21%, s4 Sterilization Process 21%, s5 Sterile
Storage, Transport and Inventory Management 9%, s6 Patient Care Equipment and
Distribution 5%, s7 Professional Development and Human Relation Skills 8%.
Eligibility 400 hands-on hours in 5 years (full or provisional, provisional =
6 months to submit); fee $140 incl. $25 non-refundable (dated "January 2026",
"confirm at myhspa.org"); 120-day testing window; six-week retake wait; annual
renewal, 12 CE, $50.

**Never state:** any passing percentage or cut score ("70%" appears on third-party
sites and is UNVERIFIED — EXAM-FACTS §10); a retake fee amount; any third-party
fee figure; an item-type claim beyond "multiple choice"; that this book's
questions match the exam's; that the real exam has 160 items. Always say the
real exam scores 125 of its 150 items.

## 3. Claims and trademark (EXAM-FACTS section 9)

- **Never print "CRCST®", "HSPA®" or "IAHCSMM®"** (USPTO status unconfirmed).
  Name them only to identify the exam (nominative use). First use in front
  matter and Ch1: "Certified Registered Central Service Technician (CRCST)
  exam from the Healthcare Sterile Processing Association (HSPA), formerly
  IAHCSMM"; plain "CRCST" and "HSPA" after.
- Disclaimer **verbatim** from EXAM-FACTS §9 on the copyright page, in Ch1, on
  the back cover and in the listing description:
  "CRCST and HSPA are used only to identify the certification exam this book
  helps you prepare for. This book is independent and is not affiliated with,
  sponsored by, or endorsed by the Healthcare Sterile Processing Association
  (HSPA)." (`qa/source_overlap.py` exempts exactly that text and
  `qa/listing_consistency.py` checks it is present verbatim; both read it from
  EXAM-FACTS.md.)
- Allowed: "follows HSPA's published CRCST Exam Content Outline (revised
  November 2023)".
- **Banned** (listing gate `qa/listing_consistency.py` BANNED + PDF_CLAIMS;
  printed-text gate `qa/source_domain_check.py`): official (as a claim about
  this book or the exam), HSPA-approved, HSPA-aligned, IAHCSMM-approved,
  endorsed (outside the disclaimer), real/actual exam questions, guarantee,
  pass rate, pass on your first try, #1, best, ultimate, proven, any passing
  percentage. No HSPA logo.
- **HSPA's Sterile Processing Technical Manual (9th ed., 2023)** and its
  workbooks are paywalled: the book may say they exist and that HSPA lists
  them, but **never copies, paraphrases, summarizes or follows their structure
  or chapter order**. Writers do not read them for this book.
- **Not professional advice.** Every procedural statement is "what the exam
  expects a central service technician to know"; practice defers to "the
  manufacturer's instructions for use (IFU), your department's policies and
  the standards your facility follows".
- Metadata: no dollar/income figures in title, subtitle, keywords or cover. No
  QR codes, no online-only content. Every count on the cover/listing equals the
  built book (`qa/listing_consistency.py --final`).

## 4. Sources

**Exam facts only — HSPA's own documents** (S1 content outline, S2
certification handbook, S3 application, S4–S6 web pages; cached in
`tools/refcache/_hspa_pdfs/`). They clear exam-fact rows (Ch1, front matter,
the exam intros) and nothing else. Never print outline topic wording: outline
codes appear only as `OUTLINE:` tags and heading codes.

**Tier 1 — clears a content tag alone (government):**
- CDC/HICPAC: *Guideline for Disinfection and Sterilization in Healthcare
  Facilities* (2008, updated 2019) — Spaulding, disinfectant classes, steam/EO/
  hydrogen peroxide parameters, monitoring; *Guidelines for Environmental
  Infection Control in Health-Care Facilities* (2003, updated 2019) — air
  changes, pressure relationships, humidity; CDC infection-control basics,
  hand hygiene, standard precautions; NIOSH.
- OSHA and eCFR: 29 CFR 1910.1030 (bloodborne pathogens), 1910.1200 (hazard
  communication/SDS), 1910.151(c) (eyewash), 1910.1047 (ethylene oxide),
  1910.1048 (formaldehyde) where taught; osha.gov eTools and fact sheets.
- FDA: reprocessing medical devices guidance (2015, updated 2017), UDI rule,
  recalls and classes, labeling (21 CFR 801), device classes; FDA-cleared
  sterilant and high-level disinfectant lists.
- CMS: hospital conditions of participation (42 CFR 482.42 infection control)
  and State Operations Manual text where cached.
- EPA (registered disinfectants, List-style pages) and other federal agencies
  when a fact needs them.

**Tier 2 — standards bodies, named only, never quoted:** AAMI/ANSI ST79, ST91,
ST58, ST108 and AORN guidelines are **paywalled**. Name them for widely
published facts only ("AAMI ST79, the steam sterilization standard, ..."); never
quote them, never reproduce or adapt their tables or figures, never state a
value whose only source is the standard itself unless a tier-1 source states
it too. ASHRAE (temperature/humidity/air-flow tables) the same way. ISO
11140-1 indicator types: name the classification; teach from a tier-1 source
or a manufacturer-independent public description, never from the ISO text.

**Tier 3 — fact-check only, never cited:** hospital or university SPD policy
manuals, manufacturer IFUs (a specific IFU may be named generically, "the
sterilizer manufacturer's IFU", never a brand). They may confirm a detail but
the printed tag cites a tier-1 file.

**Never** cleared or named: prep vendors and competitors (Mometrix, Kaplan, Test
Prep Books, Apex, Union Test Prep, Smart Edition, Ascencia, Newstone, Practice
Test Geeks…), HSPA's paid manual and workbooks (beyond saying they exist), HSPA's
paid practice materials, Wikipedia, consumer-health sites (Healthline, WebMD,
Verywell, Medical News Today), blogs and forums, Quizlet, Study.com, Chegg.

- Cache before citing: `python3 tools/fetch_refcache.py tools/refcache` (+
  `index.json`; owned by the sources task). Several cdc.gov/fda.gov pages refuse
  scripted fetches: fetch them in a browser (or WebFetch for reading) and save
  the page text with line 1 `<URL>\tfetched <date>`, listing the row in
  `tools/refcache/_pending/<NN-file>.json`. Never bypass a site's bot check.
- Tag form: `[VERIFY: <refcache stem> <section>]` on the same line as the claim
  (teaching sentence or key line), never in a stem or distractor.

### 4b. Calculations

The few calculations in this book (detergent and disinfectant dilution ratios,
load weights, shelf-life dates, unit conversions °F/°C and lb/kg) are written
in the forms `qa/calc_check.py` and `qa/answer_check.py` parse (ITEM-FORMAT
§1d). A stated number equals the true value rounded to the decimals written.
Never invent a dilution or exposure value: a calculation item uses the numbers
given in its own stem ("per the IFU on the label").

## 5. Brand / secondary-domain list

Mirrors `qa/source_domain_check.py` BRAND_RE; add to both together:
Wikipedia, Healthline, WebMD, Verywell, Medical News Today, Nurseslabs,
RegisteredNurseRN, Quizlet, Study.com, Chegg; Mometrix, Kaplan, Newstone, Test
Prep Books, TPB Publishing, Apex Test Prep, Practice Test Geeks, Union Test
Prep, Smart Edition, Ascencia, For Dummies; and the misuses "CRCST®", "HSPA®",
"IAHCSMM®", "HSPA-approved", "IAHCSMM-approved", "official CRCST/HSPA",
"real exam questions". (CRCST-specific shelf competitors are added here and in
BRAND_RE when the listing research names them.)

## 6. Real-name grep list (reviewer grep; 0 hits as examples)

No real patient, surgeon, hospital, vendor, sterilizer/washer/endoscope or
instrument **brand** name, and no real product or catalog number, as an
example. Generic names are fine ("a steam sterilizer", "a washer-disinfector",
"an ultrasonic cleaner", "a hydrogen peroxide gas plasma sterilizer"). Agencies,
statutes and standards bodies are allowed.

```
grep -nEi "\b(steris|getinge|tuttnauer|belimed|cantel|olympus|pentax|fujifilm|sterrad|v-pro|amsco|3m|attest|verify|aesculap|b\. ?braun|medline|cardinal|stryker|karl storz|storz|kaiser|mayo clinic|cleveland clinic|hca)\b" manuscript/*.md
```

## 7. Figures

Original code-drawn SVG line art in `figures/src/` only (11 planned, F1–F11,
PLAN.md §4; drawn by `figures/build_svgs.py`); B&W; labels ≥ 7 pt at placed
width (6.5 in, `figures/design-widths.json`); numbered F1–F11 by first
reference; placement lines and the credit line `*Figure: original illustration
by the author.*` exactly as in `figures/SOURCES.md`. No stock, CC-licensed
(OpenStax is CC BY-NC-SA — never), AI or vendor images, and nothing traced or
adapted from HSPA, AAMI, AORN, ISO or manufacturer art. F9 (cycle phases) and
F11 (storage clearances) print no number that a cached tier-1 source does not
state. Every SVG validates as XML.

## 8. Fictional name registry

Fictional names only. Prefer roles ("a technician", "the lead tech", "the OR
charge nurse", "a surgeon"). Register every new person, facility or department
here **before** using it. No name is reused across the two practice exams;
chapter names may not appear in either exam. Reserved for ITEM-FORMAT's example
only: **Mr. Quinby Tallis**. Names used in the CPT and CCMA books are not reused
here.

| Name | Kind | Used in |
|---|---|---|
| (none yet) | | |

## 9. Technical currency (print exactly this, dated or hedged)

- **Sterilization parameters** (temperatures, exposure and dry times, cycle
  types): print the cited tier-1 source's values with the source named; always
  add "follow the sterilizer's and the device's IFU". Never key an item on a
  value only a paywalled standard states.
- **Monitoring frequencies** (Bowie-Dick/DART daily, biological indicators per
  load or per day, implant loads): attributed, dated, hedged to "the standards
  your department follows"; items key only on frequencies a tier-1 source
  states.
- **Environmental values** (air changes, pressure relationships, temperature and
  humidity ranges by area): from the CDC/HICPAC environmental guideline (and
  ASHRAE named only); print the cited numbers with "typically".
- **Storage clearances** (from floor, ceiling/sprinklers, outside walls):
  sourced values only; if no cached tier-1 source states a number, teach the
  principle and leave the number out (and off F11).
- **Shelf life:** event-related sterility is the principle; never print a fixed
  "days" shelf life as universal.
- **OSHA/FDA/CMS values:** from eCFR or the agency page text only.
- **Fee, retake, renewal:** dated, "confirm at myhspa.org".
- **2027 re-check:** before upload, re-run `tools/fetch_refcache.py`, re-read
  HSPA's forms page for a new content outline or handbook, and re-check every
  row in `sme/00-high-risk.md`.

## 10. Items (summary — ITEM-FORMAT.md is the contract)

- 4 options, one key; rationale "Correct: … Why not the others: A …; B …; D …"
  naming a concrete error per distractor.
- Key letters ≈ 25% each per file; max run 2; no repeated 4-window; keyed option
  is the longest in ≤ 35% of items (and ≥ 12% book-wide, no inverse tell); no
  lone hedged / two-clause / "generally" key.
- Prefer scenario and application stems (a tech at the decon sink, a load
  record, a failed test); each exam ≥ 50% application/analysis.
- **NO TEXT REUSE** with the CCMA or CPT books or any source (cross_dupe 0,
  source_overlap 0, shared_runs 7 read by hand). Infection-control, OSHA and
  PPE items are written fresh even where the sibling books cover the same fact.
- **Allocation** (domain_mix.py is the authority; chapters follow the S1 weights,
  EXAM-FACTS §4):

| File | Section | Items |
|---|---|---|
| 02 The SP department: workflow, environment, attire, safety | s1 | 45 |
| 03 Regulations, standards, records and quality | s1 | 45 |
| 04 Microbiology, infection prevention, decon safety | s2 | 42 |
| 05 Point of use, manual and mechanical cleaning | s2 | 54 |
| 06 Disinfection and Spaulding | s2 | 30 |
| 07 Surgical instruments: identification, inspection, care | s3 | 54 |
| 08 Assembly, packaging, indicators and labeling | s3 | 72 |
| 09 Steam sterilization | s4 | 54 |
| 10 Low-temperature sterilization | s4 | 30 |
| 11 Monitoring, load release, failures and recalls | s4 | 42 |
| 12 Sterile storage, distribution and inventory | s5 | 54 |
| 13 Patient care equipment | s6 | 30 |
| 14 Communication, teamwork, terminology, career growth | s7 | 48 |
| **Chapters** | | **600** |
| 15 Practice Exam 1 (Q1-75 part a, Q76-150 part b; 180 minutes) | all | 150 |
| 16 Practice Exam 2 | all | 150 |
| **Book** | | **900** |

  Exam split (domain_mix.EXAM_MIX): s1 22, s2 32, s3 32, s4 32, s5 13, s6 7,
  s7 12. Halves (PART_MIX): a = s1 11, s2 16, s3 16, s4 16, s5 6, s6 4, s7 6;
  b = s1 11, s2 16, s3 16, s4 16, s5 7, s6 3, s7 6.
- **Outline codes:** `OUTLINE: 4.III.A` = S1 section.roman.letter (143 codes,
  `qa/outline_coverage.py` OUTLINE_TREE); every teaching heading carries its
  code(s) and an anchor `{#chNN-name}`.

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
