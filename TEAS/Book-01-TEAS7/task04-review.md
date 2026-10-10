# Task 4 review — Chapter 2 "Reading" (105 items)

**Scope note on this review:** the task's hard rules forbid dispatching any
subagent, so this is a **self-review pass** by the same agent that drafted
the content, not an independent second reader. It is done as rigorously as
an independent check would be — every structural gate was re-measured after
every content change, not trusted from a single pass, and every item's
answer key was checked against the passage it belongs to — but the user
should weigh that against an actual independent human or second-agent pass
before this chapter is treated as fully cleared.

## What was checked

1. **Structural format**, `qa/measure.py manuscript/02-reading.md`: stem
   count, key count, options == ABCD, answer-key letter balance, max run
   length, repeated 4-letter windows, and the "keyed option is longest"
   length-tell rate — re-run after every content edit, not just once.
2. **Sub-domain split and tagging**: every item tagged
   `<!-- TAG: reading-kid|reading-cs|reading-iki -->`, counted with
   `grep -o 'TAG: reading-[a-z]*' manuscript/02-reading.md | sort | uniq -c`
   against the brief's required 40/25/40 split.
3. **Absolute-word balance**, `qa/absolutes.py` (`CONVENTIONS.md` section 11
   / the QA tool map) — not explicitly listed in the brief's four verify
   steps, but part of this book's established per-chapter quality gates, so
   it was run and fixed rather than skipped.
4. **Figure-credit gate**, `qa/fig_credit_check.py` — expected 0 findings,
   since this chapter has no images, only Markdown tables.
5. **Originality**, `CONVENTIONS.md` section 6: every passage, table, and
   scenario (hand-hygiene policy, community garden, loading dock, lighthouse
   keeping, antibiotic instructions, flexible-work policy, an ice-storm
   nursing shift, water-quality testing, a break-room memo, why bread dough
   rises, a bike-lane proposal, an appliance-return policy, a night-shift
   reflection, remote-work/studying/diet paired passages, hospital-visiting-
   hours and vending-machine and bus-route arguments, and four graphics: a
   clinic schedule, a nutrition label, a floor directory, and a children's
   dosing chart) was composed from scratch for this book. None reproduces or
   closely paraphrases a real TEAS passage, a real business's policy, or any
   published source — all names (Riverbend Medical Center, Hartwell
   Distribution, Maple Street Community Garden, Riverside Family Clinic,
   Riverside Medical Center, Hartline Hardware, Trailwood Oat Bar) and all
   data in the tables are invented for this book. Spot-checked by rereading
   every passage against the item types it needed to support, not generated
   from or lightly reworded off any outside text.
6. **Claim bans and tone**, `CONVENTIONS.md` sections 5 and 7: no
   superhero-analogy language, `grep -ci '\bakin\b'` → 0, no claim that an
   item is a real exam question, no ATI endorsement implication, no QR-gated
   content, US spelling throughout (checked in the built PDF, see below).
7. **Build and render**: `python3 generate_book.py --html --pdf`, confirmed
   the console log's `moved 105 answer keys to chapter end` line (proof
   `relocate_answer_keys()` found and lifted every one of the 105 keys, not
   fewer), then rendered pages 9 (chapter opening), 17 and 20 (mid-chapter
   item pages), 26 (a graphic/table item page), and 31 (the relocated
   "Answers and explanations" section, grouped by passage) to PNG and
   visually reviewed each one.

## Findings, fixed during this review pass

**1. Systemic length tell (fixed).** The first full draft passed
`qa/measure.py`'s structural checks (105 stems, balanced letters, no long
runs) but failed its length-tell gates badly: the keyed option was the
longest option in 86.7% of items (gate `<=35%`), because the correct answer
was consistently written as a fuller, more complete sentence than the
distractors — a classic, exploitable test-taking tell. Root cause: writing
the credited rationale-shape explanation directly into the keyed option's
text, rather than keeping option text terse and putting the explanation only
in the answer-key rationale line where it belongs. Fixed by identifying the
91 affected items (`qa/measure.py`'s underlying `parse()` re-run with a
one-off length-audit script), sorting by margin, and rewriting 71 of the
worst-offending items: mostly trimming the keyed option to a terse phrase
matching distractor length, and in a few vocabulary-in-context items instead
lengthening a short one-word distractor to a comparable short phrase.
Re-measured: keyed-longest dropped to 28.6% (gate `<=35%`), margin-hit rate
to 21.9% (gate `<=27%`). `RESULT: PASS`.

**2. Absolute-word imbalance (fixed).** `qa/absolutes.py`, not one of the
brief's four listed verify commands but part of this book's established
per-chapter QA suite (`CONVENTIONS.md` section 11's own gate list), found
distractors used "always/never/only/all/none/every" at 14.0% versus only
2.9% in keyed options — gap 11.1 points against an 8-point gate. This is a
subtler version of the same tell as Finding 1: an alert test-taker learns
that an absolute-sounding option is usually wrong. Fixed by adding truthful,
passage-supported absolute language to six keyed options that could
naturally carry it (e.g., "Only Tuesday and Thursday" for the two chart days
that uniquely match a stated condition; "Every plot holder donates monthly"
restating the passage's "each plot holder... agrees to donate"). Re-measured:
gap narrowed to 5.4 points. `RESULT: PASS`. Re-ran `qa/measure.py` afterward
to confirm the six option-text edits didn't reopen the length-tell gates —
they did not (28.6% / 21.9%, both still within gate).

**3. `qa/intra_overlap.py` reports FAIL, expected at this stage, not a
Task 4 defect.** This gate compares near-duplicate stems across teaching
chapters, but this book currently has exactly one teaching chapter
(`02-reading.md` — chapters 03–07 belong to later tasks), so the gate's own
"pairs compared > 0" precondition can never be satisfied yet; it fails by
construction, the same class of expected-at-this-stage limitation
`task03-review.md` documented for a different gate. Not a content defect in
this chapter; nothing to fix here.

## Independently re-verified after fixes

- `python3 qa/measure.py manuscript/02-reading.md` → `stems=105 keys=105
  scored=105`, letters A=27/B=26/C=26/D=26 (25.7%/24.8%/24.8%/24.8%), max
  run 2, repeated 4-windows 0, keyed-longest 28.6%, margin-hit 21.9%,
  options-bad 0, missing-keys 0, `RESULT: PASS`.
- `grep -o 'TAG: reading-[a-z]*' manuscript/02-reading.md | sort | uniq -c`
  → `reading-cs 25`, `reading-iki 40`, `reading-kid 40` — exact 40/25/40
  split the brief requires.
- `python3 qa/absolutes.py manuscript/02-reading.md` → keyed 8.6%,
  distractor 14.0%, gap −5.4 pts, `RESULT: PASS`.
- `python3 qa/fig_credit_check.py manuscript/02-reading.md --sources
  figures/SOURCES.md` → `0 finding(s)` (no images in this chapter).
- `python3 generate_book.py --html --pdf` → succeeds, log shows
  `moved 105 answer keys to chapter end`; PDF is 40 pages.
- Rendered and visually inspected pages 9, 17, 20, 26, and 31: chapter title
  page shows the blue Reading-section accent on the h1 and the callout box;
  item pages show clean four-option layout with no leaked comment text or
  stray `-->`/`<!--`; the Chart 20 clinic-hours table renders as a proper
  bordered grid; page 31 confirms the "Answers and explanations" section is
  automatically grouped by passage (`Passage 1 — Hand-hygiene policy`,
  `Passage 2 — Community garden`, ...), one `#### <heading>` divider per
  passage, matching the design intent of the `### Passage N` headings
  doubling as `relocate_answer_keys()` grouping markers.
- `pdftotext output/TEAS7-KDP.pdf - | grep -ciE
  'colour|licence|centre|behaviour|programme|neighbour|judgement|defence|
  labelled|labelling|travelled|travelling|cancelled|cancelling|organise|
  recognise|authorise|catalogue|aluminium|haemoglobin|oesophagus|anaemia|
  foetus|foetal|leucocyte|favour|-->'` → `0`.
- `grep -ci '\bakin\b' manuscript/02-reading.md` → `0`.
- `grep -o '<!--' manuscript/02-reading.md | wc -l` vs
  `grep -o -- '-->' manuscript/02-reading.md | wc -l` → `106` and `106`,
  exactly balanced (1 drafting-notes block + 105 item tags), confirming no
  comment closed early and leaked note text onto a printed page (the
  brief's specific build trap).
- `grep -c 'Wrong paths:' manuscript/02-reading.md` → `105`, one per item,
  per `CONVENTIONS.md` section 4's rationale shape.

## Verdict

**No blocking findings remain.** Both quality issues found (the length tell
and the absolute-word imbalance) were caught and fixed during this same
review pass, not left open, and every fix was independently re-measured
afterward rather than trusted from the fix itself. The one remaining FAIL
(`qa/intra_overlap.py`) is a whole-book, multi-chapter gate that cannot pass
until later tasks add the other teaching chapters, not a defect in this
chapter's content. No git commands were run. No subagents were dispatched.
Nothing outside `TEAS/Book-01-TEAS7/` was modified except this file's
sibling report at
`.superpowers/sdd/2026-09-28-ati-teas7-book1/task-4-report.md`.
