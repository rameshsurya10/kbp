# ElectricPass Book 1 — Journeyman Electrician Exam Prep (2026 NEC) — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a publish-ready, copyright-safe *Journeyman Electrician Exam Prep — 2026 NEC Edition*: 745 items (685 MCQ + 60 flashcards), 6×9, pen name Dane Ostrander. Every NEC value is verified against NFPA 70-2026 before publish.

**Architecture:**
- Markdown manuscript → `generate_book.py` (pandoc + WeasyPrint) → PDF / EPUB / DOCX / HTML.
- Two manuscripts: `manuscript/` keeps its `[VERIFY: 2026 NEC …]` tags; `manuscript-publish/` is produced by `strip_verify.py`.
- The QA gate suite `qa/` runs through `qa/run_all.sh`.
- Tooling is cloned from `RealEstate-PSI/Book-01-National/`, the newest and most-hardened toolchain. This book adds two gates: `qa/nec_tag_check.py` and `qa/table_guard.py`.

**Tech Stack:** Python 3, pandoc, WeasyPrint, Pillow/NumPy (cover), pytest (new gates only), Playwright MCP (NFPA verification).

**Spec:** `docs/superpowers/specs/2026-09-28-journeyman-electrician-nec2026-design.md`

## Global Constraints

- **COPYRIGHT (the account is one strike from termination):**
  - Never reproduce NEC (NFPA 70) text, a table, a table row block or a figure, and never closely paraphrase code wording.
  - Allowed: article, section and table numbers as locations; the one or two individual values a question needs; physics formulas; original prose.
  - No Markdown table may carry NEC table data. `qa/table_guard.py` enforces this.
- **Every NEC value or location claim** carries `[VERIFY: 2026 NEC <location>]` on the keyed option line or in the rationale. `qa/nec_tag_check.py` enforces this. Tags never go on distractors or on invented Practice Dwelling values.
- **NO agent git commit/add, and no KDP uploads.** The user commits and uploads. Every task ends at a **REVIEW STOP**, with review notes written to `ElectricPass/Book-01-Journeyman-NEC2026/.superpowers/sdd/`.
- **Do NOT create or run `format_cover.py`.** The cover pipeline is `compose_cover.py` only.
- **Edition:** 2026 NEC (NFPA 70-2026). Never cite a 2023 section number as current. The 2023 numbers appear only in Chapter 2's change map, labelled "2023".
- **State-variable facts are never universal:**
  - the NEC edition tested
  - item count, time and passing score
  - which references are allowed

  Write these as "confirm with your state" and point to the Chapter 1 table.
- **Item totals (exact):** 685 MCQ + 60 flashcards = 745.

  | File | MCQ |
  |---|---|
  | 02 | 25 |
  | 04 | 30 |
  | 05 | 50 |
  | 06 | 50 |
  | 06r | 25 |
  | 07 | 50 |
  | 08 | 50 |
  | 09 | 30 |
  | 09r | 25 |
  | 10 | 35 |
  | 11 | 45 |
  | 12 | 35 |
  | 12r | 25 |
  | 13 | 50 |
  | 14 | 80 |
  | 15 | 80 |

  Chapter 03 has 40 `**Drill N.**` drills, which are not MCQ.
- **Item format:** follow `ITEM-FORMAT.md` (copied from RealEstate and adapted in Task 1):
  - The stem regex is `^\*\*Q(\d+)\.\*\*` at column 0, with the stem on one line.
  - Options are A–D.
  - Q numbers are unique per file.
- **Answer-key gates, per file (from `qa/measure.py`):**
  - each letter is keyed about 25% of the time; max run ≤ 2; no repeated 4-letter window
  - the keyed option is the longest in ≤ 35% of items
  - options are formatted symmetrically
  - ascending numeric ladders are never permuted
- **US spelling** only ("license", "center", "color").
- **Pen name** `Dane Ostrander`. **Series** `ElectricPass`. **Price** $39.99 paperback / $12.99 Kindle. **Trim** 6×9, mirrored margins of 0.875in inside and 0.625in outside.

## Review Focus

1. **An NEC value in a rationale with no verify tag.** It would ship unverified, because `strip_verify.py` only removes tags and cannot know one is missing. `nec_tag_check.py` must flag it (Task 2 test `test_untagged_value_in_rationale_flagged`).
2. **A Markdown table of ampacities or conductor properties.** It would reproduce an NEC table. `table_guard.py` must flag any table whose header mentions AWG/kcmil together with °C, or "Ampacity", or "Volume Allowance" (Task 2 test `test_ampacity_table_flagged`). A table of invented Practice Dwelling values must pass (`test_practice_dwelling_table_passes`).
3. **A 2023 section number presented as current.** For example "220.12" used in a 2026 rationale when the load calculations moved to Article 120. `nec_tag_check.py --legacy` must flag bare `220.` references outside `02-*` (Task 2 test `test_legacy_220_outside_ch2_flagged`).
4. **Practice exam items that repeat chapter stems.** A candidate would recognise them, and the exam would stop measuring anything. Task 12 runs `qa/intra_overlap.py` and a cross-file stem-fingerprint check. There must be zero shared fingerprints.
5. **Calculation answers that round wrongly.** Examples: a VA total divided by 240 V giving amps, or a voltage-drop result. `qa/calc_check.py` must run on 13, 14 and 15 with zero mismatches. Task 11 adds a worked rounding example to the file so the gate proves coverage (it must report `checked >= 40`).

---

## File Structure

`ElectricPass/Book-01-Journeyman-NEC2026/`:

- `generate_book.py`, `strip_verify.py`, `kdp_style.css`, `compose_cover.py`: cloned from RealEstate-PSI and retitled.
  - Output slug: `Journeyman-NEC2026`
  - Title: "Journeyman Electrician Exam Prep — 2026 NEC Edition"
- `qa/`: all RealEstate gates copied, plus the new `nec_tag_check.py` and `table_guard.py`, and `tests/test_nec_gates.py`.
- `ITEM-FORMAT.md`, `EXAM-FACTS.md`, `NEC2026-MAP.md` (verified location map from Gate 0), `SME-PUNCHLIST.md`, `KDP-LISTING.md`.
- `manuscript/`:
  - `00-front-matter.md`
  - `01-exam-decoded.md`
  - `02-what-moved-2026.md`
  - `03-navigating-the-nec.md`
  - `04-definitions-theory.md`
  - `05-branch-circuits-feeders.md`
  - `06-conductors-overcurrent.md`
  - `06r-mixed-review-1.md`
  - `07-wiring-methods.md`
  - `08-grounding-bonding.md`
  - `09-services-sds.md`
  - `09r-mixed-review-2.md`
  - `10-equipment-devices.md`
  - `11-motors-transformers-control.md`
  - `12-special-occupancies.md`
  - `12r-mixed-review-3.md`
  - `13-calculation-workshop.md`
  - `14-practice-exam-1.md`
  - `15-practice-exam-2.md`
  - `16-flashcards.md`
  - `19-practice-dwelling.md` (the invented dataset)
  - `99-back-matter.md`
- `manuscript-publish/`: generated only by `strip_verify.py`.
- `.superpowers/sdd/`: `CONVENTIONS.md`, `progress.md`, per-task review notes.
- `cover/`: `front-art.png`, `front-art-SOURCE.txt`, `fonts/`.
- `output/`: build artifacts.

---

### Task 1: Scaffold, clone tooling, smoke build

**Files:**
- Create: the `ElectricPass/Book-01-Journeyman-NEC2026/` tree listed above.
- Copy from `RealEstate-PSI/Book-01-National/`: `generate_book.py`, `strip_verify.py`, `kdp_style.css`, `compose_cover.py`, `qa/*.py`, `qa/run_all.sh`, `ITEM-FORMAT.md`.

**Interfaces:**
- Produces:
  - `python3 generate_book.py [--html --pdf --epub --docx --smoke]`, which reads `$MANUSCRIPT_DIR_OVERRIDE` or `manuscript/`
  - `bash qa/run_all.sh`
  - output names `output/Journeyman-NEC2026-KDP.pdf`, `-eBook.epub`, `-Kindle.docx`, `.html`

- [ ] **Step 1:** Copy the files. Retitle every "PSI National Real Estate" / "Elliot Mayfield" / `RealEstate` string:

  ```bash
  cd ElectricPass/Book-01-Journeyman-NEC2026 && grep -rn "Real Estate\|Mayfield\|RealEstate\|PSI" *.py qa/ kdp_style.css
  ```

  Expected after editing: no hits, except generic PSI references inside `qa/` comments.
- [ ] **Step 2:** Remove the reserve-pool / `build_exams.py` references from `qa/run_all.sh` (this book has no reserve pool). Keep the per-file loop, the whole-book gates and the calculation gates.
- [ ] **Step 3:** Set the page geometry in `kdp_style.css`: `@page :left { margin-left: 0.625in; margin-right: 0.875in }`, `@page :right { margin-left: 0.875in; margin-right: 0.625in }`, trim `6in 9in`.
- [ ] **Step 4:** Write a stub `00-front-matter.md` (title page + "not affiliated with NFPA" disclaimer) and a stub `01-exam-decoded.md` (one heading).
- [ ] **Step 5:** Run `python3 generate_book.py --html --pdf --smoke`. Expected: `output/Journeyman-NEC2026-KDP.pdf` exists and `pdfinfo` shows `Page size: 432 x 648 pts`.
- [ ] **Step 6:** Rewrite `ITEM-FORMAT.md` §-references so they point at this book's filenames. The rules stay unchanged.
- [ ] **Step 7 (REVIEW STOP):** Write `.superpowers/sdd/task01-review.md` with the retitle grep output and the pdfinfo output.

### Task 2: New QA gates — NEC tag coverage and table guard (TDD)

**Files:**
- Create: `qa/nec_tag_check.py`, `qa/table_guard.py`, `qa/tests/test_nec_gates.py`
- Modify: `qa/run_all.sh` (add both gates under "whole-book gates")

**Interfaces:**
- `nec_tag_check.py <files...> [--legacy]` exits 1 and prints `file:line: reason` per finding.
- `table_guard.py <files...>` exits 1 and prints `file:line: NEC-shaped table header`.

- [ ] **Step 1: Write the failing tests.**

```python
# qa/tests/test_nec_gates.py
import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]

def run(script, text, tmp_path, name="05-x.md", *flags):
    p = tmp_path / name
    p.write_text(textwrap.dedent(text))
    r = subprocess.run([sys.executable, str(QA / script), *flags, str(p)], capture_output=True, text=True)
    return r.returncode, r.stdout

def test_untagged_value_in_rationale_flagged(tmp_path):
    rc, out = run("nec_tag_check.py", """
    **Q1.** What is the minimum size?
    A. 14 AWG
    B. 12 AWG
    C. 10 AWG
    D. 8 AWG
    **Answer: B.** Table 310.16 gives 25 amperes for this conductor.
    """, tmp_path)
    assert rc == 1 and "05-x.md:7" in out

def test_tagged_value_passes(tmp_path):
    rc, _ = run("nec_tag_check.py", """
    **Answer: B.** Table 310.16 gives 25 amperes. [VERIFY: 2026 NEC Table 310.16]
    """, tmp_path)
    assert rc == 0

def test_prose_without_nec_location_passes(tmp_path):
    rc, _ = run("nec_tag_check.py", "Ohm's law says 240 V / 20 A = 12 ohms.\n", tmp_path)
    assert rc == 0

def test_legacy_220_outside_ch2_flagged(tmp_path):
    rc, out = run("nec_tag_check.py", "See 220.12 for lighting load. [VERIFY: 2026 NEC 220.12]\n", tmp_path, "05-x.md", "--legacy")
    assert rc == 1 and "legacy" in out

def test_legacy_220_inside_ch2_allowed(tmp_path):
    rc, _ = run("nec_tag_check.py", "In 2023 this was 220.12. [VERIFY: 2026 NEC 120.x]\n", tmp_path, "02-what-moved-2026.md", "--legacy")
    assert rc == 0

def test_ampacity_table_flagged(tmp_path):
    rc, out = run("table_guard.py", """
    | Size (AWG) | 60°C | 75°C | 90°C |
    |---|---|---|---|
    | 14 | 15 | 20 | 25 |
    """, tmp_path)
    assert rc == 1 and "NEC-shaped" in out

def test_practice_dwelling_table_passes(tmp_path):
    rc, _ = run("table_guard.py", """
    | Practice Dwelling item | Value |
    |---|---|
    | Floor area | 2,400 ft² |
    """, tmp_path)
    assert rc == 0
```

- [ ] **Step 2:** Run `python3 -m pytest qa/tests/test_nec_gates.py -v`. Expected: all FAIL (the scripts don't exist yet).
- [ ] **Step 3: Implement the gates.**

```python
#!/usr/bin/env python3
"""nec_tag_check.py — every NEC location citation must carry a [VERIFY ...] tag
on the same line, so strip_verify.py can never publish an unverified value.
--legacy also flags 2023-only load-calc numbers (Article 220) outside Chapter 2."""
import re, sys, pathlib
NEC_LOC = re.compile(r'\b(?:Table\s+\d{3}\.\d+|Article\s+\d{3}|\d{3}\.\d+(?:\([A-Z0-9]+\))*)')
TAG = re.compile(r'\[[^\]]*VERIFY[^\]]*\]', re.I)
LEGACY = re.compile(r'\b220\.\d+')

def main(argv):
    legacy = '--legacy' in argv
    files = [a for a in argv if not a.startswith('--')]
    bad = 0
    for f in files:
        name = pathlib.Path(f).name
        for i, line in enumerate(pathlib.Path(f).read_text().splitlines(), 1):
            if NEC_LOC.search(line) and not TAG.search(line):
                print(f"{name}:{i}: NEC citation without [VERIFY] tag"); bad += 1
            if legacy and not name.startswith('02-') and LEGACY.search(TAG.sub('', line)):
                print(f"{name}:{i}: legacy 2023 Article 220 number outside Chapter 2"); bad += 1
    print(f"nec_tag_check: {bad} finding(s)")
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
```

```python
#!/usr/bin/env python3
"""table_guard.py — block Markdown tables shaped like NEC tables (copyright)."""
import re, sys, pathlib
SIZE = re.compile(r'\b(AWG|kcmil)\b', re.I)
TEMP = re.compile(r'\d{2}\s*°\s*C')
WORDS = re.compile(r'ampacit|volume allowance|free space|conductor properties|full-load current|demand factor', re.I)

def main(files):
    bad = 0
    for f in files:
        name = pathlib.Path(f).name
        for i, line in enumerate(pathlib.Path(f).read_text().splitlines(), 1):
            s = line.strip()
            if not (s.startswith('|') and s.endswith('|')) or set(s) <= set('|-: '):
                continue
            if (SIZE.search(s) and TEMP.search(s)) or WORDS.search(s):
                print(f"{name}:{i}: NEC-shaped table header"); bad += 1
    print(f"table_guard: {bad} finding(s)")
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4:** Run `python3 -m pytest qa/tests/test_nec_gates.py -v`. Expected: 7 passed.
- [ ] **Step 5:** Add these lines to `qa/run_all.sh` under "whole-book gates": `python3 qa/nec_tag_check.py --legacy manuscript/*.md || rc=1` and `python3 qa/table_guard.py manuscript/*.md || rc=1`. Run `bash qa/run_all.sh`. Expected: no Python traceback. Item-count FAILs on the stub chapters are expected at this stage.
- [ ] **Step 6 (REVIEW STOP):** Write `task02-review.md` with the pytest output.

### Task 3: Gate 0 — verify the 2026 NEC anchors in NFPA (requires the user)

**Files:**
- Create: `NEC2026-MAP.md`, `EXAM-FACTS.md`

**Interfaces:**
- Produces `NEC2026-MAP.md`, the only source drafters may cite for locations. Its columns are `topic | 2026 location | 2023 location | verified (Y/N) | evidence`.

- [ ] **Step 1:** Ask the user to log in to NFPA's free access (nfpa.org → free access → NFPA 70, 2026) in the Playwright browser. **STOP until they confirm.**
- [ ] **Step 2:** Verify these rows, recording evidence as "viewed <location>, <date>, screenshot filename":
  - load calculations are Article 120, and the section numbers for dwelling general lighting, small-appliance/laundry, the standard method and the optional method
  - the dwelling general lighting unit load value
  - the location of the ampacity table (310.16) and the adjustment/correction sections
  - the Chapter 9 conduit-fill tables and the box-fill section (314.16)
  - Article 250 part structure
  - motor FLC tables (430.248 / 430.250) and the 430.52 OCPD table
  - the article numbers for the class 1/2/3 circuit reorganisation and any 2026 renumbering the viewer's "what's new" shows

  Save screenshots under `.superpowers/sdd/nfpa/`, which is never published.
- [ ] **Step 3:** If Article 120 **or** the 2 VA/ft² value is NOT confirmed, **STOP** and report to the user. Chapters 2 and 13 depend on them.
- [ ] **Step 4:** Write `EXAM-FACTS.md` from the spec §2 table, with source URLs. Re-open PSI bulletins 1682 (Texas) and 3399 (Colorado) and note any outline change since 2026-09-28.
- [ ] **Step 5 (REVIEW STOP):** `task03-review.md` lists every row with Y/N. The user reviews it before any drafting begins.

### Task 4: Drafting conventions and the invented Practice Dwelling

**Files:**
- Create: `.superpowers/sdd/CONVENTIONS.md`, `manuscript/19-practice-dwelling.md`

- [ ] **Step 1:** `CONVENTIONS.md` covers:
  - item format (link to `ITEM-FORMAT.md`)
  - the `[VERIFY: 2026 NEC <loc>]` placement rule
  - copyright rules (locations and single values only; no tables)
  - the US spelling list
  - rationale shape: why the key is right, citing its location, then one line per wrong option naming the misconception
  - bans on "real exam question", on pass guarantees, and on a universal passing score
- [ ] **Step 2:** `19-practice-dwelling.md` defines the invented "ElectricPass Practice Dwelling": 2,400 ft² living area, 120/240 V single-phase service, a named appliance list with invented nameplate VA, and one invented detached shop with a 5 hp 240 V motor. It ends with a `VALUES-INDEX` table (invented values only; `table_guard` must pass it).
- [ ] **Step 3:** Run `python3 qa/table_guard.py manuscript/19-practice-dwelling.md`. Expected: `0 finding(s)`.
- [ ] **Step 4 (REVIEW STOP):** `task04-review.md`.

### Task 5: Front matter, Chapter 1 "Exam decoded", Chapter 2 "What moved in 2026" (25 MCQ)

**Files:** `manuscript/00-front-matter.md`, `01-exam-decoded.md`, `02-what-moved-2026.md`

- [ ] **Step 1:** Front matter:
  - title
  - copyright page with the NFPA non-affiliation disclaimer and a "bring your own NEC" note
  - how to use the book
  - three study plans (6-week / 2-week / weekend), whose content must exist in the book
- [ ] **Step 2:** Chapter 1:
  - vendors by state
  - NEC edition by state, from `EXAM-FACTS.md`, with dated "as of" wording
  - the rules on allowed references (Texas: publisher's permanent tabs only)
  - the 70% scoring model per state
  - time strategy for open-book lookups
- [ ] **Step 3:** Chapter 2: the change map, built only from `NEC2026-MAP.md` rows marked Y, plus 25 MCQ. It is the only file allowed to print 2023 numbers, each labelled "(2023)".
- [ ] **Step 4:** Run the gates on these files:

  ```bash
  python3 qa/measure.py manuscript/02-what-moved-2026.md
  python3 qa/nec_tag_check.py --legacy manuscript/0[0-2]*.md
  python3 qa/table_guard.py manuscript/0[0-2]*.md
  ```

  Expected: `stems=25`, all gates PASS, 0 findings.
- [ ] **Step 5:** Build with `python3 generate_book.py --html --pdf`. Render chapters 1–2 and look at them.
- [ ] **Step 6 (REVIEW STOP):** An independent reviewer checks copyright (n-gram closeness to NEC wording), every 2026/2023 pair against `NEC2026-MAP.md`, and the "as of" dating. Notes go to `task05-review.md`.

### Task 6: Chapter 3 "Navigating the NEC" (40 drills) and Chapter 4 "Definitions and theory" (30 MCQ)

**Files:** `03-navigating-the-nec.md`, `04-definitions-theory.md`

- [ ] **Step 1:** Chapter 3 covers the Chapter 1–9 structure, the index method, how to tab within your state's rules, and 40 `**Drill N.**` locate-it drills. Each drill answer gives a location with a verify tag. There are no MCQ in this chapter.
- [ ] **Step 2:** Chapter 4 has 30 MCQ: Article 100 definitions (paraphrased concepts, never the definition text) plus Ohm's law and power formulas.
- [ ] **Step 3:** Run the gates:

  ```bash
  python3 qa/measure.py manuscript/04-definitions-theory.md
  python3 qa/calc_check.py manuscript/04-definitions-theory.md
  python3 qa/nec_tag_check.py --legacy manuscript/0[34]*.md
  grep -c '^\*\*Drill [0-9]\+\.' manuscript/03-navigating-the-nec.md
  ```

  Expected: `stems=30`, 0 calculation mismatches, `40`.
- [ ] **Step 4 (REVIEW STOP):** Independent review. Notes go to `task06-review.md`.

### Task 7: Chapters 5 and 6, plus Mixed Review 1 (125 MCQ)

**Files:** `05-branch-circuits-feeders.md` (50), `06-conductors-overcurrent.md` (50), `06r-mixed-review-1.md` (25)

- [ ] **Step 1:** Draft chapter 5 (teaching sections plus 50 MCQ), then chapter 6 (50 MCQ). Ampacity items state the needed value inside the question and never print a table.
- [ ] **Step 2:** Mixed Review 1: 25 MCQ drawn across chapters 2–6, with no stem reused from them.
- [ ] **Step 3:** Run `bash qa/run_all.sh`. Expected: these three files pass every per-file gate, `nec_tag_check` and `table_guard` report 0 findings, and `intra_overlap` reports 0 cross-file duplicates.
- [ ] **Step 4 (REVIEW STOP):** Independent review, covering technical accuracy against `NEC2026-MAP.md` and copyright. Notes go to `task07-review.md`.

### Task 8: Chapters 7 and 8 (100 MCQ)

**Files:** `07-wiring-methods.md` (50), `08-grounding-bonding.md` (50)

- [ ] **Step 1:** Draft chapter 7: raceways, cables, boxes, box fill and conduit fill. Fill problems give per-conductor volume or area values in the question and cite the table location.
- [ ] **Step 2:** Draft chapter 8: Article 250 parts, GEC/EGC sizing concepts, bonding, and separately derived system bonding.
- [ ] **Step 3:** Run `bash qa/run_all.sh` and `python3 qa/calc_check.py manuscript/07-wiring-methods.md`. Expected: all pass, and calc_check reports `checked >= 10` with 0 mismatches.
- [ ] **Step 4 (REVIEW STOP):** `task08-review.md`.

### Task 9: Chapter 9, Mixed Review 2, Chapter 10 (90 MCQ)

**Files:** `09-services-sds.md` (30), `09r-mixed-review-2.md` (25), `10-equipment-devices.md` (35)

- [ ] **Step 1:** Draft all three. Mixed Review 2 draws from chapters 7–9.
- [ ] **Step 2:** Run `bash qa/run_all.sh`. Expected: all pass, 0 findings.
- [ ] **Step 3 (REVIEW STOP):** `task09-review.md`.

### Task 10: Chapter 11, Chapter 12, Mixed Review 3 (105 MCQ)

**Files:** `11-motors-transformers-control.md` (45), `12-special-occupancies.md` (35), `12r-mixed-review-3.md` (25)

- [ ] **Step 1:** Chapter 11 covers motor FLC from the table location (the value is given in the question), branch-circuit conductor at 125%, OCPD, overload, transformer basics and control circuits.
- [ ] **Step 2:** Chapter 12 covers hazardous-location classification concepts, pools (680), PV (690) and EV charging (625).
- [ ] **Step 3:** Mixed Review 3 draws from chapters 10–12.
- [ ] **Step 4:** Run `bash qa/run_all.sh`. Expected: all pass.
- [ ] **Step 5 (REVIEW STOP):** `task10-review.md`.

### Task 11: Chapter 13 "Calculation workshop" (50 MCQ)

**Files:** `13-calculation-workshop.md`

- [ ] **Step 1:** Eight stations, each with a worked example on the Practice Dwelling followed by practice MCQ:
  1. dwelling standard load
  2. dwelling optional load
  3. voltage drop (single-phase and three-phase)
  4. box fill
  5. conduit fill
  6. motor conductor and OCPD
  7. adjustment and correction
  8. Ohm's law and power

  Every arithmetic step is written in a `calc_check`-parsable form: `A x B = C`, `A / B = C`, with `->` for rounding.
- [ ] **Step 2:** Run `python3 qa/calc_check.py manuscript/13-calculation-workshop.md`. Expected: `checked >= 40`, 0 mismatches.
- [ ] **Step 3:** An independent agent recomputes all 50 answers from scratch without seeing the keys, and the two key sets are diffed. Expected: 0 disagreements.
- [ ] **Step 4:** Run `python3 qa/measure.py manuscript/13-calculation-workshop.md`. The key-balance gate cannot be met by permuting ascending numeric ladders, so ladders stay ascending. Record any documented exemption in the review, as was done for the PTCB math chapter.
- [ ] **Step 5 (REVIEW STOP):** `task11-review.md`.

### Task 12: Two 80-question practice exams

**Files:** `14-practice-exam-1.md`, `15-practice-exam-2.md`

- [ ] **Step 1:** Each exam's topic mix over 80 items:

  | Topic | Items |
  |---|---|
  | Wiring methods | 16 |
  | Branch circuits + feeders | 14 |
  | Grounding | 10 |
  | Equipment + overcurrent | 10 |
  | Services | 8 |
  | Motors, transformers and control | 8 |
  | Special occupancies and equipment | 8 |
  | General | 6 |

  Of those, 16 items are calculations. Tag each item with `<!-- TAG: <topic> -->`.
- [ ] **Step 2:** Answer key and rationales sit at the end of each exam, with a score band table reading "70% = 56/80; confirm your state's pass mark".
- [ ] **Step 3:** Run `bash qa/run_all.sh` and `python3 qa/intra_overlap.py manuscript`. Expected: 0 stems shared with any chapter or with the other exam.
- [ ] **Step 4:** Count tags per exam:

  ```bash
  grep -o 'TAG: [a-z-]*' manuscript/14-practice-exam-1.md | sort | uniq -c
  ```

  Expected: the counts match Step 1 exactly.
- [ ] **Step 5 (REVIEW STOP):** `task12-review.md`.

### Task 13: Flashcards and back matter

**Files:** `16-flashcards.md`, `99-back-matter.md`

- [ ] **Step 1:** 60 flashcards in the `^\*\*[0-9]+\.\s` format: 30 "where is it" cards (location with a verify tag) and 30 concept or formula cards.
- [ ] **Step 2:** Back matter holds a formula card (physics only), an original glossary of about 45 terms in our own words, and an "about the author" note for Dane Ostrander that makes no false credential claims.
- [ ] **Step 3:** Check the MCQ total:

  ```bash
  grep -c '^\*\*Q[0-9]\+\.\*\*' manuscript/*.md | awk -F: '{s+=$2} END {print s}'
  ```

  Expected: `685`.

  Check the flashcards:

  ```bash
  grep -c '^\*\*[0-9]\+\.\s' manuscript/16-flashcards.md
  ```

  Expected: `60`.
- [ ] **Step 4 (REVIEW STOP):** `task13-review.md`.

### Task 14: NFPA verification pass (requires the user to log in)

**Files:**
- Create: `SME-PUNCHLIST.md`, generated from every `[VERIFY...]` tag with its file:line, claim and location.
- Modify: manuscript files, only where a claim fails verification.

- [ ] **Step 1:** Extract the rows:

  ```bash
  grep -n -o '\[VERIFY[^]]*\]' manuscript/*.md | sort -u
  ```

  Collapse rows that share a location. Expected: at most about 900 unique locations.
- [ ] **Step 2:** With the user logged in to NFPA, verify each unique location and value. Mark `Cleared=Y` with evidence, or `N` with the correct value.
- [ ] **Step 3:** Fix every N row: correct the value, recompute the arithmetic, or cut the item and write a replacement. Re-run `bash qa/run_all.sh`.
- [ ] **Step 4:** Gate check: `grep -c '| N |' SME-PUNCHLIST.md`. Expected: `0`. If it is not 0, STOP. Nothing proceeds to Task 15.
- [ ] **Step 5 (REVIEW STOP):** `task14-review.md`, with the counts cleared, corrected and cut.

### Task 15: Final QA, publish edition, build

- [ ] **Step 1:** `bash qa/run_all.sh` prints `ALL GATES PASS`.
- [ ] **Step 2:** Run `python3 strip_verify.py`, then check `grep -rc 'VERIFY' manuscript-publish/ | awk -F: '{s+=$2} END{print s}'`. Expected: `0`. Also check that the answer keys are byte-identical to the SME edition. `strip_verify` does this itself; confirm it exits 0.
- [ ] **Step 3:** Build with `MANUSCRIPT_DIR_OVERRIDE=manuscript-publish python3 generate_book.py --html --pdf --epub --docx`. HTML and PDF must be rebuilt together.
- [ ] **Step 4:** Spelling check:

  ```bash
  pdftotext output/Journeyman-NEC2026-KDP.pdf - | grep -ciE 'licence|colour|centre|behaviour|metre'
  ```

  Expected: `0`.
- [ ] **Step 5:** Run `pdfinfo` and record the page count as PAGE_COUNT for the cover. Expected: 440–520pp.
- [ ] **Step 6:** Run `/fix_docx_toc.py` on `output/Journeyman-NEC2026-Kindle.docx`, then confirm the TOC links are greater than 0.
- [ ] **Step 7:** Visual check: render 10 random PDF pages to PNG and look at them for layout breaks, orphan headings and leaked notes.
- [ ] **Step 8 (REVIEW STOP):** `task15-review.md`.

### Task 16: Cover and KDP listing

**Files:** `cover/front-art.png`, `cover/front-art-SOURCE.txt`, `compose_cover.py` (config only), `KDP-LISTING.md`

- [ ] **Step 1:** Find three text-free, brand-free Pexels/Unsplash photos (panel, conduit, wiring work), each at least 3000px on the long edge. Record their IDs and licences.
- [ ] **Step 2:** Build three cover directions. Show them to the user side by side at thumbnail size, and let the user pick.
- [ ] **Step 3:** Set PAGE_COUNT, spine width (PAGE_COUNT × 0.0025in on white paper) and title strings. Run `python3 compose_cover.py`.
- [ ] **Step 4:** Measure, in rendered pixels:
  - spine text at least 0.375in from the trimmed top and bottom
  - no text in the barcode corner of the back cover
  - no white box drawn
  - wrap width matching KDP's template for PAGE_COUNT
- [ ] **Step 5:** `KDP-LISTING.md` contents:
  - title and subtitle
  - a plain-text description with no `<…>` notation, and counts matching the built book
  - 7 keywords
  - 3 categories
  - $39.99 / $12.99, KDP Select, Expanded Distribution
  - a note to answer the AI questionnaire fresh, not from KDP's prefill
- [ ] **Step 6 (REVIEW STOP):** The user reviews, commits and uploads.

---

## Self-Review

- **Spec coverage:**

  | Spec section | Covered by |
  |---|---|
  | §1–2 exam facts | Task 3 (EXAM-FACTS.md), Task 5 (Chapter 1) |
  | §3 copyright | Global Constraints, Task 2 (table_guard), Task 5 review (n-gram) |
  | §4 verification | Task 2 (tag gate), Task 3 (Gate 0), Task 14 (punch list), Task 15 (strip) |
  | §5 chapters and counts | Tasks 5–13 (sum checked in Task 13) |
  | §6 format, price, listing | Task 1 (margins), Tasks 15–16 |
  | §7 tooling | Task 1 |
  | §8 cover | Task 16 |
  | §9 roadmap | not built here, by design |
  | §10 risks | Tasks 3, 14 and 5 (per-state table) |
  | §11 Gate 0 | Task 3 |

- **Count check:** 25+30+50+50+25+50+50+30+25+35+45+35+25+50+80+80 = 685 ✓
- **Names:** the `nec_tag_check.py` / `table_guard.py` names and flags match across Task 2, `run_all.sh` and the later tasks. Output slug `Journeyman-NEC2026` is consistent.
