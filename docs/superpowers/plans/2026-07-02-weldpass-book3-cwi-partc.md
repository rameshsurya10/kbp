# WeldPass Book 3 — CWI Part C (Code Book Navigation: D1.1 & API 1104) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a print- and Kindle-ready CWI Part C code-navigation study guide (~300–340pp, ~600 practice items) that teaches a universal open-book navigation method plus two self-contained code tracks (AWS D1.1 and API 1104), copyright-clean, gated for SME review before publish.

**Architecture:** Reuse Book 2's proven Markdown→pandoc→WeasyPrint pipeline verbatim (copy scripts + CSS, edit header constants only). Approach A: Part 1 universal navigation method (shared) → Part 2 "which code should you pick?" decision chapter → Part 3 D1.1 track (self-contained) → Part 4 API 1104 track (self-contained) → Part 5 one simulated Part C exam per code + rapid-fire clause-location drill. Each code track is usable in isolation so either buyer feels it is "their" book.

**Tech Stack:** Python 3, pandoc 3.x (vendored under sibling kbp books' `pandoc-temp/`), WeasyPrint, Pillow (cover). Markdown manuscript. No new dependencies.

## Global Constraints

- **HARD RULE — zero copyright reproduction:** No AWS D1.1, API 1104, A2.4, A3.0, or ASME text — not a sentence, not a close paraphrase. Drills reference clause/table/figure **numbers** and **topics** only (locations are functional facts, not protected expression) plus **paraphrased original scenarios**. The "enacted code = public domain" loophole was refuted — do not rely on it.
- **AWS disclaimer required** in front matter: "not affiliated with, authorized by, endorsed by, or sponsored by the American Welding Society (AWS)" and a note that API 1104 is an API standard, likewise unaffiliated.
- **`[VERIFY]` discipline:** every specific factual claim — a real clause/table/figure **location**, exam timing, question count, passing score, code page count, recert/vision figures — carries an inline `[VERIFY]` tag, left in the build until SME clearance. Clause-location claims about the real codes are the highest-risk `[VERIFY]` category.
- **Two source-of-truth rules for numbers:**
  - Drills against the **real** codes cite real clause/table numbers → each is a `[VERIFY]` location claim.
  - Drills against the book's **own** invented "WeldPass Practice Clause Set" (Task 11) use that file's end-of-file VALUES-INDEX comment as source of truth — no `[VERIFY]` needed, but must be internally consistent.
- **Author / pen name:** `Cole Brandt` (exact string, same as Books 1–2).
- **Trim:** 6 × 9 in. **Reading level:** Grade 8–10 technical.
- **Slug:** `CWI-PartC-CodeNav`. **Book folder:** `WeldPass-CWI/Book-03-CodeNav/`.
- **Publish position:** Book 3 of 3 (final book). Cross-sells back to Book 1 (Part A) and Book 2 (Part B); no forward book.
- **Item target:** ~600 total; per-chapter targets stated in each task (sum = 600).
- **MCQ format:** `**Qn.** stem` then four option lines `A. ` `B. ` `C. ` `D. ` (no "all/none of the above"); answer key as `**Qn: X** one-line rationale`. Vary the correct-letter spread toward ~25% each (drafters skew B — see Task 13 key-balance check).
- **Navigation-drill phrasing:** timed find-the-clause tasks ("Where do you find X, and how fast can you get there?") — the answer key states the clause/table location + the lookup path, not reproduced text.
- **Teaching beat format:** four beats per section — `**what it is.**` / `**why it matters.**` / `**on the test.**` / `**memory hook.**`.
- **Page breaks:** literal `\newpage` lines (converted to page breaks at build).
- **Drafting scaffolding:** each chapter opens with a `<!-- drafting-notes ... -->` block (stripped at build).
- **Git:** the user commits manually in the kbp repo. **Do NOT run `git add`/`git commit`.** Where a step says "commit," instead pause and report the task complete for the user to commit.
- **No publish/upload** actions anywhere in this plan. SME gate first.
- **Do NOT introduce `format_cover.py`** — the cover pipeline is `compose_cover.py` only.

---

## File Structure

All paths under `WeldPass-CWI/Book-03-CodeNav/`:

- `generate_book.py` — build script (copied from Book 2; constants edited).
- `compose_cover.py`, `compose_paperback.py` — cover pipeline (copied; constants edited).
- `kdp_style.css` (+ `kindle_style.css` if present) — copied unchanged.
- `CONTENT-OUTLINE.md` — book-specific outline + question budget.
- `KDP-LISTING.md` — title/subtitle/description/keywords/categories draft.
- `SME-PUNCHLIST.md` — running list of `[VERIFY]` claims for expert sign-off.
- `manuscript/` — one `.md` per outline row (see Task list).
- `output/` — generated artifacts (created by build).
- `cover/` — user-supplied text-free front photo input.

Manuscript file list (CHAPTER_ORDER), grouped by Part:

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

Per-chapter item budget (sums to 600):

| File | Items | File | Items |
|---|---|---|---|
| 01-partc-at-a-glance | 15 | 12b-mixed-review-2 | 20 |
| 02-code-anatomy | 30 | 13-api1104-structure-map | 30 |
| 03-tab-and-index | 25 | 14-api1104-lookups-traps | 35 |
| 04-tables-and-figures | 30 | 15-api1104-nav-drills | 50 |
| 05-find-the-clause-method | 25 | 15b-mixed-review-3 | 20 |
| 05b-mixed-review-1 | 20 | 20-practice-clause-set | 0 (reference) |
| 06-which-code-decision | 15 | 21-sim-exam-d11 | 45 |
| 10-d11-structure-map | 35 | 22-sim-exam-api1104 | 45 |
| 11-d11-lookups-traps | 40 | 24-rapid-fire-drill | 65 |
| 12-d11-nav-drills | 55 | **TOTAL** | **600** |

---

### Task 1: Scaffold folder + tooling, verify pipeline

**Files:**
- Create: `WeldPass-CWI/Book-03-CodeNav/` (dir), `manuscript/`, `cover/`, `output/`
- Create (copy): `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `kdp_style.css`, `kindle_style.css` (if exists)
- Create: `manuscript/00-front-matter.md` (stub for smoke), `manuscript/01-partc-at-a-glance.md` (stub for smoke)

**Interfaces:**
- Produces: a runnable `generate_book.py` whose `SLUG="CWI-PartC-CodeNav"`, `AUTHOR="Cole Brandt"`, `TITLE`/`CHAPTER_ORDER`/`SMOKE_ORDER` updated for this book.

- [ ] **Step 1: Copy the book folder skeleton + tooling**

```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI
mkdir -p Book-03-CodeNav/manuscript Book-03-CodeNav/cover Book-03-CodeNav/output
cd Book-03-CodeNav
cp ../Book-02-Practical/generate_book.py .
cp ../Book-02-Practical/compose_cover.py .
cp ../Book-02-Practical/compose_paperback.py .
cp ../Book-02-Practical/kdp_style.css .
cp ../Book-02-Practical/kindle_style.css . 2>/dev/null || true
```

- [ ] **Step 2: Edit `generate_book.py` header constants**

Set:
```python
TITLE = "CWI Exam Study Guide 2026: Part C Code Book Navigation"
AUTHOR = "Cole Brandt"
SLUG = "CWI-PartC-CodeNav"
```
Replace `CHAPTER_ORDER` with the full Book 3 order:
```python
CHAPTER_ORDER = [
    "00-front-matter.md",
    "01-partc-at-a-glance.md",
    "02-code-anatomy.md",
    "03-tab-and-index.md",
    "04-tables-and-figures.md",
    "05-find-the-clause-method.md",
    "05b-mixed-review-1.md",
    "06-which-code-decision.md",
    "10-d11-structure-map.md",
    "11-d11-lookups-traps.md",
    "12-d11-nav-drills.md",
    "12b-mixed-review-2.md",
    "13-api1104-structure-map.md",
    "14-api1104-lookups-traps.md",
    "15-api1104-nav-drills.md",
    "15b-mixed-review-3.md",
    "20-practice-clause-set.md",
    "21-sim-exam-d11.md",
    "22-sim-exam-api1104.md",
    "24-rapid-fire-drill.md",
    "99-back-matter.md",
]
SMOKE_ORDER = [
    "00-front-matter.md",
    "01-partc-at-a-glance.md",
]
```

- [ ] **Step 3: Write a minimal front-matter + Ch 1 stub** so the smoke build has input. Put a one-line `# Title` in `00-front-matter.md` and a `# Chapter 1` heading + one `**Q1.**`/A–D block in `01-partc-at-a-glance.md`. (Both are replaced wholesale in Task 3.)

- [ ] **Step 4: Run the smoke build to verify the pipeline resolves pandoc + WeasyPrint**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
python3 generate_book.py --smoke
```
Expected: prints `pandoc: <path>`, writes `output/CWI-PartC-CodeNav-smoke.html` and a smoke PDF with no traceback. If pandoc isn't found, confirm a sibling book's `pandoc-temp/` exists (the `find_pandoc()` candidate list already reaches CDL/PTCB books).

- [ ] **Step 5: Report task complete for user commit** (do not git commit). Suggested message: `chore(weldpass): scaffold Book 3 Part C folder + tooling`.

---

### Task 2: Planning docs (outline, listing, punchlist)

**Files:**
- Create: `CONTENT-OUTLINE.md`, `KDP-LISTING.md`, `SME-PUNCHLIST.md`

**Interfaces:**
- Produces: `CONTENT-OUTLINE.md` (canonical per-chapter item budget the drafting tasks build against); `SME-PUNCHLIST.md` (the `[VERIFY]` registry later tasks append to).

- [ ] **Step 1: Write `CONTENT-OUTLINE.md`** mirroring Book 2's outline doc. Include: series/positioning header (Book 3 of 3), the HARD RULE block (numbers-and-locations-only, no code text), the reading-order table (copy the file list + per-chapter item budget from this plan's File Structure verbatim), the four-beat teaching format, the navigation-drill phrasing rule, and the total item target (600).

- [ ] **Step 2: Write `SME-PUNCHLIST.md`** with a header explaining the gate, and an empty checklist table with columns: `Claim / location | Chapter | Why it needs verifying | Source to confirm | Cleared?`. Seed it with the known high-risk categories: Part C question count, time limit, passing score, D1.1 real page count, API 1104 real page count, whether candidates bring their own codebook (post-July-2025 rule), endorsement-portability claim (test on 1104, work D1.1), and a blanket row: "every real clause/table/figure location cited in Ch 10–15 and Sim Exams."

- [ ] **Step 3: Write `KDP-LISTING.md`** scaffold: title "CWI Part C Exam Study Guide 2026", keyword-rich subtitle naming both codes + "code book navigation", 7 keyword slots (must include `CWI Part C`, `AWS D1.1`, `API 1104`, `welding code clinic`, `welding code navigation`; mark all `[VERIFY market]`), 2 category slots (Tech & Eng › Welding; Study Aids › Professional Exams), a description slot leading with the "which code should you pick + pass on either" hook, and pricing: **Paperback $41.99 / Kindle $9.99 + KDP Select**.

- [ ] **Step 4: Verify** the outline's per-chapter targets sum to 600:

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
grep -oE '\| [0-9]+ ' CONTENT-OUTLINE.md | grep -oE '[0-9]+' | paste -sd+ | bc
```
Expected: `600` (580–620 acceptable if the table also counts the 0-item reference row).

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 3: Front matter + Chapter 1 (Part C at a glance)

**Files:**
- Create/replace: `manuscript/00-front-matter.md`, `manuscript/01-partc-at-a-glance.md` (target 15 items)

**Interfaces:**
- Consumes: build pipeline from Task 1.
- Produces: front matter establishing title/disclaimer/study-plan; Ch 1 = 15 drill items.

- [ ] **Step 1: Write `00-front-matter.md`** following Book 2's structure exactly (title page, copyright, "Important notice" disclaimer, "How to use", study plan). Adapt copy for Part C: open-book/timed code navigation; the two code tracks; how to use the book if you already know your code vs. if you're still deciding. Keep the AWS non-affiliation paragraph and add an API non-affiliation line and the no-code-reproduction paragraph. Open with a `<!-- drafting-notes -->` block.

- [ ] **Step 2: Write `01-partc-at-a-glance.md`** — teaching sections covering: what Part C is (open-book code application), that you bring/are supplied the code, the ~2.5–3.3 min/question clock, "navigate don't memorize," passing score, and that the exam scores speed of correct lookup. Every specific number gets `[VERIFY]`. End with a 15-item drill + answer key. Locked MCQ format.

- [ ] **Step 3: Smoke-build and verify both files render**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --smoke
```
Expected: no traceback; smoke PDF/HTML regenerated.

- [ ] **Step 4: Verify Ch 1 item count + disclaimers present**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
grep -c '^\*\*Q[0-9]' manuscript/01-partc-at-a-glance.md   # expect 15
grep -ci 'not affiliated' manuscript/00-front-matter.md     # expect >=1
```
Expected: `15` and `>=1`.

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 4: Chapter 2 (code anatomy) + Chapter 3 (tab & index system)

**Files:**
- Create: `manuscript/02-code-anatomy.md` (target 30), `manuscript/03-tab-and-index.md` (target 25)

**Interfaces:**
- Produces: the universal-method foundation both code tracks build on. No reproduced code text — describe structure generically.

- [ ] **Step 1: Write `02-code-anatomy.md`** — the universal parts of a welding code, taught generically: clauses/sections, sub-clauses, annexes (normative vs informative), tables, figures, definitions, commentary. How numbering hierarchies work; how to read a cross-reference; how the table of contents and index differ and when to use each. Four beats each. 30-item drill + key. No real clause text — only the *shape* of a code.

- [ ] **Step 2: Write `03-tab-and-index.md`** — the tab-and-index setup method: which categories to tab (definitions, acceptance criteria, tables, figures, prequalified joints, qualification), color-coding, building a personal quick-index, what the exam allows you to pre-mark. Generic and code-agnostic. Four beats. 25-item drill + key.

- [ ] **Step 3: Partial-build to confirm both chapters compile** (missing later files are skipped with a warning):

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
```
Expected: warnings for not-yet-written chapters, no traceback, `output/CWI-PartC-CodeNav-KDP.pdf` written.

- [ ] **Step 4: Verify item counts + copyright sanity scan**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
grep -c '^\*\*Q[0-9]' manuscript/02-code-anatomy.md    # expect 30
grep -c '^\*\*Q[0-9]' manuscript/03-tab-and-index.md    # expect 25
grep -niE 'shall be|in accordance with the (code|standard) text|reproduced (from|with permission)' manuscript/02-code-anatomy.md manuscript/03-tab-and-index.md   # expect NO matches (no quoted code prose)
```
Expected: `30`, `25`, and no quoted-prose matches.

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 5: Chapter 4 (tables & figures under the clock) + Chapter 5 (find-the-clause method) + Mixed Review 1

**Files:**
- Create: `manuscript/04-tables-and-figures.md` (target 30), `manuscript/05-find-the-clause-method.md` (target 25), `manuscript/05b-mixed-review-1.md` (target 20)

- [ ] **Step 1: Write `04-tables-and-figures.md`** — reading code tables and figures fast: how to enter a table by row/column intent, reading a range/interpolating, matching a figure to a scenario, avoiding column-slip errors. Use 3–5 worked examples against a **generic invented** table (forward-reference the Practice Clause Set, Task 11). Four beats. 30-item drill + key.

- [ ] **Step 2: Write `05-find-the-clause-method.md`** — the repeatable 4-step lookup: (1) classify the question (definition / requirement / acceptance / qualification), (2) pick the entry point (index vs TOC vs tab), (3) jump and confirm the clause number, (4) apply and move on. Teach the timing discipline (budget, skip-and-return). Four beats. 25-item drill + key.

- [ ] **Step 3: Write `05b-mixed-review-1.md`** — 20 mixed MCQs spanning Ch 1–5 (method only, code-agnostic), header "Mixed Review 1 — The Navigation Method (Chapters 1–5)". Answer key with rationales.

- [ ] **Step 4: Build + verify counts**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
for f in 04-tables-and-figures 05-find-the-clause-method 05b-mixed-review-1; do echo -n "$f "; grep -c '^\*\*Q[0-9]' manuscript/$f.md; done
```
Expected: build OK; `30`, `25`, `20`.

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 6: Chapter 6 — "Which code should you pick?" decision guide

**Files:**
- Create: `manuscript/06-which-code-decision.md` (target 15)

**Interfaces:**
- Produces: the book's signature differentiator — the honest D1.1-vs-API-1104 decision. This chapter is the bridge from the shared method to the two tracks.

- [ ] **Step 1: Write `06-which-code-decision.md`** — an honest decision guide comparing D1.1 and API 1104 for Part C: relative code size/navigability (D1.1 large vs API 1104 compact — `[VERIFY]` the page figures), sector fit (structural/fabrication vs pipeline/oil-gas), the endorsement-portability point (you may test on one code and work under another — `[VERIFY]`), and a short "if you… then pick…" decision table. Mention ASME/niche codes in one paragraph only (out of scope for tracks). Four beats. 15-item drill + key.

- [ ] **Step 2: Build + verify count + copyright scan**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
grep -c '^\*\*Q[0-9]' manuscript/06-which-code-decision.md   # expect 15
grep -ci '\[VERIFY\]' manuscript/06-which-code-decision.md    # expect >=2 (page counts, portability)
```
Expected: build OK; `15`; `>=2`.

- [ ] **Step 3: Report task complete for user commit.**

---

### Task 7: D1.1 track — Chapter 10 (structure map) + Chapter 11 (high-frequency lookups & traps)

**Files:**
- Create: `manuscript/10-d11-structure-map.md` (target 35), `manuscript/11-d11-lookups-traps.md` (target 40)

**Interfaces:**
- Produces: the D1.1 track knowledge base the D1.1 drills (Task 8) and D1.1 sim exam (Task 12) reference. Every real clause/table/figure **location** is a `[VERIFY]` claim; NO reproduced text.

- [ ] **Step 1: Write `10-d11-structure-map.md`** — a topic→location map of AWS D1.1 stated as facts: which clause covers what (general requirements, design, prequalification, qualification, fabrication, inspection, stud welding, tubular, strengthening/repair), where the key tables and figures live, and how the annexes are organized. Present as "to find X, go to Clause N / Table N" — no clause prose. Every location cited carries `[VERIFY]`. Four beats where teaching; then a 35-item drill (find-the-clause style) + key.

- [ ] **Step 2: Write `11-d11-lookups-traps.md`** — the highest-frequency D1.1 lookups on the exam (acceptance criteria for visual/UT/RT, preheat, WPS qualification ranges, prequalified joints) as *navigation targets*, plus D1.1-specific traps (wrong table, imperial/SI columns, connection-type branches, statutory vs informative annex). Each stated as location + path, `[VERIFY]` on locations. 40-item drill + key.

- [ ] **Step 3: Build + verify counts + copyright scan**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
grep -c '^\*\*Q[0-9]' manuscript/10-d11-structure-map.md   # expect 35
grep -c '^\*\*Q[0-9]' manuscript/11-d11-lookups-traps.md    # expect 40
grep -niE 'shall be|shall not|the following requirements apply|"[^"]{40,}"' manuscript/10-d11-structure-map.md manuscript/11-d11-lookups-traps.md   # expect NO matches (no quoted code language)
```
Expected: `35`, `40`, no quoted-code matches.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 8: D1.1 track — Chapter 12 (navigation drills) + Mixed Review 2

**Files:**
- Create: `manuscript/12-d11-nav-drills.md` (target 55), `manuscript/12b-mixed-review-2.md` (target 20)

**Interfaces:**
- Consumes: `10-d11-structure-map.md` + `11-d11-lookups-traps.md` locations.

- [ ] **Step 1: Write `12-d11-nav-drills.md`** — 55 timed find-the-clause drills for D1.1. Each gives a paraphrased original scenario and asks where the governing provision lives and/or which value/table applies; answer key gives the clause/table location + the lookup path + one-line reasoning. Group in blocks of ~10 with keys. Mark every real-location answer `[VERIFY]`. A labeled subset (~10) may run against the WeldPass Practice Clause Set (Task 11) for readers without the code — tag those "(Practice Clause Set)".

- [ ] **Step 2: Write `12b-mixed-review-2.md`** — 20 mixed D1.1 MCQs spanning Ch 10–12, header "Mixed Review 2 — D1.1 Track". Answer key.

- [ ] **Step 3: Build + verify counts**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
grep -c '^\*\*Q[0-9]' manuscript/12-d11-nav-drills.md   # expect 55
grep -c '^\*\*Q[0-9]' manuscript/12b-mixed-review-2.md   # expect 20
```
Expected: build OK; `55`, `20`.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 9: API 1104 track — Chapter 13 (structure map) + Chapter 14 (high-frequency lookups & traps)

**Files:**
- Create: `manuscript/13-api1104-structure-map.md` (target 30), `manuscript/14-api1104-lookups-traps.md` (target 35)

**Interfaces:**
- Produces: the API 1104 track knowledge base the API 1104 drills (Task 10) and sim exam (Task 12) reference. Same `[VERIFY]`-on-location, no-reproduced-text rule.

- [ ] **Step 1: Write `13-api1104-structure-map.md`** — a topic→location map of API 1104 stated as facts: how the standard is organized (scope, referenced pubs, terms, specification of procedure/qualification, welder qualification, design/prep, inspection & acceptance including the radiographic/visual/mechanical acceptance sections, repair, automatic/mechanized welding). Note it is a compact standard vs D1.1 (why it's popular for Part C). Location-only, `[VERIFY]` on each. Four beats where teaching; 30-item drill + key.

- [ ] **Step 2: Write `14-api1104-lookups-traps.md`** — highest-frequency API 1104 lookups as navigation targets (acceptance criteria for discontinuities, procedure/welder qualification ranges, essential variables) plus API-1104-specific traps (alternative acceptance criteria / fitness-for-service branch, differing terminology from AWS). Location + path, `[VERIFY]` on locations. 35-item drill + key.

- [ ] **Step 3: Build + verify counts + copyright scan**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
grep -c '^\*\*Q[0-9]' manuscript/13-api1104-structure-map.md   # expect 30
grep -c '^\*\*Q[0-9]' manuscript/14-api1104-lookups-traps.md    # expect 35
grep -niE 'shall be|shall not|"[^"]{40,}"' manuscript/13-api1104-structure-map.md manuscript/14-api1104-lookups-traps.md   # expect NO matches
```
Expected: `30`, `35`, no quoted-code matches.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 10: API 1104 track — Chapter 15 (navigation drills) + Mixed Review 3

**Files:**
- Create: `manuscript/15-api1104-nav-drills.md` (target 50), `manuscript/15b-mixed-review-3.md` (target 20)

**Interfaces:**
- Consumes: `13-api1104-structure-map.md` + `14-api1104-lookups-traps.md` locations.

- [ ] **Step 1: Write `15-api1104-nav-drills.md`** — 50 timed find-the-clause drills for API 1104, same design as Task 8 Step 1 (paraphrased scenario → where does the provision live / which value applies; key gives location + path + reasoning). Mark real-location answers `[VERIFY]`. A labeled subset (~10) runs against the WeldPass Practice Clause Set.

- [ ] **Step 2: Write `15b-mixed-review-3.md`** — 20 mixed API 1104 MCQs spanning Ch 13–15, header "Mixed Review 3 — API 1104 Track". Answer key.

- [ ] **Step 3: Build + verify counts**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
grep -c '^\*\*Q[0-9]' manuscript/15-api1104-nav-drills.md   # expect 50
grep -c '^\*\*Q[0-9]' manuscript/15b-mixed-review-3.md        # expect 20
```
Expected: build OK; `50`, `20`.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 11: Chapter 20 — original "WeldPass Practice Clause Set"

**Files:**
- Create: `manuscript/20-practice-clause-set.md` (reference section, no drill)

**Interfaces:**
- Produces: a fully **original** miniature practice code so readers without the real code can rehearse the lookup motion. Its end-of-file VALUES-INDEX comment is the single source of truth for every "(Practice Clause Set)"-tagged drill in Tasks 8, 10, and the sim exams.

- [ ] **Step 1: Write `20-practice-clause-set.md`** — an invented, format-mimicking mini practice code ("WeldPass Practice Clause Set, Rev. A"): a realistic clause-numbered structure with a few original acceptance tables, a couple of figures described in original words, and an index — mimicking the *shape* of a welding code without copying any real one. State explicitly in-text that it is a teaching fiction, not AWS D1.1, API 1104, or any real standard. End the file with an HTML-comment `VALUES-INDEX` block listing every clause/table number and its invented value (the source of truth for Practice-Clause-Set drills).

- [ ] **Step 2: Reconcile** the "(Practice Clause Set)"-tagged drills in Ch 12 and Ch 15 against this file's VALUES-INDEX (fix any location/value mismatch).

- [ ] **Step 3: Build + copyright/consistency scan**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
grep -ci 'teaching fiction\|not.*(AWS D1\.1\|API 1104\|real (code\|standard))' manuscript/20-practice-clause-set.md   # expect >=1 (disclaimer present)
grep -c 'VALUES-INDEX' manuscript/20-practice-clause-set.md   # expect >=1 (source-of-truth block present)
```
Expected: build OK; disclaimer present; VALUES-INDEX present.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 12: Simulated Part C exams (D1.1 + API 1104) + rapid-fire drill + back matter

**Files:**
- Create: `manuscript/21-sim-exam-d11.md` (target 45), `manuscript/22-sim-exam-api1104.md` (target 45), `manuscript/24-rapid-fire-drill.md` (target 65), `manuscript/99-back-matter.md`

**Interfaces:**
- Consumes: D1.1 locations (Task 7–8), API 1104 locations (Task 9–10), Practice Clause Set (Task 11).

- [ ] **Step 1: Write `21-sim-exam-d11.md`** — a timed simulated Part C exam (45 items) of D1.1 find-the-clause / apply-the-value questions, opening with timing instructions and ending with its own answer key + worked lookup paths. Real-location answers `[VERIFY]`; a labeled block may use the Practice Clause Set.

- [ ] **Step 2: Write `22-sim-exam-api1104.md`** — same, 45 items, for API 1104.

- [ ] **Step 3: Write `24-rapid-fire-drill.md`** — 65 one-line recall items in the flashcard format (`**1. Question?**` … answer), mixing universal-method recall + "where does X live" prompts for both codes (label each code prompt). Last-night cram tone.

- [ ] **Step 4: Write `99-back-matter.md`** — glossary (code-navigation + both codes' terms), Part C exam-day checklist, cross-sell **back** to Book 1 (Part A — Fundamentals) and Book 2 (Part B — Practical), "A Small Favor" review ask, about-the-author (`Cole Brandt`). Mirror Book 2's back-matter sections. No forward book (this is Book 3 of 3).

- [ ] **Step 5: Build + verify counts + cross-sell**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py --pdf
for f in 21-sim-exam-d11 22-sim-exam-api1104; do echo -n "$f "; grep -c '^\*\*Q[0-9]' manuscript/$f.md; done
grep -cE '^\*\*[0-9]+\.' manuscript/24-rapid-fire-drill.md    # expect ~65
grep -ciE 'Part A|Part B|Book 1|Book 2' manuscript/99-back-matter.md   # expect >=2
```
Expected: build OK; each sim `40–50` (target 45); rapid-fire `~65`; back-matter cross-sell present.

- [ ] **Step 6: Report task complete for user commit.**

---

### Task 13: Full build + whole-book QA gate

**Files:**
- No new files; produces `output/` artifacts.

- [ ] **Step 1: Rebalance MCQ answer keys toward ~25% A/B/C/D.** Copy Book 1/2's rebalance approach (`scratchpad/rebalance_keys.py` if present, else reproduce it) and run it over every MCQ file, or manually audit the key spread. Drafters skew B — check before final build.

Run (spread audit):
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
grep -rhoE '^\*\*Q[0-9]+: [A-D]' manuscript/ | grep -oE '[A-D]$' | sort | uniq -c
```
Expected: four lines (A/B/C/D) each within roughly ±8% of 25%. Rebalance any letter that dominates.

- [ ] **Step 2: Full build (PDF + EPUB + DOCX + HTML)**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 generate_book.py
```
Expected: writes `CWI-PartC-CodeNav-KDP.pdf`, `-Kindle.epub`, `-Kindle.docx`, `.html` with no traceback and no missing-file warnings (all chapters present). If the EPUB step complains about the cover filename, create the SLUG-named copy of the eBook cover before the EPUB build (see Task 14).

- [ ] **Step 3: Whole-book item-count tally**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
grep -rcE '^\*\*Q[0-9]|^\*\*[0-9]+\.' manuscript/ | awk -F: '{s+=$2} END{print "total items:", s}'
```
Expected: `total items: ~600` (580–620 acceptable).

- [ ] **Step 4: Copyright scan across the whole manuscript (CRITICAL — this is the highest-risk book)**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
grep -rniE 'shall be|shall not|reproduced (from|with permission)|"[^"]{50,}"|copyright.*(AWS|API)|©.*(AWS|American Petroleum)' manuscript/
```
Expected: **no matches.** Any hit is potential reproduced/quoted code language — rewrite to original wording (location + path only) before proceeding. (Clause/table *numbers* and topic names are fine; sentences of code are not.)

- [ ] **Step 5: Confirm `[VERIFY]` tags are still present (gate not prematurely cleared)**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
grep -rc '\[VERIFY\]' manuscript/ | awk -F: '{s+=$2} END{print "VERIFY tags:", s}'
```
Expected: a positive number, concentrated in Ch 10–15 + sim exams (real clause locations). Cleared only at SME sign-off.

- [ ] **Step 6: Page-count check for cover spine** — open the KDP PDF, note the page count, record it for `compose_cover.py` `PAGE_COUNT` in Task 14.

- [ ] **Step 7: Report task complete for user commit.**

---

### Task 14: Cover

**Files:**
- Modify: `compose_cover.py` (constants), optionally `compose_paperback.py`
- Input: `cover/` text-free front photo (user-supplied — a welding / code-book / inspection close-up, no embedded text)

**Interfaces:**
- Consumes: final interior page count from Task 13 Step 6.

- [ ] **Step 1: Confirm the front photo input exists.** If the user has not supplied a text-free front image, pause and request it (the script composites live text over a text-free photo — this is the constraint that avoided prior KDP cover rejections). Do not proceed without it.

- [ ] **Step 2: Edit `compose_cover.py` constants** — set `PAGE_COUNT` to the Task 13 page count; set title/subtitle to "Part C · Code Book Navigation" with an "AWS D1.1 & API 1104" line and "~600 practice Qs"; spine text "PART C CODE NAVIGATION"; series footer `THE WELDPASS CWI STUDY SERIES    ·    BOOK 3`; point the front-photo load at the supplied `cover/` image; keep the blue/steel palette (series-consistent). Back panel: WHAT'S INSIDE (universal method + both code tracks + 2 sim exams) + AWS/API non-affiliation disclaimer.

- [ ] **Step 3: Build the cover**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav && python3 compose_cover.py
```
Expected: prints `wrap: <WxH>  spine: <N>px ...`; writes the wrap PDF + eBook JPG into `output/`. Confirm the spine-text gate printed (only draws spine text if it clears KDP's per-fold gap).

- [ ] **Step 4: Create the SLUG-named eBook cover copy for the EPUB build** (Book 1 needed this — the EPUB build expects a SLUG-prefixed filename):

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav/output
ls CWI-PartC-CodeNav-Cover-eBook-final.jpg 2>/dev/null || cp CWI-PartC-CodeNav*eBook*.jpg CWI-PartC-CodeNav-Cover-eBook-final.jpg 2>/dev/null || true
```
Then re-run `python3 generate_book.py --epub` and confirm the EPUB embeds the cover with no filename warning.

- [ ] **Step 5: Eyeball the generated cover** — verify no text in KDP's bottom-right barcode zone of the back panel, series footer reads "BOOK 3", both code names present on front, title/subtitle correct, no template/placeholder text. (KDP auto-overlays its own barcode; just keep that corner clear — never draw a white block.)

- [ ] **Step 6: Report task complete for user commit.**

---

### Task 15: SME punchlist finalize + handoff

**Files:**
- Modify: `SME-PUNCHLIST.md`

- [ ] **Step 1: Sweep every `[VERIFY]` tag into `SME-PUNCHLIST.md`**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-03-CodeNav
grep -rnoE '.{0,70}\[VERIFY\].{0,40}' manuscript/ | sort
```
For each hit, ensure a corresponding row exists in `SME-PUNCHLIST.md` (claim/location, chapter, why, source-to-confirm, cleared=No). Every real D1.1/API 1104 clause/table/figure location cited in Ch 10–15 and the sim exams MUST be an explicit checkable row — these are the make-or-break accuracy items.

- [ ] **Step 2: Write the handoff summary** at the top of `SME-PUNCHLIST.md`: total items, total `[VERIFY]` count, the hard-rule attestation (no code text reproduced; locations only), and the explicit gate: **do not publish until every clause-location row is cleared by a CWI/SME.**

- [ ] **Step 3: Final report to user** — book is draft-complete and build-clean; list artifacts in `output/`, the item total, the `[VERIFY]` count, and that it is **gated on SME review before any KDP upload** (clause-location accuracy is the critical risk). Note KDP-LISTING.md keywords/categories still tagged `[VERIFY market]`. (No git commit; user commits.)

---

## Self-Review

**1. Spec coverage:**
- Decision record / hybrid rationale (spec §1) → framing in Task 6 + CONTENT-OUTLINE (Task 2). ✓
- HARD RULE / copyright apparatus (spec §2) → Global Constraints + copyright scans in Tasks 4, 7, 9, 11, 13; original Practice Clause Set in Task 11; disclaimers in Task 3. ✓
- Architecture Approach A (spec §3) → Task order maps Part 1 (Tasks 3–5), Part 2 (Task 6), Part 3 (Tasks 7–8), Part 4 (Tasks 9–10), reference (Task 11), Part 5 (Task 12). ✓
- Scope & content targets ~600 / ~300–340pp (spec §4) → per-chapter budget table (sums to 600); item-count verifies each task; whole-book tally in Task 13. ✓
- Build & tooling clone from Book 2 (spec §5) → Task 1; no `format_cover.py` (Global Constraints). ✓
- Pricing & listing (spec §6) → Task 2 Step 3 ($41.99 / $9.99). ✓
- Gates before publish (spec §7) → copyright scan (Task 13), key-balance (Task 13), KDP-LISTING (Task 2), cover (Task 14), SME punchlist (Task 15). ✓
- Out of scope (spec §8) → no ASME/niche tracks (Task 6 one paragraph only), no reproduced text, no combo edition, no Book 4, no publish/upload. ✓

**2. Placeholder scan:** No "TBD/TODO/implement later." Each content task specifies exact files, item targets, format, and a build+verify command. (This is a content-authoring plan, so "complete code" maps to exact templates/conventions + build/verify commands rather than pre-written prose — the ~600 items are the deliverable of execution.)

**3. Type/name consistency:** `SLUG=CWI-PartC-CodeNav`, `AUTHOR=Cole Brandt`, folder `Book-03-CodeNav`, and the 21 `CHAPTER_ORDER` filenames are identical across the Task 1 list, the File Structure block, the per-task filenames, and the verify greps. Practice Clause Set values are single-sourced in Task 11's VALUES-INDEX and referenced by Tasks 8, 10, 12. Real clause locations are consistently `[VERIFY]`-tagged from Task 7 onward and swept in Task 15. ✓
```
