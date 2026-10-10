# CONTENT OUTLINE — CWI Exam Study Guide 2026: Part C Code Book Navigation

**Series:** WeldPass (welding-certification exam prep) · **Book 3 of 3 (FINAL BOOK)**
**Author (pen name):** Cole Brandt
**Trim:** 6 × 9 in · **Target:** ~300–340 pp · **Reading level:** Grade 8–10 (technical)

---

## Scope and the one hard rule

This book covers **Part C (Code Book Navigation)** of the AWS CWI examination — the
**open-book, timed code-application portion** where candidates use a welding code
book to look up and apply provisions under a tight clock. Part C is a **navigation**
test, not a memory test: the skill scored is finding the right clause/table fast and
applying it correctly — not reciting it.

Candidates **choose** their code for Part C. This guide covers the two dominant
choices — **AWS D1.1 (Structural Steel)** and **API 1104 (Pipeline)** — with a
universal navigation method up front, an honest "which code should you pick?"
decision chapter, and then two fully self-contained code tracks so a reader who has
already chosen their code can work only their track. (Part A = closed-book memory,
covered in Book 1. Part B = measure/judge supplied specimens, covered in Book 2. All
three parts are scored independently.)

**HARD RULE — applies to every chapter, every table, every drill, no exceptions:**
- Reproduce **NO** text from AWS D1.1, API 1104, A2.4, A3.0, or ASME — not a
  sentence, not a close paraphrase. This is the single highest legal risk in the
  WeldPass series.
- Teach by **LOCATION + TOPIC only.** "To find preheat requirements, go to
  [clause/table N]" is a fact and is safe. Quoting or paraphrasing what a clause
  *says* is NOT safe. Red-flag words that signal a slip into quoting code: "shall
  be," "shall not," or any long quoted string.
- Clause/table/figure **numbers** and the **topic** of a clause are facts and are
  allowed. Code sentences are forbidden, full stop.
- **Two sources of truth for numbers:**
  1. Drills against the **real** codes cite real clause/table **locations** → each
     one is a `[VERIFY]` location claim, cleared only by SME sign-off.
  2. Drills against the book's own invented **"WeldPass Practice Clause Set"**
     (`manuscript/20-practice-clause-set.md`) use that file's end-of-file
     VALUES-INDEX comment as the single source of truth — no `[VERIFY]` needed, but
     values must stay internally consistent. Tag these drills
     **"(Practice Clause Set)."**
- Front matter carries an AWS non-affiliation disclaimer, an API non-affiliation
  disclaimer, and an explicit no-reproduction statement.
- The account is one strike from termination — violation of this rule ends the
  series.

---

## Reading order & item budget

Manuscript file list (`CHAPTER_ORDER`), grouped by Part:

```
00-front-matter.md
# Part 1 — universal navigation method
01-partc-at-a-glance.md
02-code-anatomy.md
03-tab-and-index.md
04-tables-and-figures.md
05-find-the-clause-method.md
05b-mixed-review-1.md
# Part 2 — decision
06-which-code-decision.md
# Part 3 — D1.1 track
10-d11-structure-map.md
11-d11-lookups-traps.md
12-d11-nav-drills.md
12b-mixed-review-2.md
# Part 4 — API 1104 track
13-api1104-structure-map.md
14-api1104-lookups-traps.md
15-api1104-nav-drills.md
15b-mixed-review-3.md
# reference + Part 5 — exams
20-practice-clause-set.md
21-sim-exam-d11.md
22-sim-exam-api1104.md
24-rapid-fire-drill.md
99-back-matter.md
```

Per-chapter item budget (as built, 2026-09-24 — sums to 670):

| File | Items | File | Items |
|---|---|---|---|
| 01-partc-at-a-glance | 20 | 12b-mixed-review-2 | 20 |
| 02-code-anatomy | 40 | 13-api1104-structure-map | 30 |
| 03-tab-and-index | 35 | 14-api1104-lookups-traps | 35 |
| 04-tables-and-figures | 40 | 15-api1104-nav-drills | 60 |
| 05-find-the-clause-method | 35 | 15b-mixed-review-3 | 20 |
| 05b-mixed-review-1 | 20 | 20-practice-clause-set | 0 (reference) |
| 06-which-code-decision | 20 | 21-sim-exam-d11 | 45 |
| 10-d11-structure-map | 35 | 22-sim-exam-api1104 | 45 |
| 11-d11-lookups-traps | 40 | 24-rapid-fire-drill | 65 |
| 12-d11-nav-drills | 65 | **TOTAL** | **670** |

**Total practice items: 670 — 605 multiple-choice items plus the 65-item rapid-fire
drill, every one of them unique (0 verbatim duplicate stems).** The original budget was
600 across the same files, but 20 of those stems turned out to be verbatim repeats of an
earlier chapter's stem, leaving only 580 genuinely distinct items behind a cover that
advertises "600 Practice Items." The 2026-09-24 pass rewrote all 20 repeats and added 70
new items, so the 600 claim now holds on the multiple-choice items alone (605), with the
65 flashcards on top of it rather than counted into it. All 90 items written in that pass
are either Practice-Clause-Set items or navigation-method items that cite no real clause,
table, figure, annex or edition, so none of them carries a `[VERIFY]` tag. Part 1 (the universal method) carries the
foundation; Part 3 and Part 4 are weighted heaviest because each is a self-contained
track a single-code buyer will work end to end; Part 5 (the two sim exams + rapid-fire)
is the final rehearsal layer. `20-practice-clause-set` is a reference appendix with
zero drill items of its own — it exists only to seed the "(Practice Clause Set)"-tagged
drills elsewhere with a copyright-safe, invented set of values.

---

## Per-chapter teaching format (locked — mirrors the proven CDL/CWI pattern)

Each teaching section uses four short beats:

- **what it is** — the concept, structural feature, or lookup skill in plain words.
- **why it matters** — what it costs a candidate on the clock if missed.
- **on the test** — how the topic is typically framed on the Part C exam.
- **memory hook** — a short mnemonic or one-liner.

Each chapter ends with a **drill block**: numbered MCQs (4 options A–D, no
"all/none of the above"), followed by an **answer key with one-line rationales**.

## Navigation-drill phrasing rule (locked)

Navigation drills are phrased as a **timed find-the-clause task**: "Where does X
live, and how do you get there fastest?" The keyed answer states the
**clause/table/figure location** plus the **lookup path** (index vs. TOC vs. tab)
plus one line of reasoning — it never reproduces or paraphrases the clause's actual
text. Every real-location answer carries an inline `[VERIFY]` tag.

## Question format (locked — matches generate_book.py regex)

```
**Q1.** Stem text ends with a question mark?
A. option
B. option
C. option
D. option

**Q1: B** — one-line rationale explaining why B is right.
```

`**Q1.**` stems and `**Q1: B**` keys and `A.`–`D.` options are each force-broken
onto their own line by the build script. Vary the correct-answer position toward
~25% each letter — do not cluster on B.

Rapid-fire flashcards (`24-rapid-fire-drill.md`) use a different, one-line format:
`**1. Question?**` followed by the answer line — no A–D options, no separate key.

---

## Notes for drafters

- `20-practice-clause-set` is a **reference appendix**, not a teaching chapter; it
  has no practice items of its own. It is a fully **original**, format-mimicking
  mini practice code — never a real AWS D1.1 or API 1104 excerpt — and must state
  in-text that it is a teaching fiction. Its end-of-file `VALUES-INDEX` HTML
  comment is the single source of truth for every "(Practice Clause Set)"-tagged
  drill in Chapters 12, 15, and the two sim exams.
- Chapters 10–15 and the two sim exams are the **highest copyright-risk chapters**
  in the entire WeldPass series — every real clause/table/figure location cited in
  them must carry `[VERIFY]` and must be swept into `SME-PUNCHLIST.md`.
- Each D1.1-track chapter and each API 1104-track chapter must be usable **in
  isolation** — a reader who has already picked their code should never need to
  read the other track to finish their own.
- Part C cross-sells **back** only: direct readers to **Book 1 (Part A
  Fundamentals)** for the closed-book theory and **Book 2 (Part B Practical
  Inspection)** for the hands-on measure-and-judge skills. There is no forward
  book — this is the final title in the series.
