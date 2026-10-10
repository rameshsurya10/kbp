# ATI TEAS 7 Study Guide — Book 1 — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a publish-ready, full-colour 8.5×11 *ATI TEAS 7 Study Guide* by Leah Brennan. It prints 800 practice questions (500 in chapters and 2×150 practice tests), with Servier Medical Art-credited anatomy figures *(amended 2026-09-28: not OpenStax — see EXAM-FACTS.md)* and every fact and math answer verified.

**Architecture:** A Markdown manuscript goes through `generate_book.py` (pandoc + WeasyPrint) to produce PDF, DOCX and HTML. There are two manuscripts:
- `manuscript/` keeps its `[VERIFY: OpenStax …]` tags.
- `manuscript-publish/` is produced from it by `strip_verify.py`.

The tooling is cloned from `RealEstate-PSI/Book-01-National/`, which is already 8.5×11 and carries the full `qa/` suite. This plan adds one new gate, `qa/fig_credit_check.py`.

**Tech Stack:** Python 3, pandoc, WeasyPrint (SVG and colour), Pillow/NumPy (cover), pytest (new gate only), Playwright MCP (Amazon/KDP checks).

**Spec:** `docs/superpowers/specs/2026-09-28-ati-teas7-design.md`

## Global Constraints

**Claims and trademarks**
- Copyright page and back cover carry exactly: `TEAS® and ATI TEAS® are registered trademarks of Assessment Technologies Institute, LLC, which does not sponsor or endorse this product.`
- Never claim "real exam questions", a guaranteed score, a universal passing score, or ATI endorsement. Each school sets its own cutoff.
- **No QR-gated or online-only content.** Everything advertised is printed.
- The cover, subtitle and listing claim only counts and features that the built PDF actually has.

**Exam facts** (use these verbatim):

| Section | Scored items | Time | Sub-domains |
|---|---|---|---|
| Reading | 39 | 55 min | Key Ideas & Details 15, Craft & Structure 9, Integration of Knowledge & Ideas 15 |
| Math | 34 | 57 min | Numbers & Algebra 18, Measurement & Data 16 |
| Science | 44 | 60 min | Human A&P 18, Biology 9, Chemistry 8, Scientific Reasoning 9 |
| English & Language Usage | 33 | 37 min | Conventions 12, Knowledge of Language 11, Vocabulary 10 |

- Totals: 170 items (150 scored + 20 unscored), 209 min.
- A 4-function calculator (+ %, √, memory) is provided on screen; personal calculators are not allowed.

**Item totals** (exact):

| File | Items |
|---|---|
| 02 Reading | 105 |
| 03 Math | 110 |
| 04 A&P | 85 |
| 05 Bio/Chem/SR | 85 |
| 06 English | 95 |
| 07 Mixed | 20 |
| 08 Test 1 | 150 |
| 09 Test 2 | 150 |
| **Total** | **800** |

**Item format:** follow `ITEM-FORMAT.md`. Stems match `^\*\*Q(\d+)\.\*\*` at column 0, on one line. Options are A–D. Q numbers are unique per file.

**Answer-key gates** (`qa/measure.py`, per file):
- each letter keyed about 25% of the time
- max run of the same letter ≤ 2, and no repeated 4-letter window
- the keyed option is the longest in ≤ 35% of items
- ascending numeric ladders are never permuted

**Accuracy**
- Science claims carry `[VERIFY: OpenStax <A&P 2e|Biology 2e|Chemistry 2e> <section>]` on the keyed line or in the rationale.
- Every math item is re-solved blind before its task completes.

**Figures**

*(amended 2026-09-28: OpenStax figures are CC BY-NC-SA — see EXAM-FACTS.md)*

- Servier Medical Art figures (CC BY 4.0) each carry a credit line directly below them: `*Figure: Servier Medical Art (smart.servier.com), CC BY 4.0[, modified]*`.
- Every figure is listed in `figures/SOURCES.md`.
- **No AI-generated images anywhere.**
- **No OpenStax figures anywhere** (their A&P/Biology/Chemistry 2e are CC BY-NC-SA — NonCommercial — not CC BY 4.0; `qa/fig_credit_check.py` rejects any OpenStax-credited figure outright).

**Format and price**
- 8.5×11, standard colour ink, white paper, target ~320pp.
- $39.99 paperback / $12.99 Kindle.
- Pen name `Leah Brennan`.
- US spelling.

**Process**
- **No agent `git commit` or `git add`, and no uploads.** Every task ends at a REVIEW STOP.
- Do not create or run `format_cover.py`.

## Review Focus

1. **A figure placed without its credit line, missing from SOURCES.md, or credited to OpenStax.** That is a licence breach on a one-strike account — and, for OpenStax specifically, a realized one: Task 2's Gate 0 found *Anatomy and Physiology 2e*, *Biology 2e* and *Chemistry 2e* are CC BY-NC-SA (NonCommercial), not CC BY 4.0, so the book's figures now come from Servier Medical Art (CC BY 4.0) or original SVG instead *(amended 2026-09-28: see EXAM-FACTS.md)*. `qa/fig_credit_check.py` must flag all three cases (Task 2 tests: `test_missing_credit_flagged`, `test_missing_sources_entry_flagged`, `test_openstax_credited_listed_figure_rejected`).
2. **A practice test whose section counts are not 39/34/44/33.** It would misrepresent the exam. Tasks 10 and 11 count `<!-- TAG: section -->` per test and must match exactly.
3. **A math key that is wrong but self-consistent** (the competitors' top complaint). Tasks 5, 10 and 11 require a blind re-solve diff with 0 disagreements. `calc_check` alone can't catch a wrong setup.
4. **Advertised count ≠ built count** (the "800" in the subtitle). Task 13 recounts stems in `manuscript-publish/` and must reach exactly 800 before the listing is written.
5. **A figure illegible at print size.** Task 6 renders each figure page at 100% on 8.5×11 and records a legibility check (smallest label ≥ 7pt equivalent).

---

## File Structure

All paths are under `TEAS/Book-01-TEAS7/`:

- `generate_book.py`, `strip_verify.py`, `kdp_style.css` (with colour), `compose_cover.py`: cloned and retitled. Slug `TEAS7`.
- `qa/`: the cloned gates, plus `fig_credit_check.py` and `tests/test_fig_credit.py`.
- `ITEM-FORMAT.md`, `EXAM-FACTS.md`, `SME-PUNCHLIST.md`, `KDP-LISTING.md`
- `figures/`: the image files, plus `SOURCES.md`.
- `manuscript/`:
  - `00-front-matter.md`
  - `01-exam-decoded.md`
  - `02-reading.md`
  - `03-math.md`
  - `04-science-anatomy.md`
  - `05-science-bio-chem.md`
  - `06-english.md`
  - `07-mixed-review.md`
  - `08-practice-test-1.md`
  - `09-practice-test-2.md`
  - `99-back-matter.md`
- `manuscript-publish/`: generated only.
- `.superpowers/sdd/`: `CONVENTIONS.md` and review notes.
- `cover/`: cover art, `front-art-SOURCE.txt`, `fonts/`.
- `output/`: build output.

---

### Task 1: Scaffold, clone tooling, colour CSS, smoke build

**Files:**
- Create the `TEAS/Book-01-TEAS7/` tree listed above.
- Copy from `RealEstate-PSI/Book-01-National/`: `generate_book.py`, `strip_verify.py`, `kdp_style.css`, `compose_cover.py`, `qa/*.py`, `qa/run_all.sh`, `ITEM-FORMAT.md`.

**Interfaces:**
- Produces `python3 generate_book.py [--html --pdf --docx --smoke]`, which reads `$MANUSCRIPT_DIR_OVERRIDE` or `manuscript/`.
- Outputs: `output/TEAS7-KDP.pdf`, `output/TEAS7-Kindle.docx`, `output/TEAS7.html`.
- Produces `bash qa/run_all.sh`.

- [ ] **Step 1:** Copy the files, then retitle every real-estate, PSI or Mayfield string. Check with:

  ```bash
  grep -rniE "real estate|mayfield|realestate|psi|broker" *.py qa/ kdp_style.css
  ```

  Expected: 0 hits in printable strings.
- [ ] **Step 2:** In `qa/run_all.sh`, remove the reserve-pool and `build_exams` lines. In `generate_book.py`:
  - Set `TEACHING_CHAPTER_FILE` to match `02-`…`07-` (answers at the chapter end).
  - Exclude `00`, `01`, `08`, `09` and `99`. The tests carry their own keys at the end.
  - Update the stale comments.
  - Make `BUILD_EXCLUDE` empty.
  - Set `compose_cover.py` trim to 8.5×11. Set `PAGE_COUNT = 320` as a placeholder.
  - Replace any source-book back-cover copy with `PLACEHOLDER` text.
- [ ] **Step 3:** Colour CSS in `kdp_style.css`:
  - section accent colours, defined as CSS variables: Reading `#1f5fa8`, Math `#2e7d32`, Science `#b23a48`, English `#6a4c93`
  - accented h1/h2
  - `.callout` boxes with a light tint
  - body text stays black

  Contrast check: every accent against white must be ≥ 4.5:1. Verify with a Python WCAG contrast calculation and record the ratios.
- [ ] **Step 4:** Write stubs:
  - `00-front-matter.md`: title, author, and the verbatim trademark disclaimer.
  - `01-exam-decoded.md`: one heading.
  - `02-reading.md`: one sample item in `ITEM-FORMAT`, so the colour and answer-at-end paths render.
- [ ] **Step 5:** Run `python3 generate_book.py --html --pdf`. Expected: `pdfinfo output/TEAS7-KDP.pdf` shows `612 x 792 pts`, and the heading colours are visible when page 1 is rendered to PNG.
- [ ] **Step 6:** Test the regex with this one-liner:

  ```bash
  python3 -c "import re,generate_book as g;print([f for f in ['02-reading.md','07-mixed-review.md','08-practice-test-1.md','01-exam-decoded.md','99-back-matter.md'] if re.match(g.TEACHING_CHAPTER_FILE,f)])"
  ```

  Expected: `['02-reading.md', '07-mixed-review.md']`. Adapt it if the constant is a compiled pattern.
- [ ] **Step 7 (REVIEW STOP):** Write `task01-review.md` with the grep, pdfinfo and contrast outputs.

### Task 2: Figure-credit gate (TDD), Gate 0, conventions

**Files:**
- Create: `qa/fig_credit_check.py`, `qa/tests/test_fig_credit.py`, `EXAM-FACTS.md`, `.superpowers/sdd/CONVENTIONS.md`, `figures/SOURCES.md`
- Modify: `qa/run_all.sh`

**Interfaces:**
- `fig_credit_check.py <md files...> [--sources figures/SOURCES.md]` exits 1 on any finding and prints `file:line: reason`.

- [ ] **Step 1: Write the failing tests.**

```python
# qa/tests/test_fig_credit.py
import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]

def run(tmp_path, md, sources):
    (tmp_path / "SOURCES.md").write_text(textwrap.dedent(sources))
    p = tmp_path / "04-x.md"; p.write_text(textwrap.dedent(md))
    r = subprocess.run([sys.executable, str(QA / "fig_credit_check.py"), str(p),
                        "--sources", str(tmp_path / "SOURCES.md")], capture_output=True, text=True)
    return r.returncode, r.stdout

SRC = "| heart.png | OpenStax Anatomy and Physiology 2e | CC BY 4.0 | https://openstax.org/x |\n"

def test_credited_listed_figure_passes(tmp_path):
    rc, _ = run(tmp_path, """
    ![The heart](figures/heart.png)

    *Figure: OpenStax, Anatomy and Physiology 2e, CC BY 4.0, openstax.org*
    """, SRC)
    assert rc == 0

def test_missing_credit_flagged(tmp_path):
    rc, out = run(tmp_path, """
    ![The heart](figures/heart.png)

    The heart has four chambers.
    """, SRC)
    assert rc == 1 and "credit" in out

def test_missing_sources_entry_flagged(tmp_path):
    rc, out = run(tmp_path, """
    ![Lungs](figures/lungs.png)
    *Figure: OpenStax, Anatomy and Physiology 2e, CC BY 4.0, openstax.org*
    """, SRC)
    assert rc == 1 and "SOURCES" in out

def test_original_svg_needs_original_credit(tmp_path):
    rc, _ = run(tmp_path, """
    ![Graph](figures/graph.svg)
    *Figure: original illustration by the author.*
    """, SRC + "| graph.svg | original | author | n/a |\n")
    assert rc == 0
```

- [ ] **Step 2:** Run `python3 -m pytest qa/tests/test_fig_credit.py -v`. Expected: 4 FAIL, because the script doesn't exist yet.
- [ ] **Step 3: Implement.**

```python
#!/usr/bin/env python3
"""fig_credit_check.py — every image must (1) have a credit line as the next
non-blank line, starting '*Figure:' and naming OpenStax + CC BY 4.0 or
'original illustration', and (2) be listed by filename in figures/SOURCES.md."""
import re, sys, pathlib
IMG = re.compile(r'!\[[^\]]*\]\(([^)]+)\)')
CREDIT = re.compile(r'^\*Figure:.*(OpenStax.*CC BY 4\.0|original illustration)', re.I)

def main(argv):
    src = pathlib.Path('figures/SOURCES.md')
    if '--sources' in argv:
        i = argv.index('--sources'); src = pathlib.Path(argv[i + 1]); argv = argv[:i] + argv[i + 2:]
    listed = src.read_text() if src.exists() else ''
    bad = 0
    for f in argv:
        lines = pathlib.Path(f).read_text().splitlines()
        for n, line in enumerate(lines):
            m = IMG.search(line)
            if not m:
                continue
            name = pathlib.Path(m.group(1)).name
            nxt = next((l.strip() for l in lines[n + 1:] if l.strip()), '')
            if not CREDIT.match(nxt):
                print(f"{pathlib.Path(f).name}:{n+1}: {name} missing credit line"); bad += 1
            if name not in listed:
                print(f"{pathlib.Path(f).name}:{n+1}: {name} not listed in SOURCES.md"); bad += 1
    print(f"fig_credit_check: {bad} finding(s)")
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4:** Run the tests again. Expected: 4 passed. Then add `python3 qa/fig_credit_check.py manuscript/*.md || rc=1` to `run_all.sh` under the whole-book gates.
- [ ] **Step 5: Gate 0.**
  - Re-confirm the section and sub-domain counts on help.atitesting.com (the content-areas page) and on the official outline PDF. If any count differs from Global Constraints, **STOP** and report.
  - Confirm on openstax.org that *Anatomy and Physiology 2e*, *Biology 2e* and *Chemistry 2e* are CC BY 4.0. Record the exact attribution wording OpenStax requests.
  - Write `EXAM-FACTS.md`, with source URLs.
- [ ] **Step 6: Write `CONVENTIONS.md`.** It covers:
  - item format (link to `ITEM-FORMAT.md`)
  - VERIFY tag placement: same line, OpenStax citation
  - arithmetic written as `A x B = C` / `A / B = C`, with `->` for rounding
  - rationale shape: why the key is right, then one line per wrong option
  - adult, plain tone: no superhero analogies, no "akin" habit
  - original passages only (never excerpted from copyrighted text)
  - the claim bans
  - the US spelling list
  - the figure credit rule
- [ ] **Step 7 (REVIEW STOP):** `task02-review.md`.

### Task 3: Front matter and Chapter 1 "Exam decoded"

**Files:** `manuscript/00-front-matter.md`, `manuscript/01-exam-decoded.md`

- [ ] **Step 1:** Front matter:
  - title and copyright page with the verbatim trademark line
  - "no QR codes — everything is printed here"
  - how to use this book
  - three study plans (6-week, 2-week, weekend), which reference only chapters that will exist
- [ ] **Step 2:** Chapter 1:
  - the section table from `EXAM-FACTS.md`
  - timing strategy
  - how to use the on-screen calculator
  - scoring: percentile and Academic Preparedness Level; "your program sets the cutoff"
  - delivery options and retakes, written as "as of 2026 — confirm on atitesting.com"
- [ ] **Step 3:** Build with `python3 generate_book.py --html --pdf`, render pages 1–8, and look at them.
- [ ] **Step 4 (REVIEW STOP):** An independent review checks every fact against `EXAM-FACTS.md` and the claim bans. Notes go to `task03-review.md`.

### Task 4: Chapter 2 Reading (105 items)

**Files:** `manuscript/02-reading.md`

- [ ] **Step 1:** Teaching sections for each sub-domain, then 105 items split KID 40 / C&S 25 / IKI 40, all on ORIGINAL passages. Include label-reading and chart items, which appear on TEAS reading. Tag each item `<!-- TAG: reading-kid|reading-cs|reading-iki -->`.
- [ ] **Step 2:** Run the checks:
  - `python3 qa/measure.py manuscript/02-reading.md`. Expected: `stems=105`, all gates PASS.
  - Count tags per sub-domain: `grep -o 'TAG: reading-[a-z]*' manuscript/02-reading.md | sort | uniq -c`. Expected: 40 / 25 / 40.
- [ ] **Step 3:** Originality check: an n-gram self-scan confirming no passage reproduces known published text (reviewer spot-check).
- [ ] **Step 4 (REVIEW STOP):** `task04-review.md`.

### Task 5: Chapter 3 Math (110 items)

**Files:** `manuscript/03-math.md`

- [ ] **Step 1:** Teaching sections and 110 items: Numbers & Algebra 58, Measurement & Data 52. Cover:
  - fractions, decimals and percent
  - ratio and proportion
  - algebraic equations and word problems
  - unit conversions: metric ↔ US customary, and dosage-style proportions
  - geometry: perimeter, area, volume
  - reading charts and graphs
  - statistics: mean, median, mode, range

  Every worked step is written in a `calc_check`-parsable form. Tag each item `<!-- TAG: math-na|math-md -->`.
- [ ] **Step 2:** Run `python3 qa/calc_check.py manuscript/03-math.md`. Expected: `checked >= 150`, 0 mismatches. Run `python3 qa/measure.py manuscript/03-math.md`. Ascending ladders are exempt from permutation; document any exemption.
- [ ] **Step 3:** A blind re-solve. A fresh agent receives the stems and options only, never the keys, answers all 110, and writes `.superpowers/sdd/math-resolve.tsv` with columns `Q	letter`. Then diff:

  ```bash
  diff <(grep -oP '^\*\*Answer: \K[A-D]' manuscript/03-math.md) <(cut -f2 .superpowers/sdd/math-resolve.tsv)
  ```

  Expected: no output. Resolve each disagreement by recomputing it; never by majority.
- [ ] **Step 4 (REVIEW STOP):** `task05-review.md`.

### Task 6: Figures (about 25 Servier Medical Art and about 8 original SVGs)

**Files:** `figures/*`, `figures/SOURCES.md`

- [ ] **Step 1:** *(amended 2026-09-28: OpenStax figures are CC BY-NC-SA — see EXAM-FACTS.md)* Download the Servier Medical Art (`smart.servier.com`, CC BY 4.0) figures needed for Chapters 4–5. Candidates:
  - heart chambers and blood flow; lungs and alveoli; digestive tract; nephron
  - neuron; brain regions; skeletal overview; muscle types
  - endocrine glands; immune organs; skin layers
  - cell organelles; mitosis and meiosis; DNA structure and replication; protein synthesis; Punnett square example

  Use the highest resolution available. For each, record the file, book (`Servier Medical Art`), figure number, URL, licence (`CC BY 4.0`) and "modified: yes/no" in `SOURCES.md`.
- [ ] **Step 2:** Original SVGs, created in code:
  - a sample bar graph and line graph
  - a scatter plot with a trend line
  - a pH scale
  - an atom and electron-shell diagram
  - a periodic-table excerpt (first 20 elements, facts only)
  - a chemical equation-balancing layout
  - a unit-conversion ladder

  Each has a credit line "original illustration by the author".
- [ ] **Step 3:** Legibility. Place every figure at its intended size in a test page and render it at 300 dpi on 8.5×11. Measure the smallest label height; it must be ≥ 7pt equivalent (≥ 29 px at 300 dpi). Crop or enlarge any figure that fails. Record the results table in `task06-review.md`.
- [ ] **Step 4:** Confirm no image is AI-generated. Every file must trace to a Servier Medical Art URL, or to the SVG source in `figures/src/`.
- [ ] **Step 5 (REVIEW STOP).**

### Task 7: Chapter 4 Science A — Human Anatomy & Physiology (85 items)

**Files:** `manuscript/04-science-anatomy.md`

- [ ] **Step 1:** *(amended 2026-09-28: figures are Servier Medical Art / original SVG, not OpenStax — see EXAM-FACTS.md)* Organise by body system: cardiovascular, respiratory, digestive, nervous, musculoskeletal, endocrine, immune/lymphatic, urinary, reproductive, integumentary. Embed the Task 6 Servier/original-SVG figures with credit lines. There are 85 items. Every factual claim still carries `[VERIFY: OpenStax A&P 2e <chapter.section>]` (OpenStax text remains a valid fact-check reference; only its figures and its wording are off-limits). Tag each item `<!-- TAG: sci-ap -->`.
- [ ] **Step 2:** Run the gates:

  ```bash
  python3 qa/measure.py manuscript/04-science-anatomy.md
  python3 qa/fig_credit_check.py manuscript/04-science-anatomy.md
  ```

  Expected: `stems=85`, PASS, 0 findings.
- [ ] **Step 3 (REVIEW STOP):** Review for scientific accuracy against the cited OpenStax sections. Spot-check at least 30 claims. Notes go to `task07-review.md`.

### Task 8: Chapter 5 Science B — Biology, Chemistry, Scientific Reasoning (85 items)

**Files:** `manuscript/05-science-bio-chem.md`

- [ ] **Step 1:** Items split Biology 30, Chemistry 27, Scientific Reasoning 28. Tag each `sci-bio|sci-chem|sci-sr`. Carry VERIFY tags citing OpenStax Biology 2e / Chemistry 2e. Scientific Reasoning uses original experiment scenarios covering variables, controls, hypotheses and reading data.
- [ ] **Step 2:** Run `measure.py` and `fig_credit_check.py` (expected PASS). Run `calc_check.py` for the chemistry arithmetic (0 mismatches).
- [ ] **Step 3 (REVIEW STOP):** `task08-review.md`.

### Task 9: Chapter 6 English (95 items) and Chapter 7 Mixed Review (20 items)

**Files:** `manuscript/06-english.md`, `manuscript/07-mixed-review.md`

- [ ] **Step 1:** Chapter 6 splits Conventions 35, Knowledge of Language 32, Vocabulary 28. Vocabulary includes medical prefixes, suffixes and roots, plus context clues. Tag each item `eng-conv|eng-kol|eng-vocab`.
- [ ] **Step 2:** Chapter 7 has 20 items drawn from all four sections (5 each), reusing no stem from Chapters 2–6.
- [ ] **Step 3:** Run `bash qa/run_all.sh`. Expected: these files pass, and `intra_overlap` reports 0 cross-file duplicates.
- [ ] **Step 4 (REVIEW STOP):** `task09-review.md`.

### Task 10: Practice Test 1 (150 items)

**Files:** `manuscript/08-practice-test-1.md`

- [ ] **Step 1:** Four timed sections in exam order:
  - Reading 39 (KID 15 / C&S 9 / IKI 15)
  - Math 34 (NA 18 / MD 16)
  - Science 44 (A&P 18 / Bio 9 / Chem 8 / SR 9)
  - English 33 (Conv 12 / KoL 11 / Vocab 10)

  Each section header gives its time limit. The answer key and rationales sit at the end, followed by a scoring guide ("percent correct by section; your program sets its own cutoff").
- [ ] **Step 2:** Count the tags:

  ```bash
  grep -o 'TAG: [a-z-]*' manuscript/08-practice-test-1.md | sort | uniq -c
  ```

  Expected: every sub-domain count exactly as in Step 1.
- [ ] **Step 3:** Blind re-solve of the 34 math and 8 chemistry items, as in Task 5 Step 3. Expected: 0 disagreements.
- [ ] **Step 4:** Run `bash qa/run_all.sh` and `python3 qa/intra_overlap.py manuscript`. Expected: 0 stems shared with any chapter.
- [ ] **Step 5 (REVIEW STOP):** `task10-review.md`.

### Task 11: Practice Test 2 (150 items)

**Files:** `manuscript/09-practice-test-2.md`

- [ ] **Step 1:** Same structure and exact sub-domain counts as Task 10 Step 1:
  - Reading 39 (15 / 9 / 15)
  - Math 34 (18 / 16)
  - Science 44 (18 / 9 / 8 / 9)
  - English 33 (12 / 11 / 10)

  All stems are new.
- [ ] **Step 2:** The same tag count, blind re-solve and overlap checks as Task 10 Steps 2–4. Overlap also runs against Practice Test 1. Expected: exact counts, 0 disagreements, 0 shared stems.
- [ ] **Step 3 (REVIEW STOP):** `task11-review.md`.

### Task 12: Back matter and OpenStax verification pass

**Files:** `manuscript/99-back-matter.md`, `SME-PUNCHLIST.md`

- [ ] **Step 1:** *(amended 2026-09-28: figures are Servier Medical Art / original SVG, not OpenStax — see EXAM-FACTS.md)* Back matter:
  - formula sheet (math and science basics)
  - an original prefix/root glossary of about 80 terms
  - a figure-credits page generated from `figures/SOURCES.md`, carrying Servier Medical Art's required verbatim attribution sentence ("Image(s) provided by Servier Medical Art (https://smart.servier.com), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).") for every Servier-sourced figure
  - an "about the author" note for Leah Brennan, with no false credentials
- [ ] **Step 2:** Extract every VERIFY tag into `SME-PUNCHLIST.md`:

  ```bash
  grep -n -o '\[VERIFY[^]]*\]' manuscript/*.md
  ```

  Each row records the claim and the OpenStax location.
- [ ] **Step 3:** Verify each row against the OpenStax web text. OpenStax is open-licensed, so reading and saving notes is allowed. Mark `Cleared=Y` with the section URL, or `N` with the correction. Fix the manuscript for every N and re-run the gates.
- [ ] **Step 4:** Run `grep -c '| N |' SME-PUNCHLIST.md`. Expected: `0`.
- [ ] **Step 5 (REVIEW STOP):** `task12-review.md`.

### Task 13: Final QA, publish edition, build, print-cost gate

- [ ] **Step 1:** `bash qa/run_all.sh` prints `ALL GATES PASS`, and `python3 -m pytest qa/tests -q` passes.
- [ ] **Step 2:** Run `python3 strip_verify.py`. `grep -rc VERIFY manuscript-publish/` summed must be 0. `strip_verify` exits 0, confirming the keys are byte-identical.
- [ ] **Step 3:** Recount the items:

  ```bash
  grep -c '^\*\*Q[0-9]\+\.\*\*' manuscript-publish/*.md | awk -F: '{s+=$2} END{print s}'
  ```

  Expected: `800`.
- [ ] **Step 4:** Build:

  ```bash
  MANUSCRIPT_DIR_OVERRIDE=manuscript-publish python3 generate_book.py --html --pdf --docx
  ```

- [ ] **Step 5:** US spelling check:

  ```bash
  pdftotext output/TEAS7-KDP.pdf - | grep -ciE 'colour|licence|centre|behaviour|programme|haemo|oesoph'
  ```

  Expected: `0`.
- [ ] **Step 6:** Print-cost gate. Get the page count from `pdfinfo`. Enter 8.5×11, standard colour, white paper and that page count in KDP's printing-cost calculator (Playwright, kdp.amazon.com printing-cost calculator page) and record the print cost. The royalty is 0.6 × 39.99 − print cost. **If the royalty is under $12.00, STOP** and report the trimming options.
- [ ] **Step 7:** Run `/fix_docx_toc.py` on the DOCX and confirm there is more than 0 TOC links. Render 12 random PDF pages and check them visually: colour, figures, layout, no leaked notes.
- [ ] **Step 8 (REVIEW STOP):** `task13-review.md`.

### Task 14: Cover and KDP listing

**Files:** `cover/front-art.png`, `cover/front-art-SOURCE.txt`, `compose_cover.py` (config only), `KDP-LISTING.md`

- [ ] **Step 1:** Find three text-free, brand-free Pexels or Unsplash photos (nursing student studying, stethoscope and books, scrubs) with the long edge ≥ 3000px. Record IDs and licences.
- [ ] **Step 2:** Build three cover directions and show them to the user side by side at thumbnail size. The user picks one.
- [ ] **Step 3:**
  - Set PAGE_COUNT to the Task 13 value.
  - Set the spine for colour white paper as KDP specifies for that page count, taken from KDP's cover calculator.
  - Replace every PLACEHOLDER with verified copy: counts that match the build, and the trademark line on the back.
  - Run `python3 compose_cover.py`.
- [ ] **Step 4:** Measure the rendered pixels:
  - spine text ≥ 0.375in from the trimmed edges
  - no text in the barcode corner and no white box
  - wrap size matches KDP's template
- [ ] **Step 5:** Write `KDP-LISTING.md`:
  - title and subtitle (count = 800)
  - plain-text description, with no `<…>` and no claims beyond the build
  - 7 keywords and 3 categories
  - $39.99 / $12.99, KDP Select, Expanded Distribution
  - a reminder to answer the AI questionnaire fresh
- [ ] **Step 6 (REVIEW STOP):** The user reviews, commits and uploads.

---

## Self-Review

- **Spec coverage:**

  | Spec section | Covered by |
  |---|---|
  | §2 facts | Task 2 Gate 0, Task 3 |
  | §3 claims | Global Constraints, Tasks 3 and 14 |
  | §4 accuracy | Tasks 5, 10, 11 (re-solve); Task 12 (punch list); measure gates |
  | §5 chapters and counts | Tasks 4–11 (sum checked in Task 13) |
  | §6 figures | Tasks 2 (gate), 6, 7 |
  | §7 format and price | Tasks 1 and 13 |
  | §8 tooling | Task 1 |
  | §9 cover | Task 14 |
  | §12 Gate 0 | Task 2 |

- **Counts:**
  - 105 + 110 + 85 + 85 + 95 + 20 + 150 + 150 = 800 ✓
  - Test sections: 39 + 34 + 44 + 33 = 150 ✓
- **Names:** `fig_credit_check.py` is used identically in Tasks 2, 7, 8 and `run_all.sh`. The slug `TEAS7` is consistent throughout.
