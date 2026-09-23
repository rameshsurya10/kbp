# PSI National Real Estate License Exam Prep — Book 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a publish-ready 300–380pp paperback + Kindle exam-prep book for the PSI **national** real estate licensing portion, with 1,000+ original explained items and 4 timed mock exams, sized to PSI's verified content outline.

**Architecture:** Reuse the existing kbp book pipeline verbatim — `manuscript/*.md` authored in numbered files, `strip_verify.py` producing `manuscript-publish/`, `generate_book.py` rendering HTML → PDF/EPUB/DOCX, `qa/run_all.sh` gating every chapter, `compose_cover.py` compositing live text over a text-free stock photo at 300 DPI. Chapter length and item counts are driven by PSI's published outline weightings, not by intuition.

**Tech Stack:** Python 3, WeasyPrint (PDF), pandoc (EPUB/DOCX), Pillow (cover), existing `qa/` scripts.

**Spec:** `docs/superpowers/specs/2026-09-18-realestate-national-psi-design.md`

---

## Global Constraints

Copied verbatim from the spec and from binding project memory. **Every task inherits these.**

- **Project root:** `RealEstate-PSI/Book-01-National/`
- **Pen name:** `Elliot Mayfield` (verified 2026-09-18: zero existing Amazon author results)
- **Trim:** 6x9. **Target extent:** 300–380pp. **Paperback $28.99. Kindle $9.99 on the 70% band.**
- **National portion = 80 scored questions.** Chapter weighting is FIXED by PSI's outline:

  | Topic | Weight | Teaching items | Chapter file |
  |---|---|---|---|
  | Contracts | **19%** | 190 | `07-contracts.md` |
  | Agency | 13% | 130 | `06-agency.md` |
  | Practice of Real Estate | 12% | 120 | `11-practice-of-real-estate.md` |
  | Property Ownership | 10% | 100 | `02-property-ownership.md` |
  | Financing | 9% | 90 | `08-financing.md` |
  | Valuation | 8% | 80 | `04-valuation.md` |
  | Property Disclosures | 7% | 70 | `09-disclosures.md` |
  | Transfer of Title | 6% | 60 | `10-transfer-of-title.md` |
  | Real Estate Calculations | 6% | 60 | `12-calculations.md` |
  | Land Use Controls | 5% | 50 | `03-land-use-controls.md` |
  | Property Management | 5% | 50 | `05-property-management.md` |
  | | | **1,000** | |

  **Reserve pool quotas** (exam-only items, never used in a teaching chapter) are
  `PER_EXAM x 4 x 1.10` rounded up — 10% slack so a fingerprint collision cannot starve
  an exam. Total reserve = **355**. Grand total items = **1355**.
  Topic tag keys are exactly: `Contracts`, `Agency`, `Practice`, `Ownership`, `Financing`, `Valuation`, `Disclosures`, `Transfer`, `Calculations`, `LandUse`, `PropertyMgmt`

- **NEVER state a universal passing score or time limit.** Both are state-set (Colorado 60/80 = 75%, 120 min; other jurisdictions report 56/80 = 70%, 105 min). Always write "set by your state" and point at the lookup table in Ch 1.
- **NEVER assume a salesperson→broker ladder.** Colorado has no salesperson licence at all.
- **PSI covers 29 jurisdictions**, incl. CA, CO, GA, IL, NJ. **Texas and Florida are Pearson VUE.** Never imply national coverage of all 50 states.
- **Calculator ban is a load-bearing fact:** handheld calculators prohibited; test-centre candidates get scratch paper + pencil; **online remote-proctored candidates get NO scratch paper.** Every worked calculation must carry a paper-free method.
- **Copyright:** reproduce NO PSI exam text and NO state statute text. Teach the concept, cite section numbers, all items original.
- **Compliance copy (binds manuscript, back cover AND KDP listing):** never claim real exam questions; never guarantee a pass, score or licensure outcome; no implied PSI or state-commission endorsement.
- **`[VERIFY]` tags** are permitted in `manuscript/` only. `manuscript-publish/` must contain **zero**. See `project_verify_tag_contamination`.
- **Build flag discipline:** always run `--html` before `--pdf` in the same invocation, never `--pdf` alone (it renders stale HTML and has shipped a broken live book). Always set `MANUSCRIPT_DIR_OVERRIDE` for publish builds.
- **Do NOT run `format_cover.py`.** Use `compose_cover.py` only.
- **GIT: do not run `git add` or `git commit`.** Per standing user instruction, the user commits manually after review. Every task therefore ends at a **REVIEW STOP**, not a commit.

---

## File Structure

```
RealEstate-PSI/Book-01-National/
├── generate_book.py          # copied from CodePass-ICC/Book-02, unmodified
├── strip_verify.py           # copied from CodePass-ICC/Book-01, unmodified
├── compose_cover.py          # copied, then re-pointed at this book's art + copy
├── kdp_style.css             # copied, unmodified
├── build_exams.py            # NEW — assembles 4 mocks from the reserve pool
├── EXAM-FACTS.md             # NEW — the verified-facts sheet every chapter cites
├── KDP-LISTING.md            # NEW — title/subtitle/keywords/categories/description
├── manuscript/               # authored source, may carry [VERIFY]
│   ├── 00-front-matter.md
│   ├── 01-how-the-exam-works.md
│   ├── 02-property-ownership.md … 12-calculations.md
│   ├── 20-reserve-pool.md    # exam-only items, never used in teaching chapters
│   ├── 30-mock-exam-1.md … 33-mock-exam-4.md   (generated)
│   └── 99-back-matter.md
├── manuscript-publish/       # strip_verify.py output — MUST be tag-free
├── qa/                       # copied from ASVAB + CodePass, see Task 1
├── cover/
└── output/
```

---

### Task 1: Scaffold the project and prove the toolchain end to end

**Files:**
- Create: `RealEstate-PSI/Book-01-National/` (+ `manuscript/`, `manuscript-publish/`, `qa/`, `cover/`, `output/`)
- Copy: `generate_book.py`, `strip_verify.py`, `kdp_style.css`, `compose_cover.py`, `qa/*`
- Create: `manuscript/00-front-matter.md`, `manuscript/01-how-the-exam-works.md`

**Interfaces:**
- Consumes: nothing.
- Produces: a working `generate_book.py --html --pdf` that renders front matter + Ch 1 to `output/RealEstate-National-KDP.pdf`; `qa/run_all.sh` runnable and green on a 2-file manuscript.

- [ ] **Step 1: Create the tree and copy tooling**

```bash
cd /home/development1/Desktop/kbp
mkdir -p RealEstate-PSI/Book-01-National/{manuscript,manuscript-publish,qa,cover,output}
cd RealEstate-PSI/Book-01-National
cp ../../CodePass-ICC/Book-02-Fire-Inspector-II/generate_book.py .
cp ../../CodePass-ICC/Book-02-Fire-Inspector-II/kdp_style.css .
cp ../../CodePass-ICC/Book-01-Fire-Inspector-I/strip_verify.py .
cp ../../CodePass-ICC/Book-01-Fire-Inspector-I/compose_cover.py .
cp ../../ASVAB/Book-01-Full-ASVAB/qa/{measure.py,answer_check.py,distractor_check.py,intra_overlap.py,absolutes.py,run_all.sh} qa/
cp ../../CodePass-ICC/Book-02-Fire-Inspector-II/qa/calc_check.py qa/
```

- [ ] **Step 2: Write `EXAM-FACTS.md` — the single source of truth**

Every chapter cites this file; no chapter restates a fact that is not in it.

```markdown
# Verified PSI national exam facts
Source: PSI candidate information bulletin, proctor2.psionline.com/programs/Instructions/163.pdf
Verified 2026-09-18.

- National portion: 80 scored questions.
- Passing score: STATE-SET. Colorado 60/80 (75%). Others report 56/80 (70%). Never universalise.
- Time: STATE-SET. Colorado national portion 120 minutes. Others report 105. Never universalise.
- Licence tiers: STATE-SET. Colorado has NO salesperson licence; broker is entry level.
- Provider: PSI holds 29 real-estate contracts (CA, CO, GA, IL, NJ among them).
  TEXAS AND FLORIDA USE PEARSON VUE, NOT PSI.
- Calculators: PROHIBITED (handheld). Test centre: scratch paper + pencil issued and returned.
  Online remote proctored: NO scratch paper permitted.
- Retake: portions may be passed on separate dates; a passing score expires after 1 year.
  Colorado fees $44.95 first sitting / $42.50 retake (state-specific).
- Outline weightings: Contracts 19, Agency 13, Practice 12, Ownership 10, Financing 9,
  Valuation 8, Disclosures 7, Transfer 6, Calculations 6, Land Use 5, Property Mgmt 5.
```

- [ ] **Step 3: Write `manuscript/00-front-matter.md`**

Must contain, in order: half title; title + `Elliot Mayfield`; copyright block; **compliance notice** reading exactly:

> This book is an independent study aid. It is not affiliated with, endorsed by, or sponsored by PSI Services LLC or any state real estate commission. It contains no actual examination questions. No book can guarantee a passing score or the issuance of a licence. Examination format, question counts, time limits and passing scores are set by each state and change without notice — always confirm current requirements with your own state's real estate commission before testing.

Then: how to use this book; the state-variability warning; TOC placeholder (`build_toc.py` fills it).

- [ ] **Step 4: Write `manuscript/01-how-the-exam-works.md`**

Covers: what the national portion is and how it pairs with a state portion; the 80-question structure; **a state lookup table** with columns `State | Provider | National Qs | Time | Passing score | Source URL` — populate ONLY rows verified from a primary source, and mark every unverified cell `[VERIFY <state> bulletin]`; the calculator/scratch-paper rules split by test-centre vs online; retake and 1-year expiry. No practice items in this chapter.

- [ ] **Step 5: Smoke-build and verify the toolchain**

```bash
cd /home/development1/Desktop/kbp/RealEstate-PSI/Book-01-National
python3 generate_book.py --html --pdf --smoke
```
Expected: `output/` contains a PDF with front matter + Ch 1, no traceback. If `generate_book.py` hardcodes a title/filename from the source book, fix those constants now — that is in scope for this task.

- [ ] **Step 6: Verify the QA harness runs**

```bash
bash qa/run_all.sh
```
Expected: runs to completion. Item-count checks will report 0 items — that is correct at this stage. Any *crash* is a failure to fix now.

- [ ] **Step 7: REVIEW STOP** — do not commit. Report to the user: PDF page count, any `generate_book.py` constants changed, QA output.

---

### Task 2: Item format contract + the reserve-pool rule

**Files:**
- Create: `RealEstate-PSI/Book-01-National/ITEM-FORMAT.md`
- Create: `RealEstate-PSI/Book-01-National/manuscript/20-reserve-pool.md` (header only)

**Interfaces:**
- Consumes: Task 1's QA harness.
- Produces: the exact item syntax every later chapter task must emit, and which `qa/` scripts parse. Locking this before writing 1,000 items prevents a reformat of all of them.

- [ ] **Step 1: Read the parser before inventing a format**

```bash
grep -n "re.finditer\|re.compile\|\\*\\*Q" qa/measure.py qa/answer_check.py | head -30
```
The item regex the existing QA scripts expect is authoritative. Write `ITEM-FORMAT.md` to match it exactly — do not invent a new shape.

- [ ] **Step 2: Write `ITEM-FORMAT.md` with a worked example**

Document: the `**Qn.**` stem marker, the `A.`–`D.` option lines, where the answer key lives, and how an explanation is attached. Include one complete, real, correctly-formatted item as the reference.

- [ ] **Step 3: Write the reserve-pool rule into `ITEM-FORMAT.md`**

State: `20-reserve-pool.md` holds 320 items that are **never** used in a teaching chapter, reserved solely for the 4 mock exams. Teaching chapters and the reserve pool must not share a question stem. `build_exams.py` (Task 5) enforces this by fingerprint; the rule is written here so chapter authors do not have to guess.

- [ ] **Step 4: Validate the format against the parser**

Put the single reference item into `20-reserve-pool.md` and run:
```bash
python3 qa/measure.py
python3 qa/answer_check.py
```
Expected: exactly 1 item detected, answer key resolves, no parse warnings. If the parser does not see it, fix `ITEM-FORMAT.md` until it does — **this is the whole point of the task.**

- [ ] **Step 5: Define the topic-tag convention in `ITEM-FORMAT.md`**

Task 5's `build_exams.py` selects reserve items **by topic**. Every reserve item MUST carry
exactly one of these eleven keys, spelled exactly as shown — they are the keys of `PER_EXAM`:

`Contracts` `Agency` `Practice` `Ownership` `Financing` `Valuation` `Disclosures`
`Transfer` `Calculations` `LandUse` `PropertyMgmt`

Document the tag's exact placement and syntax, and confirm a tagged item still parses:

```bash
python3 qa/measure.py
```

- [ ] **Step 6: Delete the reference item from the reserve pool**

The single reference item written in Step 4 was scaffolding for validating the parser. Leave
`20-reserve-pool.md` containing its header and **zero items**. An untagged, unowned item left
in the pool corrupts Task 5's per-topic counts and can be drawn into a mock exam.

```bash
python3 qa/measure.py   # expect 0 items in 20-reserve-pool.md
```

- [ ] **Step 7: REVIEW STOP** — report the confirmed item regex, the tag syntax, and that the
reserve pool is empty.

---

### Tasks 3a–3k: The eleven topic chapters

**Run these in descending weight order** (Contracts first) so the largest risk lands earliest.

Each chapter is its own task with an identical shape. For chapter `X` with item quota `N` from the Global Constraints table:

**Files:**
- Create: `manuscript/<chapter-file>.md`
- Append: `manuscript/20-reserve-pool.md` (reserve items for this topic)

**Interfaces:**
- Consumes: `ITEM-FORMAT.md` (Task 2), `EXAM-FACTS.md` (Task 1).
- Produces: a chapter of `N` teaching items + the reserve quota listed against this chapter below, each reserve item tagged with the chapter's exact topic key.

- [ ] **Step 1: Write the teaching body first, items second**

Prose sized to the weighting — Contracts at 19% is the longest chapter in the book, Land Use and Property Management at 5% are the shortest. Cite `EXAM-FACTS.md` for any exam-mechanics claim. Cite statutes/sections by number only; reproduce no statutory text.

- [ ] **Step 2: Write `N` teaching items in the Task-2 format**

Every item carries a worked explanation, not just a letter. Distractors must be plausible — `qa/distractor_check.py` will flag throwaways.

- [ ] **Step 3: Write the reserve items into `20-reserve-pool.md`, each carrying its topic tag**

Different stems from the teaching items, same topic, same format.

- [ ] **Step 4: Run the QA gate**

```bash
bash qa/run_all.sh
```
Acceptance: `measure.py` reports this chapter's item count **equal to its quota**; `answer_check.py` reports 0 unresolved keys; `intra_overlap.py` reports 0 duplicate stems within the chapter; `absolutes.py` reports 0 unhedged absolute claims.

- [ ] **Step 5: REVIEW STOP** — report item count vs quota and the full QA output.

**Chapter order and quotas:**

- [ ] **3a — Contracts (190 items, 66 reserve, tag `Contracts`)** → `07-contracts.md`
- [ ] **3b — Agency (130 items, 44 reserve, tag `Agency`)** → `06-agency.md`
- [ ] **3c — Practice of Real Estate (120 items, 44 reserve, tag `Practice`)** → `11-practice-of-real-estate.md` — includes fair housing, ethics, advertising
- [ ] **3d — Property Ownership (100 items, 36 reserve, tag `Ownership`)** → `02-property-ownership.md`
- [ ] **3e — Financing (90 items, 31 reserve, tag `Financing`)** → `08-financing.md`
- [ ] **3f — Valuation (80 items, 27 reserve, tag `Valuation`)** → `04-valuation.md`
- [ ] **3g — Property Disclosures (70 items, 27 reserve, tag `Disclosures`)** → `09-disclosures.md`
- [ ] **3h — Transfer of Title (60 items, 22 reserve, tag `Transfer`)** → `10-transfer-of-title.md`
- [ ] **3i — Land Use Controls (50 items, 18 reserve, tag `LandUse`)** → `03-land-use-controls.md`
- [ ] **3j — Property Management (50 items, 18 reserve, tag `PropertyMgmt`)** → `05-property-management.md`

---

### Task 4: The Calculations chapter — the book's differentiator

**Files:**
- Create: `manuscript/12-calculations.md`
- Append: `manuscript/20-reserve-pool.md` (22 reserve items, tag `Calculations`)

**Interfaces:**
- Consumes: `ITEM-FORMAT.md`, `EXAM-FACTS.md`.
- Produces: 60 teaching items where **every worked solution carries a paper-free method**.

This is a separate task from 3a–3k because it carries a requirement none of them do.

- [ ] **Step 1: Open the chapter with the constraint, not the math**

Lead with the verified fact: no handheld calculator; test-centre candidates get scratch paper and a pencil; **online remote-proctored candidates get none.** State plainly that the methods taught are chosen to survive both conditions. Cite `EXAM-FACTS.md`.

- [ ] **Step 2: Cover the required computations**

Prorations, commission splits, LTV, transfer tax, area/acreage, capitalisation rate, mill levies. Only 6% of the exam — keep the chapter proportionate. Do not let it sprawl into the longest chapter; that is the error the spec explicitly corrects.

- [ ] **Step 3: Give every worked example TWO routes**

The conventional setup, then a **mental / minimal-writing route** (round-and-adjust, 1%-anchor, halving-and-doubling, the 360-day proration shortcut). A worked example without a paper-free route is an incomplete example.

- [ ] **Step 4: Write 60 teaching items + 22 reserve items (tag `Calculations`)**

- [ ] **Step 5: Run the QA gate including the arithmetic checker**

```bash
bash qa/run_all.sh
python3 qa/calc_check.py
```
Acceptance: 60 items; `calc_check.py` reports **0 arithmetic errors**. A wrong number in a maths chapter is the defect most likely to earn a 1-star review.

- [ ] **Step 6: REVIEW STOP** — report item count, `calc_check.py` output, and confirm every worked example has a paper-free route.

---

### Task 5: Build the four mock exams

**Files:**
- Create: `build_exams.py`
- Create: `manuscript/30-mock-exam-1.md` … `33-mock-exam-4.md` (generated)

**Interfaces:**
- Consumes: `manuscript/20-reserve-pool.md` (320 items).
- Produces: 4 × 80-item timed exams, weighted to the PSI outline, sharing no stem with any teaching chapter.

- [ ] **Step 1: Copy the proven assembler as the starting point**

```bash
cp ../../CWI-Complete/build_exams.py ./build_exams.py
```
It already implements stem fingerprinting that cuts at the first option line — the fix for the bug where shuffled options made identical questions hash differently. Keep that function intact.

- [ ] **Step 2: Re-point `POOL` and `PER_EXAM` at this book**

Source is `manuscript/20-reserve-pool.md`. Per-exam allocation must reproduce the outline weighting across 80 questions:

```python
PER_EXAM = {"Contracts":15, "Agency":10, "Practice":10, "Ownership":8,
            "Financing":7, "Valuation":6, "Disclosures":6, "Transfer":5,
            "Calculations":5, "LandUse":4, "PropertyMgmt":4}   # = 80
N_EXAMS = 4
```

- [ ] **Step 3: Generate and assert non-overlap**

```bash
python3 build_exams.py
```
Expected: 4 files written, each exactly 80 items. The script must **assert** zero fingerprint collision against teaching chapters and across exams, and exit non-zero on any collision.

- [ ] **Step 4: Verify**

```bash
bash qa/run_all.sh
```
Acceptance: total items >= 1355; 0 duplicate stems anywhere; 0 unresolved answer keys.

- [ ] **Step 5: REVIEW STOP** — report per-exam counts and the collision assertion result.

---

### Task 5b: Consolidated 2024 practice-change currency pass

**Files:** `manuscript/07-contracts.md`, `manuscript/11-practice-of-real-estate.md`, `manuscript/08-financing.md`

**Why:** the Agency chapter carries the August 2024 NAR practice changes (written buyer agreements
before touring, compensation offers off the MLS). Contracts, Practice of Real Estate and Financing
are all touched by the same change and were written without it. Contracts was review-clean before
the change was identified, so it is amended here rather than reopened mid-stream.

- [ ] **Step 1: Read the Agency treatment first**

`manuscript/06-agency.md`, the "The August 2024 practice changes" block. Match its framing exactly:
**practice and market reality, never exam content.** Any claim about the outline's treatment carries
`[VERIFY PSI bulletin — whether the outline covers the 2024 practice changes]`.

- [ ] **Step 2: Amend each chapter where the change bites**

Contracts: buyer-representation agreements and compensation terms. Practice of Real Estate:
advertising and MLS conduct. Financing: how buyer-agent compensation interacts with financing.
Amend rationales in place where possible; add items only where a rationale cannot carry it.

- [ ] **Step 3: Run the rationale-to-later-stem handover check across EVERY chapter**

A defect class found only in Task 3g: an answer-key rationale that pre-states a later item's key.
Q23's rationale enumerated "foreclosure sales" one item before Q24 asked about a foreclosure sale.
The existing adjacency checks compare stems and keys, never rationales, so this surface has never
been examined in the six chapters written before it was known.

Use the method that worked, not the one that failed. A bag-of-words overlap scored the real
Q23->Q24 handover at 0.12 (a miss) while flagging a false positive at 0.62. The working version:
for each later item M, take its rare topic tokens (words appearing in BOTH M's stem and M's key,
document frequency <= 3 within the chapter), then flag any earlier rationale containing one.

**Validate before trusting:** confirm your implementation fires on the pre-fix Q23->Q24 case
(reconstructable from `task-3g-report.md`) before reporting any rate. Triage every hit by hand;
expect false positives on unavoidable shared vocabulary.

- [ ] **Step 4: Run the outcome-clustering check across EVERY chapter**

Found only in Task 3h, and no instrument in this project has ever looked for it. Two or more
options share a bottom-line CONCLUSION by different reasons, and the key sits OUTSIDE that group —
so "eliminate the options that agree with each other" points at the key. In Transfer it fired on
22 of 60 items and won 17 of those 22 (77%, against 25% chance).

Group options by conclusion, **not by wording** — the whole point is that the agreeing options are
paraphrases of each other. Report the key-outside vs key-inside ratio per chapter.

**The fix is counter-examples, not rewrites.** Convert roughly enough items that the key sometimes
shares its conclusion with a distractor reached by a wrong route. Target rough parity. Rewriting
every flagged item would be enormous and would not improve the book.

- [ ] **Step 5: Run the handover check across file and chapter boundaries**

Every handover checker built so far ran **within a single file**, so two surfaces have never been
tested anywhere in this book:
- **Chapter -> reserve pool.** Transfer's Q4 wrong-path is near-verbatim reserve Q1701's key.
- **Chapter -> chapter.** Ch2 Q94/Q95 duplicate Transfer's Q25/reserve Q1711; Ch8 Q87's rationale
  states Transfer's Q28 key two chapters earlier.

Several chapters' drafting notes claim borders are respected that are in fact crossed. Where a
border is crossed, fix the LATER chapter or drop the claim — do not reopen a closed earlier one.

- [ ] **Step 6: Correct the three chapters that over-corrected the length cue**

Measured across the book: Ownership 25.0%, Valuation 22.5%, Agency 23.1%, Contracts 22.6%,
Financing 25.6%, Practice 28.3% — all six sit at chance and are CORRECT. **Do not touch them.**

Disclosures, Transfer of Title and Calculations sit at exactly **0.0%**, because the brief for those
three said to match 0.0%. That was a controller error. Zero is as far from chance as 50% is, merely
inverted: a candidate who learns "the longest option is never right in this book" eliminates one
option free on every item with a distinct longest.

Bring those three to roughly **20-25%** by letting some keys naturally be the longest option.
**Do not pad keys** — select items whose key is already close to longest and lengthen the other
distractors less, or restore reasoning to a key that was trimmed. Re-check the opposite tail
afterwards: two chapters have already over-corrected "never longest" into "almost always shortest".

- [ ] **Step 7: Check distractor VALUES in the chapters that have them**

No script in `qa/` checks a distractor's value — only keys. Calculations closed this for itself
(207 distractor derivations recomputed, 0 mismatches). Digit-bearing option lines elsewhere:
Practice 26, Contracts 18, Agency 13, Disclosures 10, Ownership 7, Financing 1, Valuation 0,
Transfer 0. Most will prove to be years and section numbers rather than computed values — confirm
that, and recompute anything that is a derived figure.

- [ ] **Step 7b: Fix reserve Q1330's takings rationale**

Its rationale states the regulatory-takings rule as total deprivation only ("only where the
regulation goes so far as to deprive the owner of all economically beneficial use"). That is one
category. Add that Penn Central balancing can find a taking short of total deprivation, and that a
permanent physical invasion is a taking regardless. The key (D) stays. This contradicts Land Use Q42
as written.

Apply the same one-sentence correction to **Chapter 2 Q85's rationale** ("The police power stops
short of the point at which regulation deprives… all economically beneficial use"), which implies
the same total-deprivation-only rule more mildly.

Also run a **surface-form check on every balanced deference set** in the book: count keys vs
distractors by PHRASING ("it depends / turns on…", "some states X, others Y", "the state's own X
decides"), not only by concept. Land Use was 9/9 by concept yet 6/1 and 0/7 by wording.


Make **Chapter 10 Q28**'s stem explicitly **commercial**. As written it does not say whether the
property is residential, and for residential property the federal Protecting Tenants at Foreclosure
Act protects a bona fide tenant, which reverses the keyed result.

- [ ] **Step 7c: Fix Chapter 10 Q28 for the Protecting Tenants at Foreclosure Act**

Q28 keys that a foreclosure sale extinguishes a lease granted after the mortgage, without saying the
property is commercial. For residential property, the federal Protecting Tenants at Foreclosure Act
protects a bona fide tenant, which reverses the keyed result. Make the stem say commercial property,
or add the PTFA exception to the rationale. Keep the key.

- [ ] **Step 8: Verify**

```bash
bash qa/run_all.sh
```
Item counts must be unchanged unless you add items; if you do, state the new counts.

- [ ] **Step 9: REVIEW STOP**

---

### Task 6: Back matter, tag strip, TOC, and the full build

> **CRITICAL (added after Task 5):** `generate_book.py` renders every `manuscript/*.md`. The reserve pool
> `20-reserve-pool.md` is SOURCE for the mock exams, not book content — if it is rendered, all 320 exam
> questions print twice and the exam intro's claim that no question appears elsewhere becomes false.
> **Exclude `20-reserve-pool.md` from every publish build**, and verify by counting stems in the built
> PDF text (expected: 1,000 teaching + 320 exam = 1,320, NOT 1,679).

**Files:**
- Create: `manuscript/99-back-matter.md`
- Generate: `manuscript-publish/*`, `output/*`

**Interfaces:**
- Consumes: every manuscript file.
- Produces: `output/RealEstate-National-KDP.pdf`, `-Kindle.docx`, `-Kindle.epub`.

- [ ] **Step 1: Write `99-back-matter.md`**

Restate the compliance notice from Task 1 Step 3 verbatim. Point readers at their own state commission for the state portion. **No QR-code placeholders** — four live CDL books shipped one and it is still a defect.

- [ ] **Step 2: Strip the VERIFY tags**

```bash
python3 strip_verify.py
grep -rc "VERIFY" manuscript-publish/ | grep -v ":0" || echo "CLEAN"
```
Expected: `CLEAN`. Anything else blocks the build.

- [ ] **Step 3: Full publish build**

```bash
MANUSCRIPT_DIR_OVERRIDE=manuscript-publish python3 generate_book.py --html --pdf --epub --docx
```
Never `--pdf` alone.

- [ ] **Step 4: Add the TOC**

```bash
python3 ../../build_toc.py
python3 ../../fix_docx_toc.py output/RealEstate-National-Kindle.docx
```
The second is required — pandoc emits an empty DOCX TOC field.

- [ ] **Step 5: Verify the built artefact, not the source**

```bash
pdftotext output/RealEstate-National-KDP.pdf - | grep -c "VERIFY"        # expect 0
pdftotext output/RealEstate-National-KDP.pdf - | grep -ci "placeholder\|to be drafted\|TBD"   # expect 0
pdfinfo output/RealEstate-National-KDP.pdf | grep Pages                   # expect 300-380
```
Source being clean does not prove the PDF is clean — a live book shipped stale HTML this way.

- [ ] **Step 6: REVIEW STOP** — report page count and all three grep results.

---

### Task 7: Cover

**Files:**
- Create: `cover/front-art.png`, `cover/front-art-SOURCE.txt`
- Generate: `output/RealEstate-National-Cover-Wrap-final.pdf`, `-Cover-eBook-final.jpg`

- [ ] **Step 1: Source a text-free hi-res photo**

Pexels or Unsplash, ≥300 DPI at 6x9 + spine + bleed. Record the licence and URL in `front-art-SOURCE.txt`. **Never** use an AI-generated full-wrap mockup or a Freepik "book cover template" — both have been rejected by KDP on this account.

- [ ] **Step 2: Build three distinct directions and compare at thumbnail size**

This is the lesson from six failed ASVAB cover iterations: comparing three side by side at thumbnail beats iterating one.

- [ ] **Step 3: Composite live text at 300 DPI**

```bash
python3 compose_cover.py
```
Spine width from the Task 6 page count. Keep the bottom-right of the back cover clear of text — KDP overlays its own white-backed barcode there; do not draw a white box.

- [ ] **Step 4: Render it and LOOK at it**

Open the PNG. Geometry checks pass on unreadable covers — this has happened. Confirm title legibility at thumbnail size.

- [ ] **Step 5: REVIEW STOP** — show the user the wrap PNG and the eBook JPG.

---

### Task 8: KDP listing

**Files:**
- Create: `KDP-LISTING.md`

- [ ] **Step 1: Draft title and subtitle on the long-tail formula**

Name the exam + provider + what is inside + counts. Working title:

> **PSI National Real Estate License Exam Prep** — Salesperson & Broker National Portion, 1,000+ Explained Practice Questions, 4 Timed Mock Exams, and Calculator-Free Math Methods

Carry **no edition year** (the ASVAB precedent — it stops the book dating). Flag this to the user as a reversible decision.

- [ ] **Step 2: Write the description**

Lead with the differentiator: no calculator is allowed, and online candidates get no scratch paper. **No angle-bracket notation anywhere** — `<...>` blocked a PTCB book from publishing and entity-escaping does not survive KDP's editor.

- [ ] **Step 3: Keywords and categories**

7 keyword slots, long-tail, each naming the provider or the portion. Confirm on amazon.com with **US locale forced** — this machine geolocates to India.

- [ ] **Step 4: Compliance pass on the listing copy**

Re-read against the Global Constraints: no guaranteed pass, no real-exam claim, no implied endorsement, no "all 50 states" implication.

- [ ] **Step 5: REVIEW STOP** — hand the user the listing for upload. **Do not upload or publish.** KDP's previewer auto-advances to Pricing and can publish on its own.

---

## Self-Review

**Spec coverage:** §1 market rationale → no task needed (rationale, not deliverable). §2 product shape → Tasks 1, 7, 8. §3 verified weightings → Global Constraints table + Tasks 3a–3k, 4, 5. §4 Gate 0 findings → `EXAM-FACTS.md` (Task 1) + Task 1 Step 4 state table + Task 4. §5 compliance → Task 1 Step 3, Task 6 Step 1, Task 8 Step 4. §6 build tooling → Tasks 1, 6, 7. §7 open questions → pen name resolved (`Elliot Mayfield`); state order is out of scope for Book 1 and belongs to the Book 2 plan.

**Placeholder scan:** No TBD/TODO. Every QA step names an exact command and an exact acceptance threshold.

**Type consistency:** `EXAM-FACTS.md`, `ITEM-FORMAT.md`, `20-reserve-pool.md`, `build_exams.py` `POOL`/`PER_EXAM` are named identically everywhere. `PER_EXAM` values sum to 80; teaching quotas sum to 1,000; reserve quotas sum to 320.

**Known deviation from the writing-plans template:** the template ends each task with a git commit. This plan ends each task with a REVIEW STOP instead, because standing user instruction is that the user commits kbp book work manually after review.
