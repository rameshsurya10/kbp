# CodePass Book 2 — Shared Drafting Conventions (READ FIRST, every chapter)

**ICC Fire Inspector II** exam study guide (Exam 67, 2024 edition), CodePass Series
Book 2. Pen name **Marcus Vance**. Trim 6x9. Price $39.99 PB / $10.99 Kindle. Grade
8-10 technical, written for an adult open-book exam candidate who already holds
Fire Inspector I certification (Exam 67's prerequisite) — assume the reader knows
Book 1's material but do not require they own Book 1.

Working dir: `/home/development1/Desktop/kbp/CodePass-ICC/Book-02-Fire-Inspector-II/`

Official reference (canonical facts, confirmed 2026-08-25 — treat as authoritative
until the Gate 0 re-check runs): `.superpowers/sdd/EXAM67-BOK-2024.txt`.

Second book in the CodePass ICC series — Book 1 (Fire Inspector I, Exam 66) is the
house-style precedent: `CodePass-ICC/Book-01-Fire-Inspector-I/.superpowers/sdd/`.
Toolchain (`generate_book.py`, `compose_cover.py`, `strip_verify.py`,
`kdp_style.css`) is the same as Book 1 — do not modify it without cause. Do NOT run
`format_cover.py`.

## What the ICC Exam 67 is (get right in every chapter)

- Certification for **Fire Inspector II** (prerequisite: Fire Inspector I
  certification). Building on Fire Inspector I, this level adds plan-review
  comparison, acceptance-testing witness duties, and more complex multi-hazard
  scenarios. Exam = **50 MCQs, 2-hour limit, fully OPEN BOOK**, available via
  PRONTO (in-person or online remote proctoring). Passing score `[VERIFY]` —
  never assert a number; direct candidates to iccsafe.org.
- **Target edition: 2024.** Permitted references in the exam room = **2024 IFC +
  2024 IBC + IFSTA "Fire Inspection and Code Enforcement," 9th edition.**
  Exam 66 and Exam 67 BOTH list the **9th** edition — an earlier note here
  claiming Exam 66 uses the 8th was wrong and has been corrected. Verified
  against ICC's exam-catalog data endpoint for all four Fire Inspector records
  (both exams x both code years); see `EXAM67-BOK-2024.txt` Section 2. Get the edition number right everywhere: front matter,
  every chapter's reference callouts, marketing copy, KDP listing. The 2021-edition
  exam uses 2021 IFC + 2021 IBC (same IFSTA 9th ed.) — NOT our target, never cite
  a 2021-edition IFC/IBC section as current. I-Code cycle: 2021 -> 2024 -> 2027
  (no 2026 edition exists).
- **CodePass Book 2 itself is NOT a permitted in-room reference.** ICC's Exam
  Catalog states candidates may bring copyrighted bound books including the
  approved references, but "training materials such as presentations, study
  guides, or practice questions are not permitted." State this plainly in the
  front matter / Part 1 "Exam Decoded" chapter — this book teaches navigation
  speed and judgment before the exam; it does not go into the exam room.
- Full domain/sub-topic weight table + target MCQ allocation lives in
  `EXAM67-BOK-2024.txt` — read it alongside this file, do not duplicate/drift from
  it. Summary for quick reference while drafting:
  - 01 General Inspection Administration — 20% (70 domain MCQ)
  - 02 General Provisions for Fire Safety — 36% (126 domain MCQ)
  - 03 Occupancies — 22% (77 domain MCQ)
  - 04 Regulated Materials and Processes — 22% (77 domain MCQ)
  - Domain weights sum to a clean 100% (no rounding artifact, unlike Book 1's
    99%). The 350-question domain-practice allocation divides EXACTLY by these
    percentages (70/126/77/77 = 350) — there is no residual to distribute. Each
    50-question simulated exam also splits exactly (10/18/11/11 = 50). Hold
    these exact counts; do not let later drafting tasks drift off them.
  - Item total: 450 MCQ (350 domain practice + 2 x 50-question sims) + 60
    rapid-fire flashcards = **510 items**.
- This is the OPEN-BOOK skill exam in the CodePass model: the book's core value
  proposition is teaching candidates to navigate the IFC/IBC/IFSTA fast under time
  pressure, not to memorize code text (which candidates have in front of them).
  Every teaching section, drill, and sim should reinforce "here is WHERE this
  lives and HOW to find it fast," not "here is what the code says verbatim."
- **DUPLICATE-CONTENT constraint (equally account-ending as copyright — read
  this twice):** Exam 67 shares 22 of its 26 sub-topics with Exam 66. This means
  a naive draft risks recycling Book 1's scenarios almost verbatim. Every
  practice item in THIS book MUST be an original judgment call on an invented
  scenario containing a defect — no item may be answerable by lookup alone, and
  no item may be a light reskin of a Book 1 item. **If the 450-item target and
  the scenario rule ever conflict, CUT ITEMS. Never relax the scenario rule to
  hit a count.**
- Suggested book architecture (5 parts, series-parity structure with Book 1 —
  510 items total: 450 MCQ + 60 flashcards):
  1. **Part 1 — The Exam Decoded.** Exam-67 facts, prerequisite reminder,
     open-book strategy (tabbing/indexing the three references — note the IFSTA
     9th-ed. difference from Book 1 if the reader owns both books), time-per-
     question math for 50Q/120min, elimination tactics, study plan.
  2. **Part 2 — Core Knowledge by Code Location.** The four domains taught in
     original words with pointers to where each concept lives in the 2024
     IFC/IBC/IFSTA 9th ed. Chapter allocation follows the domain weights above.
     Content here should visibly build on (not repeat) Fire Inspector I depth —
     acceptance-testing witness duties, plan-vs-installed comparisons, and
     complex multi-factor life-safety judgment calls are the Level II delta.
  3. **Part 3 — Code Navigation Maps (flagship).** Timed "find-the-section"
     drills across all three references — the tested skill and the anti-AI-dump
     differentiator.
  4. **Part 4 — Practice Questions by domain.** 350 original MCQs woven through
     Part 2's chapters + dedicated mixed reviews; answer keys give the lookup
     path, never copied text.
  5. **Part 5 — 2 Simulated Exams (50Q each) + 60 Rapid-Fire Flashcards.** Full
     timed open-book sims, fully worked; flashcards for fast section-location
     recall.

## COPYRIGHT HARD RULE (account posture — never violate)

- Reproduce NO text/tables/figures from the 2024 IFC, 2024 IBC, or IFSTA "Fire
  Inspection and Code Enforcement" 9th edition — not a sentence, not a close
  paraphrase, not a table row (not even one row of an occupant-load-factor
  table, a fire-flow-duration table, or a construction-type rating table).
- **The Exam 67 content outline PDF is ITSELF ICC's copyrighted text.** Its
  domain names, sub-topic names, and percentages are FACTS — safe to state
  directly, exactly as recorded in `EXAM67-BOK-2024.txt` Section 3. Its longer
  descriptive job-task sentences (also recorded there, for context only) are
  ICC's original prose — read them to understand WHAT to teach, then explain it
  in fully original words. Never quote or closely paraphrase an outline
  sentence into the manuscript.
- Teach by LOCATION + TOPIC + original explanation. Red-flag words/patterns that
  signal a slip into code prose: "shall be", "shall not", "is permitted to", long
  quoted strings, or any sentence that could be checked word-for-word against the
  code and match.
- Formulas and methods taught by this book (occupant-load calculation, fire-flow
  evaluation, egress-capacity math, plan-vs-installed comparison checks) are
  facts/ideas — teach them in ORIGINAL words with original worked examples on
  INVENTED values. Never copy a code-stated formula's surrounding prose
  verbatim, and never cite a real code table value (occupant-load factor,
  fire-flow duration, egress width) as fact — invent plausible values for every
  drill and calc.
- Three sources of truth for numbers used in this book:
  1. Real exam/code claims (a fact about the exam itself, or a section LOCATION)
     -> inline `[VERIFY]` + a row in `SME-PUNCHLIST.md` (or
     `SME-PUNCHLIST-LOCATIONS.md` for location claims, if that file's row count
     grows past ~30, matching the PressurePass/Book-1 pattern).
  2. Drills on an invented **"CodePass Practice Building File"** (Book 1
     pattern — reuse or extend the concept, `manuscript/19-practice-building-
     file.md`) use its end-of-file VALUES-INDEX as the single source of truth;
     tag results "(Practice Building File)". No `[VERIFY]` needed, but every
     referenced value must exist in the index. Building an original Level-II
     file (or extending an inspired-but-not-copied variant) is preferred over
     reusing Book 1's exact building data verbatim, to keep the two books'
     drills independent.
  3. Standalone calc drills that don't reference the Practice Building File use
     their own invented, internally-consistent stem values — no `[VERIFY]`
     needed, but the drill must state every input it needs.
- Bare section/chapter numbers and the official titles of the three reference
  documents are permitted LOCATION facts (e.g., "2024 IFC Chapter 10," "IFSTA
  Fire Inspection and Code Enforcement, 9th ed." — mind the edition number) —
  these are not reproduced content, they are navigation metadata, which is
  exactly what this book teaches.
- Front matter carries ICC + IFSTA non-affiliation and no-reproduction
  disclaimers, PLUS an explicit statement that this book is a study aid and is
  NOT itself a permitted in-room reference for Exam 67 (see EXAM67-BOK-2024.txt
  Section 2, the ICC Exam Catalog COMMENT).
- COPYRIGHT SELF-CHECK before reporting any drafting task done: 5- and 6-gram scan
  of new prose against any available 2024 IFC/IBC/IFSTA 9th-ed. text. Any shared
  run of 5+/6+ words with real code text = a leak — reword to original before
  reporting complete.
- **CROSS-BOOK DUPLICATE-CONTENT SELF-CHECK** (specific to this book, given the
  22-of-26 shared sub-topics with Book 1): before reporting a drafting task done,
  spot-check new scenario stems against Book 1's corresponding sub-topic chapter
  for structural or scenario similarity (same invented building, same defect,
  same numbers reskinned). Reword or re-invent if a stem reads as a light
  variation of a Book 1 item.

## Markdown conventions the build depends on (manuscript format is EXACT — the
QA harness parses these; copied verbatim from the brief)

- Each chapter opens with `<!-- drafting-notes ... -->` (stripped at build); note
  what is `[VERIFY]` in that chapter for the reviewer.
- Page breaks: a line containing exactly `\newpage`. Headings `# Chapter N ·
  Title`, then `## N.1 Subsection` (e.g., `## 3.1 Communication (0101)`).
- Teaching-beat template (every core-knowledge subsection, Part 2):
  `**what it is.**` / `**where it lives.**` / `**on the test.**` / `**memory
  hook.**`
  - `**what it is.**` — original-words explanation of the concept.
  - `**where it lives.**` — the LOCATION: which of the 2024 IFC / 2024 IBC /
    IFSTA 9th ed. covers it, by chapter/section number (bare numbers only, no
    reproduced heading text or table content).
  - `**on the test.**` — how this shows up in an Exam-67 question (scenario
    pattern, common trap).
  - `**memory hook.**` — a short mnemonic or original analogy for fast recall
    under open-book time pressure.
- MCQ format (drills, mixed reviews, sims) — exact, the QA harness parses this:
  ```
  **Q1.** <scenario stem>

  A. <option>
  B. <option>
  C. <option>
  D. <option>
  ```
  Never "all of the above" / "none of the above". Answer keys live under a
  `### Answer key` heading in the same file, one line per item:
  ```
  **Q1: C** — <original rationale>; 2024 IFC Ch. NN → <topic> [VERIFY].
  ```
  - CALCULATION items (occupant load, egress capacity, fire flow, plan-vs-
    installed comparisons): the answer-key line shows the FULL worked solution
    — formula (in original words) → substitution of the stem's invented values
    → result. Recompute every number before reporting a drafting task done; a
    wrong worked answer is a book-killer.
- Navigation-drill format (Part 3 flagship + open-book portion of the sims): a
  scenario, then the keyed answer = LOCATION (which document + chapter/section) +
  a one-line lookup path + a one-line reasoning for why that's where it lives.
  Never reproduce the section's actual text — the drill teaches the PATH to the
  answer, not the answer's content.
- Rapid-fire flashcard format (Part 5): `**n. Question?**` then the answer line
  directly below it (no options, no answer-key section — flashcards are
  self-contained).
- Item-count regexes (used by every count/QA check from drafting onward):
  - MCQ stems ONLY: `^\*\*Q[0-9]+\.` (a looser pattern double-counts answer-key
    lines, which also start `**Qn:`).
  - Flashcards: `^\*\*[0-9]+\.\s`
  - Practice-Building-File headings must match **neither** stem regex — phrase
    them so they don't start with `**Q<n>.` or `**<n>. ` (e.g., use a plain
    `###` heading or a label like "Building A — Occupant Load Data" instead of
    a bare leading number).
- **`CHAPTER_ORDER` MUST stay glob-driven:**
  `sorted(p.name for p in MANUSCRIPT_DIR.glob("*.md"))`. Book 1 shipped a
  hand-listed order trimmed to two stubs and silently omitted every domain
  chapter while reporting success. **Never hand-list chapters** in
  `generate_book.py` or any build/QA script for this book.

## [VERIFY] DISCIPLINE (two rules)

1. Tag every real exam/code claim `[VERIFY]`: exam facts (count, timing, open-book
   policy, PRONTO scheduling, prerequisite, passing score), code/reference-document
   LOCATIONS (highest risk — tag every one), domain weights/sub-topic list,
   reference editions (2024 IFC/IBC, IFSTA 9th — the edition number specifically),
   and any other fact sourced from `EXAM67-BOK-2024.txt` or outside research.
2. NEVER put `[VERIFY]` on a deliberately-wrong distractor option (A/B/C/D lines
   other than the key), or on Practice-Building-File invented values, or on any
   invented scenario detail. Tags sit on the **KEYED option's answer-key line
   ONLY** — a `[VERIFY]` tag on a distractor is an ANSWER LEAK (it tells the
   reader which option is real vs. invented). Keep tags keyed-only; they are
   stripped for publish via `strip_verify.py`.

## SCENARIO RULE (the account-safety rule for this book — repeat until it's
automatic)

- Every practice item — domain drill, mixed review, navigation drill, sim
  question — is a **judgment call on an invented scenario containing a defect**.
  The candidate must reason about a specific, invented situation (a building, an
  inspection finding, a storage arrangement, a plan submitted for review) to
  reach the answer. No item may be answerable purely by looking up a definition
  or a bare fact with no scenario reasoning required.
- This rule exists because 22 of Exam 67's 26 sub-topics overlap with Exam 66 —
  without it, this book risks being a thin reskin of Book 1, which is both a
  weak product and a duplicate-content risk to the KDP account.
- **If the 450-item target (350 domain + 100 sim) and the scenario rule ever
  come into conflict — e.g., a sub-topic is running out of genuinely distinct
  scenario ideas before hitting its allocated count — CUT ITEMS.** Under-filling
  a sub-topic's target with strong, original scenario items is always the right
  call over padding it with lookup-only or reskinned items. Report any such cuts
  plainly when a drafting task is done, with the sub-topic and the shortfall.

## ANSWER-KEY QUALITY + GAMEABILITY (enforced in review — bake in from the first
chapter)

- Each keyed answer genuinely correct; the other three genuinely wrong; no
  two-defensible items. Recompute every keyed calculation number before
  reporting a task done.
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
  fire-inspection misconception), not merely wrong because they used an absolute
  word.
- Report ALL of the above numbers (per file) before declaring a drafting task
  done. They will be independently re-measured by the reviewer/controller, not
  trusted from implementer self-report alone.

## SME-PUNCHLIST workflow

Every `[VERIFY]` claim -> a row in `SME-PUNCHLIST.md` (Cleared = No by default).
Location claims specifically (Part 3 navigation drills, open-book portion of the
sims) -> itemized in `SME-PUNCHLIST-LOCATIONS.md` if the count exceeds roughly 30
rows (PressurePass/Book-1 pattern). Clearance = a fire-inspection SME review, or a
documented-evidence pass against `EXAM67-BOK-2024.txt` + the 2024 IFC/IBC + IFSTA
9th ed. + public fire-inspection literature (the method that cleared the
PressurePass API books and Book 1). Do NOT publish until every row is Cleared =
Yes AND `strip_verify.py` has run against the final manuscript. **No agent runs
git or publish/upload commands — the user commits and uploads manually.**
