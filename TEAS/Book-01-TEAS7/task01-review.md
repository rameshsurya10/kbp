# Task 1 review — Scaffold, clone tooling, colour CSS, smoke build

Book: *ATI TEAS 7 Study Guide* (TEAS Book 1), pen name Leah Brennan.
Cloned from `RealEstate-PSI/Book-01-National/` (read-only; nothing there was modified).

## Step 1 — retitle grep (expected 0 hits)

```
$ grep -rniE "real estate|mayfield|realestate|psi|broker" *.py qa/ kdp_style.css
(no output)
$ echo "exit: $?"
exit: 1
```

0 hits, confirmed. (`ITEM-FORMAT.md` is outside this exact command's scope but was
also checked and cleaned separately — see task-1-report.md section 1 for detail on
the two pre-existing false positives found and fixed: `strip_verify.py`'s
"collaps**ing**" containing the substring "psi", and a provenance comment in
`qa/run_all.sh` that named the source book.)

## Step 2 — generate_book.py edits

- `TEACHING_CHAPTER_FILE = re.compile(r"^(0[2-7])-.*\.md$")` — matches 02–07 only;
  00/01/08/09/99 excluded (verified in Step 6 below).
- `BUILD_EXCLUDE: set[str] = set()` — empty, this book has no reserve pool.
- `SMOKE_ORDER = ["00-front-matter.md", "01-exam-decoded.md"]` — both files exist
  in this book (the source's `01-how-the-exam-works.md` did not).
- `compose_cover.py`: `TRIM_W_IN, TRIM_H_IN = 8.5, 11.0` (already correct in the
  clone source — RealEstate-PSI is also 8.5×11 — left unchanged, verified via
  `pdfinfo` in Step 5), `PAGE_COUNT = 320` (placeholder), all `BACK_*` copy and
  `STATS` replaced with `PLACEHOLDER`/`TBD` text; `BACK_DISCLAIMER` carries the
  real, required TEAS®/ATI TEAS® trademark line, not a placeholder.
- `qa/run_all.sh`: the `20-reserve-pool.md` exemption branch and its
  `--no-sequence-gates` flag were removed; every `manuscript/*.md` file now runs
  the same gates.
- EPUB path renamed from the source's hardcoded `-Kindle.epub` to `-eBook.epub`,
  and made opt-in only (`do_epub = args.epub`, never on by default) since this
  book ships no EPUB. DOCX keeps the `-Kindle.docx` name, matching the brief's
  required output list.

## Step 3 — colour CSS contrast check (WCAG, Python)

Script: `wcag_contrast.py` (relative-luminance / contrast-ratio per the WCAG 2.x
formula), full listing and output in task-1-report.md section 3.

| Section | Hex | vs. white | WCAG AA (≥4.5:1) |
|---|---|---|---|
| Reading | `#1f5fa8` | 6.44:1 | PASS |
| Math | `#2e7d32` | 5.13:1 | PASS |
| Science | `#b23a48` | 5.85:1 | PASS |
| English | `#6a4c93` | 6.85:1 | PASS |

All four accent colours pass ≥4.5:1 against white unchanged — no hex adjustment
was needed. Callout light tints (accent mixed 12% into white) were also checked
against `--ink` (#1A1A1A) body text: all four ≥14.5:1.

## Step 5 — build + pdfinfo + rendered page

```
$ python3 generate_book.py --html --pdf
...
✓ HTML:  output/TEAS7.html
✓ PDF:   output/TEAS7-KDP.pdf

$ pdfinfo output/TEAS7-KDP.pdf
Page size:       612 x 792 pts (letter)
Pages:           6
```

`612 x 792 pts` matches the expected 8.5×11 letter trim exactly.

Page 1 (title page) was rendered to `output/page-1.png` and reviewed — it is
plain black ink by design (KDP title pages are conventionally neutral; the
colour system applies to section chapter headings, not the title page). The
actual accent-colour and answers-at-chapter-end paths were exercised on
Chapter 2 (Reading), which lands on PDF page 5 of this 6-page scaffold build
(`output/page-5.png`, reviewed): the "Chapter 2: Reading" h1 and the
`.callout` tip box both render in the Reading blue/tint, and the relocated
"Answers and explanations" section lands on page 6 (`output/page-6.png`,
reviewed) in plain black, as designed. Full detail and reasoning in
task-1-report.md section 5.

## Step 6 — TEACHING_CHAPTER_FILE regex one-liner

```
$ python3 -c "import re,generate_book as g;print([f for f in ['02-reading.md','07-mixed-review.md','08-practice-test-1.md','01-exam-decoded.md','99-back-matter.md'] if re.match(g.TEACHING_CHAPTER_FILE,f)])"
['02-reading.md', '07-mixed-review.md']
```

Matches the brief's expected output exactly.

## Outstanding for later tasks (not this task's scope)

- `EXAM-FACTS.md` was intentionally not created (Task 3's job per the plan).
- Chapters 03–09 and 99 do not exist yet (Task 1 only requires 00/01/02 stubs).
- `compose_cover.py`'s `TITLE_LINES`/`EYEBROW`/`STATS`/back-cover copy are
  retitled and de-branded but still placeholder content, as the brief specifies.
