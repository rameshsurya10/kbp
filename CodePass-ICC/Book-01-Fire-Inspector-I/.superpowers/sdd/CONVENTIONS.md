# CodePass Book 1 — Shared Drafting Conventions (READ FIRST, every chapter)

**ICC Fire Inspector I** exam study guide (Exam 66, 2024 edition), CodePass Series
Book 1. Pen name **Marcus Vance**. Trim 6x9. Grade 8-10 technical, written for an
adult open-book exam candidate (fire-service and code-enforcement backgrounds vary
widely — do not assume prior fire-code fluency).

Working dir: `/home/development1/Desktop/kbp/CodePass-ICC/Book-01-Fire-Inspector-I/`

Official reference (canonical facts, confirmed 2026-08-10 — treat as authoritative
until the Gate 0 re-check runs): `.superpowers/sdd/EXAM66-BOK-2024.txt`.

This is a NEW series (no prior CodePass book to match house style against). Where
this document is silent, the closest precedent is the PressurePass API series
(`PressurePass-API/Book-03-Tanks/.superpowers/sdd/PP653-DRAFTING-CONVENTIONS.md`),
which this file adapts for an open-book fire-code exam instead of a closed/open-book
API inspection exam. Toolchain (`generate_book.py`, `compose_cover.py`,
`strip_verify.py`, `kdp_style.css`) is cloned verbatim from that series — see Task 1.

## What the ICC Exam 66 is (get right in every chapter)

- Certification for entry-level FIRE INSPECTORS: code compliance inspection of
  existing buildings/occupancies for fire and life-safety hazards. Exam = 60 MCQs,
  **2-hour limit, fully OPEN BOOK**. On-demand, year-round — NO fixed testing
  windows (PRONTO remote proctoring 24/7 or Pearson VUE by appointment; exam access
  valid 1 year from purchase). Min age 18, no experience required. Passing score
  `[VERIFY]` — never assert a number; direct candidates to iccsafe.org.
- **Target edition: 2024.** Permitted references in the exam room = **2024 IFC +
  2024 IBC + IFSTA "Fire Inspection and Code Enforcement," 8th edition.** The
  2021-edition exam uses only 2021 IFC+IBC (no IFSTA) — NOT our target, never cite
  a 2021-edition section as current. I-Code cycle: 2021 -> 2024 -> 2027 (no 2026
  edition exists).
- Full domain/sub-topic weight table + target MCQ allocation lives in
  `EXAM66-BOK-2024.txt` — read it alongside this file, do not duplicate/drift from
  it. Summary for quick reference while drafting:
  - 01 General Inspection Administration — 18% (~123 MCQ)
  - 02 General Provisions for Fire Safety — 47% (~322 MCQ)
  - 03 Occupancies — 17% (~116 MCQ)
  - 04 Regulated Materials and Processes — 17% (~116 MCQ)
  - Domain weights sum to 99% (ICC's published rounding, not an error — see
    `EXAM66-BOK-2024.txt` Section 3). MCQ allocation sums to 677 of the 685 target
    for the same rounding reason — later tasks distribute the ~8-question residual;
    Task 14's final count is the number that must land on exactly 685.
- This is the OPEN-BOOK skill exam in the CodePass model: the book's core value
  proposition is teaching candidates to navigate the IFC/IBC/IFSTA fast under time
  pressure, not to memorize code text (which candidates have in front of them).
  Every teaching section, drill, and sim should reinforce "here is WHERE this lives
  and HOW to find it fast," not "here is what the code says verbatim."
- Book architecture (5 parts, series-parity structure — 745 items total: 685 MCQ +
  60 flashcards):
  1. **Part 1 — The Exam Decoded.** Exam-66 facts, open-book strategy (tabbing/
     indexing the three references, time-per-question math for 60Q/120min,
     elimination tactics), study plan.
  2. **Part 2 — Core Knowledge by Code Location.** The four domains taught in
     original words with pointers to where each concept lives in the 2024
     IFC/IBC/IFSTA. Chapter allocation follows the domain weights above.
  3. **Part 3 — Code Navigation Maps (flagship).** Timed "find-the-section" drills
     across all three references — the tested skill and the anti-AI-dump
     differentiator.
  4. **Part 4 — Practice Questions by domain.** ~685 original MCQs woven through
     Part 2's chapters + dedicated mixed reviews; answer keys give the lookup path,
     never copied text.
  5. **Part 5 — 2 Simulated Exams (60Q each) + 60 Rapid-Fire Flashcards.** Full
     timed open-book sims, fully worked; flashcards for fast section-location
     recall.

## COPYRIGHT HARD RULE (account posture — never violate)

- Reproduce NO text/tables/figures from the 2024 IFC, 2024 IBC, or IFSTA "Fire
  Inspection and Code Enforcement" 8th edition — not a sentence, not a close
  paraphrase, not a table row (not even one row of an occupant-load-factor table,
  a fire-flow-duration table, or a construction-type rating table).
- Teach by LOCATION + TOPIC + original explanation. Red-flag words/patterns that
  signal a slip into code prose: "shall be", "shall not", "is permitted to", long
  quoted strings, or any sentence that could be checked word-for-word against the
  code and match.
- Formulas and methods taught by this book (occupant-load calculation, fire-flow
  evaluation, egress-capacity math) are facts/ideas — teach them in ORIGINAL words
  with original worked examples on INVENTED values. Never copy a code-stated
  formula's surrounding prose verbatim, and never cite a real code table value
  (occupant-load factor, fire-flow duration, egress width) as fact — invent
  plausible values for every drill and calc.
- Three sources of truth for numbers used in this book:
  1. Real exam/code claims (a fact about the exam itself, or a section LOCATION)
     -> inline `[VERIFY]` + a row in `SME-PUNCHLIST.md` (or
     `SME-PUNCHLIST-LOCATIONS.md` for location claims).
  2. Drills on the invented **"CodePass Practice Building File"**
     (`manuscript/19-practice-building-file.md`) use its end-of-file VALUES-INDEX
     as the single source of truth; tag results "(Practice Building File)". No
     `[VERIFY]` needed, but every referenced value must exist in the index.
  3. Standalone calc drills that don't reference the Practice Building File use
     their own invented, internally-consistent stem values — no `[VERIFY]` needed,
     but the drill must state every input it needs.
- Bare section/chapter numbers and the official titles of the three reference
  documents are permitted LOCATION facts (e.g., "2024 IFC Chapter 10," "IFSTA
  Fire Inspection and Code Enforcement, 8th ed.") — these are not reproduced
  content, they are navigation metadata, which is exactly what this book teaches.
- Front matter carries ICC + IFSTA non-affiliation and no-reproduction
  disclaimers.
- COPYRIGHT SELF-CHECK before reporting any drafting task done: 5- and 6-gram scan
  of new prose against any available 2024 IFC/IBC/IFSTA text. Any shared run of
  5+/6+ words with real code text = a leak — reword to original before reporting
  complete.

## Markdown conventions the build depends on

- Each chapter opens with `<!-- drafting-notes ... -->` (stripped at build); note
  what is `[VERIFY]` in that chapter for the reviewer.
- Page breaks: a line containing exactly `\newpage`. Headings `# Chapter N ·
  Title`, then `## N.1 Subsection`.
- Teaching-beat template (every core-knowledge subsection, Part 2):
  `**what it is.**` / `**where it lives.**` / `**on the test.**` / `**memory
  hook.**`
  - `**what it is.**` — original-words explanation of the concept.
  - `**where it lives.**` — the LOCATION: which of the 2024 IFC / 2024 IBC /
    IFSTA 8th ed. covers it, by chapter/section number (bare numbers only, no
    reproduced heading text or table content).
  - `**on the test.**` — how this shows up in an Exam-66 question (scenario
    pattern, common trap).
  - `**memory hook.**` — a short mnemonic or original analogy for fast recall
    under open-book time pressure.
- MCQ format (drills, mixed reviews, sims): `**Qn.** stem`, then four options
  `A. ` – `D. ` (never "all of the above" / "none of the above"), then a
  `### Answer key` block with one line per item:
  `**Qn: C** rationale that gives the LOOKUP PATH (e.g., "2024 IFC Ch. 10 →
  egress capacity"), never reproduced text.`
  - CALCULATION items (occupant load, egress capacity, fire flow): the answer-key
    line shows the FULL worked solution — formula (in original words) →
    substitution of the stem's invented values → result. Recompute every number
    before reporting a drafting task done; a wrong worked answer is a book-killer.
- Navigation-drill format (Part 3 flagship + open-book portion of the sims): a
  scenario, then the keyed answer = LOCATION (which document + chapter/section) +
  a one-line lookup path + a one-line reasoning for why that's where it lives.
  Never reproduce the section's actual text — the drill teaches the PATH to the
  answer, not the answer's content.
- Rapid-fire flashcard format (Part 5): `**n. Question?**` then the answer line
  directly below it (no options, no answer-key section — flashcards are
  self-contained).
- Item-count regexes (used by every count/QA check from Task 4 onward):
  - MCQ stems ONLY: `^\*\*Q[0-9]+\.` (a looser pattern double-counts answer-key
    lines, which also start `**Qn:`).
  - Flashcards: `^\*\*[0-9]+\.\s`
  - Practice-Building-File headings (`manuscript/19-practice-building-file.md`)
    must NOT match either regex — phrase them so they don't start with `**Q<n>.`
    or `**<n>. ` (e.g., use a plain `###` heading or a label like "Building A —
    Occupant Load Data" instead of a bare leading number).

## [VERIFY] DISCIPLINE (two rules)

1. Tag every real exam/code claim `[VERIFY]`: exam facts (count, timing, open-book
   policy, scheduling/windows, min age, passing score), code/reference-document
   LOCATIONS (highest risk — tag every one), domain weights/sub-topic list,
   reference editions (2024 IFC/IBC, IFSTA 8th), and any other fact sourced from
   `EXAM66-BOK-2024.txt` or outside research.
2. NEVER put `[VERIFY]` on a deliberately-wrong distractor option (A/B/C/D lines
   other than the key), or on Practice-Building-File invented values. Tags sit on
   the KEYED option's answer-key line ONLY — a `[VERIFY]` tag on a distractor is
   an ANSWER LEAK (it tells the reader which option is real vs. invented). Keep
   tags keyed-only; they are stripped for publish via `strip_verify.py`.

## ANSWER-KEY QUALITY + GAMEABILITY (enforced in review — bake in from the first
chapter)

- Each keyed answer genuinely correct; the other three genuinely wrong; no
  two-defensible items. Recompute every keyed calculation number before reporting
  a task done.
- Letter balance ~25% each A/B/C/D (including D); no same-letter run >2; no
  repeated 4-letter window at ANY positions across a file.
- **Length tell:** keyed option is the strictly-longest option in ≤35% of items —
  measure with a **>10%-margin** metric (character/word length beats the next
  option by more than 10%; strict unique-max is noisy on near-ties). Target ~25%.
  Also report mean keyed-option length vs. mean distractor length.
- **Formatting symmetry:** all four option lines formatted identically for a given
  item — no em-dash, parenthetical, or qualifying clause that appears only on the
  keyed option (per-item asymmetry is the real gameability tell, not raw length).
  "Why the others are wrong" belongs in the answer-key rationale line, not baked
  into an option's own formatting.
- **Absolutes** (always / never / only / entirely / exclusively): measure as RATES
  (1 key vs. 3 distractors containing an absolute is NOT proof of bias — raw 1:3
  is parity given the option split). Keep the rate low and roughly equal across
  keyed vs. distractor options. Distractors should be wrong on SUBSTANCE (a real
  fire-code misconception), not merely wrong because they used an absolute word.
- Report ALL of the above numbers (per file) before declaring a drafting task
  done. They will be independently re-measured by the reviewer/controller, not
  trusted from implementer self-report alone.

## SME-PUNCHLIST workflow

Every `[VERIFY]` claim -> a row in `SME-PUNCHLIST.md` (Cleared = No by default).
Location claims specifically (Part 3 navigation drills, open-book portion of the
sims) -> itemized in `SME-PUNCHLIST-LOCATIONS.md` if the count exceeds roughly 30
rows (PressurePass Book 2/3 pattern). Clearance = a fire-inspection SME review, or
a documented-evidence pass against `EXAM66-BOK-2024.txt` + the 2024 IFC/IBC +
IFSTA 8th ed. + public fire-inspection literature (the method that cleared the
PressurePass API books). Do NOT publish until every row is Cleared = Yes AND
`strip_verify.py` has run against the final manuscript. No agent runs git or
publish/upload commands — the user commits and uploads manually.
