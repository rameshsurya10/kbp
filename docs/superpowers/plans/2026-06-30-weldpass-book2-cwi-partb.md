# WeldPass Book 2 — CWI Part B (Practical Inspection + Full Simulated Exams) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a print- and Kindle-ready CWI Part B practical-inspection study guide (~130–150pp, ~500 practice items, 3 full simulated exams), copyright-clean, gated for SME review before publish.

**Architecture:** Reuse Book 1's proven Markdown→pandoc→WeasyPrint pipeline verbatim (copy 4 scripts + CSS, edit header constants only). Each manuscript chapter is one `.md` file carrying drafting scaffolding and `[VERIFY]` tags; the build script strips scaffolding and leaves `[VERIFY]` visible until an SME pass clears it. Content follows the locked teach→drill→simulate arc (Approach C).

**Tech Stack:** Python 3, pandoc 3.x (vendored under sibling kbp books' `pandoc-temp/`), WeasyPrint, Pillow (cover). Markdown manuscript. No new dependencies.

## Global Constraints

- **HARD RULE — zero copyright reproduction:** No AWS D1.1, A2.4, A3.0, ASME, API text; **no reproduction or clause-for-clause paraphrase of the AWS Book of Specifications (BOS)**. Every spec value, acceptance criterion, specimen, gauge diagram, and report form is **original**. Reference standards by name/purpose only.
- **AWS disclaimer required** in front matter: "not affiliated with, authorized by, endorsed by, or sponsored by the American Welding Society (AWS)."
- **`[VERIFY]` discipline:** every specific factual number (gauge tolerances, exam timing, question counts, scoring rules, vision/recert figures) carries an inline `[VERIFY]` tag, left in the build until SME clearance.
- **Author / pen name:** `Cole Brandt` (exact string, same as Book 1).
- **Trim:** 6 × 9 in. **Reading level:** Grade 8–10 technical.
- **Slug:** `CWI-PartB-Practical`. **Book folder:** `WeldPass-CWI/Book-02-Practical/`.
- **Publish position:** Book 2 of 3 (Part C becomes Book 3).
- **Item target:** ~500 total per the outline; per-chapter targets are stated in each task.
- **MCQ format:** `**Qn.** stem` then four option lines `A. ` `B. ` `C. ` `D. ` (no "all/none of the above"); answer key as `**Qn: X** one-line rationale`. Vary the correct-letter spread.
- **Teaching beat format:** four beats per section — `**what it is.**` / `**why it matters.**` / `**on the test.**` / `**memory hook.**`.
- **Page breaks:** literal `\newpage` lines (converted to page breaks at build).
- **Drafting scaffolding:** each chapter opens with a `<!-- drafting-notes ... -->` block (stripped at build).
- **Git:** the user commits manually in the kbp repo. **Do NOT run `git add`/`git commit`.** Where a step below says "commit," instead pause and report the task complete for the user to commit.
- **No publish/upload** actions anywhere in this plan. SME gate first.

---

## File Structure

All paths under `WeldPass-CWI/Book-02-Practical/`:

- `generate_book.py` — build script (copied from Book 1; constants edited).
- `compose_cover.py`, `compose_paperback.py` — cover pipeline (copied; constants edited).
- `kdp_style.css` (+ `kindle_style.css` if present in Book 1) — copied unchanged.
- `CONTENT-OUTLINE.md` — book-specific outline + question budget.
- `KDP-LISTING.md` — title/subtitle/description/keywords/categories draft.
- `SME-PUNCHLIST.md` — running list of `[VERIFY]` claims for expert sign-off.
- `manuscript/` — one `.md` per outline row (see Task list).
- `output/` — generated artifacts (created by build).
- `cover/` — user-supplied text-free front photo input.

Plus one cross-book edit: `WeldPass-CWI/Book-01-Fundamentals/manuscript/99-back-matter.md` (renumber cross-sell).

---

### Task 1: Scaffold folder + tooling, verify pipeline

**Files:**
- Create: `WeldPass-CWI/Book-02-Practical/` (dir), `manuscript/`, `cover/`, `output/`
- Create (copy): `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `kdp_style.css`, `kindle_style.css` (if exists)
- Create: `manuscript/00-front-matter.md` (stub for smoke), `manuscript/01-partb-at-a-glance.md` (stub for smoke)

**Interfaces:**
- Produces: a runnable `generate_book.py` whose `SLUG="CWI-PartB-Practical"`, `AUTHOR="Cole Brandt"`, `TITLE`/`CHAPTER_ORDER`/`SMOKE_ORDER` updated for this book.

- [ ] **Step 1: Copy the book folder skeleton + tooling**

```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI
mkdir -p Book-02-Practical/manuscript Book-02-Practical/cover Book-02-Practical/output
cd Book-02-Practical
cp ../Book-01-Fundamentals/generate_book.py .
cp ../Book-01-Fundamentals/compose_cover.py .
cp ../Book-01-Fundamentals/compose_paperback.py .
cp ../Book-01-Fundamentals/kdp_style.css .
cp ../Book-01-Fundamentals/kindle_style.css . 2>/dev/null || true
```

- [ ] **Step 2: Edit `generate_book.py` header constants**

Set:
```python
TITLE = "CWI Exam Study Guide 2026: Part B Practical Inspection"
AUTHOR = "Cole Brandt"
SLUG = "CWI-PartB-Practical"
```
Replace `CHAPTER_ORDER` with the full Book 2 order:
```python
CHAPTER_ORDER = [
    "00-front-matter.md",
    "01-partb-at-a-glance.md",
    "02-inspection-tools.md",
    "03-reading-replicas.md",
    "04-dimensional-measurement.md",
    "04b-mixed-review-1.md",
    "05-working-the-spec.md",
    "06-report-forms.md",
    "06b-mixed-review-2.md",
    "07-specimen-scenarios.md",
    "08-traps-and-timing.md",
    "20-sample-spec-book.md",
    "21-sim-exam-1.md",
    "22-sim-exam-2.md",
    "23-sim-exam-3.md",
    "24-rapid-fire-drill.md",
    "99-back-matter.md",
]
SMOKE_ORDER = [
    "00-front-matter.md",
    "01-partb-at-a-glance.md",
]
```

- [ ] **Step 3: Write a minimal front-matter + Ch 1 stub** so the smoke build has input. Put a one-line `# Title` in `00-front-matter.md` and a `# Chapter 1` heading + one `**Q1.**`/A–D block in `01-partb-at-a-glance.md`. (These are replaced wholesale in Tasks 3.)

- [ ] **Step 4: Run the smoke build to verify the pipeline resolves pandoc + WeasyPrint**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical
python3 generate_book.py --smoke
```
Expected: prints `pandoc: <path>`, writes `output/CWI-PartB-Practical-smoke.html` and `...-smoke.pdf` (or the `-KDP-smoke.pdf` name used by Book 1's script) with no traceback. If pandoc isn't found, confirm a sibling book's `pandoc-temp/` exists (the `find_pandoc()` candidate list already reaches into CDL/PTCB books).

- [ ] **Step 5: Report task complete for user commit** (do not git commit). Suggested message: `chore(weldpass): scaffold Book 2 Part B folder + tooling`.

---

### Task 2: Planning docs (outline, listing, punchlist)

**Files:**
- Create: `CONTENT-OUTLINE.md`, `KDP-LISTING.md`, `SME-PUNCHLIST.md`

**Interfaces:**
- Produces: `CONTENT-OUTLINE.md` (canonical per-chapter item budget the drafting tasks build against); `SME-PUNCHLIST.md` (the `[VERIFY]` registry later tasks append to).

- [ ] **Step 1: Write `CONTENT-OUTLINE.md`** mirroring Book 1's outline doc structure. Include: series/positioning header (Book 2 of 3), the HARD RULE block, the reading-order table (copy the outline from the design spec §5 verbatim, including per-chapter item targets), the four-beat teaching format, and the total item target (~500).

- [ ] **Step 2: Write `SME-PUNCHLIST.md`** with a header explaining the gate, and an empty checklist table with columns: `Claim / number | Chapter | Why it needs verifying | Source to confirm | Cleared?`. Seed it with the known high-risk categories: Part B question count, time limit, passing score, gauge tolerance values, vision requirement, replica/specimen kit contents.

- [ ] **Step 3: Write `KDP-LISTING.md`** scaffold: title, subtitle, 7 keyword slots (placeholder, `[VERIFY market]`), 3 category slots, and a description draft slot. Mark unconfirmed market choices `[VERIFY]`.

- [ ] **Step 4: Verify** the outline's per-chapter targets sum to ~500:

Run:
```bash
grep -oE '\| [0-9]+ \|' CONTENT-OUTLINE.md | grep -oE '[0-9]+' | paste -sd+ | bc
```
Expected: a number in the 480–520 range.

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 3: Front matter + Chapter 1 (Part B at a glance)

**Files:**
- Create/replace: `manuscript/00-front-matter.md`, `manuscript/01-partb-at-a-glance.md`

**Interfaces:**
- Consumes: build pipeline from Task 1.
- Produces: front matter establishing title/disclaimer/study-plan; Ch 1 = 10 drill items.

- [ ] **Step 1: Write `00-front-matter.md`** following Book 1's structure exactly (title page, copyright, "Important notice" disclaimer, "How to use", study plan). Adapt copy for Part B: closed-book → open-book/practical; four beats; mention the 3 simulated exams. Keep the AWS non-affiliation and no-code-reproduction paragraphs verbatim in intent. Open with a `<!-- drafting-notes -->` block.

- [ ] **Step 2: Write `01-partb-at-a-glance.md`** — teaching section(s) covering: what Part B is, the inspection kit/replicas, the supplied Book of Specifications (described, never reproduced), scoring, and timing. Every specific number gets `[VERIFY]`. End with a 10-item drill + answer key. Use the locked MCQ format.

- [ ] **Step 3: Smoke-build and verify both files render**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py --smoke
```
Expected: no traceback; smoke PDF/HTML regenerated.

- [ ] **Step 4: Verify Ch 1 item count + disclaimer present**

Run:
```bash
grep -c '^\*\*Q[0-9]' manuscript/01-partb-at-a-glance.md   # expect 10
grep -ci 'not affiliated' manuscript/00-front-matter.md     # expect >=1
```
Expected: `10` and `>=1`.

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 4: Chapter 2 (inspection tools) + Chapter 3 (reading replicas)

**Files:**
- Create: `manuscript/02-inspection-tools.md` (target 30 items), `manuscript/03-reading-replicas.md` (target 35 items)

**Interfaces:**
- Produces: gauge-mastery + discontinuity-recognition chapters; original gauge descriptions (no copied diagrams).

- [ ] **Step 1: Write `02-inspection-tools.md`** — one teaching subsection per tool: fillet weld gauges (leg/throat/convexity), Hi-Lo gauge (misalignment/reinforcement), undercut/V-WAC gauge, bridge cam gauge, calipers/rule, 10× loupe + flashlight. Each uses the four beats. Describe how to read each gauge in original words; any diagram described textually or as an original figure. `[VERIFY]` on every tolerance/measurement figure. 30-item drill + key.

- [ ] **Step 2: Write `03-reading-replicas.md`** — recognizing discontinuities on specimens: porosity, undercut, overlap, cracks, incomplete fusion/penetration, underfill, excess reinforcement. Four beats each; emphasize what's visible vs. measurable. 35-item drill + key.

- [ ] **Step 3: Partial-build to confirm both chapters compile.** Temporarily nothing else needed — run the smoke after adding these two to `SMOKE_ORDER` OR run the full build (missing files are skipped with a warning):

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py --pdf
```
Expected: warnings for not-yet-written chapters, no traceback, `output/CWI-PartB-Practical-KDP.pdf` written.

- [ ] **Step 4: Verify item counts + copyright sanity scan**

Run:
```bash
grep -c '^\*\*Q[0-9]' manuscript/02-inspection-tools.md    # expect 30
grep -c '^\*\*Q[0-9]' manuscript/03-reading-replicas.md     # expect 35
grep -niE 'AWS D1\.1 (table|clause|section [0-9])|per AWS D1\.1, ' manuscript/02-inspection-tools.md manuscript/03-reading-replicas.md   # expect NO matches (no clause citations)
```
Expected: `30`, `35`, and no copyright-citation matches.

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 5: Chapter 4 (dimensional measurement) + Mixed Review 1

**Files:**
- Create: `manuscript/04-dimensional-measurement.md` (target 35), `manuscript/04b-mixed-review-1.md` (target 20)

- [ ] **Step 1: Write `04-dimensional-measurement.md`** — measuring leg, throat, reinforcement height, misalignment/Hi-Lo, undercut depth; the measure-then-record workflow; reading each gauge to a value. Four beats. Include 3–5 worked measurement examples with original numbers. 35-item drill + key. `[VERIFY]` on any stated acceptance value.

- [ ] **Step 2: Write `04b-mixed-review-1.md`** — 20 mixed MCQs spanning Ch 1–4, with a header note ("Mixed Review 1 — Chapters 1–4"). Answer key with rationales.

- [ ] **Step 3: Build + verify counts**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py --pdf
grep -c '^\*\*Q[0-9]' manuscript/04-dimensional-measurement.md   # expect 35
grep -c '^\*\*Q[0-9]' manuscript/04b-mixed-review-1.md            # expect 20
```
Expected: build OK, `35`, `20`.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 6: Chapter 5 (working the spec) + Chapter 6 (report forms) + Mixed Review 2

**Files:**
- Create: `manuscript/05-working-the-spec.md` (target 25), `manuscript/06-report-forms.md` (target 25), `manuscript/06b-mixed-review-2.md` (target 20)

- [ ] **Step 1: Write `05-working-the-spec.md`** — method for working a specification fast under time: how a spec is organized, finding the governing acceptance criterion, reading a clause without getting lost. Teach against the book's **own original** sample spec (forward-reference `20-sample-spec-book.md`). Four beats. 25-item drill + key.

- [ ] **Step 2: Write `06-report-forms.md`** — filling an inspection report: recording measurements, plotting indications, the accept/reject decision logic, common entry errors. Use an **original** report-form layout (described/tabulated, not copied). 25-item drill + key.

- [ ] **Step 3: Write `06b-mixed-review-2.md`** — 20 mixed MCQs spanning Ch 5–6. Answer key.

- [ ] **Step 4: Build + verify counts**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py --pdf
for f in 05-working-the-spec 06-report-forms 06b-mixed-review-2; do echo -n "$f "; grep -c '^\*\*Q[0-9]' manuscript/$f.md; done
```
Expected: build OK; counts `25`, `25`, `20`.

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 7: Chapter 7 (specimen scenarios) + Chapter 8 (traps & timing)

**Files:**
- Create: `manuscript/07-specimen-scenarios.md` (target 60), `manuscript/08-traps-and-timing.md` (target 20)

**Interfaces:**
- Consumes: tools (Ch 2), measurement (Ch 4), report logic (Ch 6), the sample spec (Ch 20, written next task — use placeholder acceptance values now, reconcile in Task 8 of build / Task 12 QA).

- [ ] **Step 1: Write `07-specimen-scenarios.md`** — 60 original "measure-then-judge" problems. Each scenario gives a short specimen description + a set of measured readings (original numbers) and asks accept/reject or which discontinuity governs, against the book's sample acceptance values. Group in blocks of ~10 with answer keys carrying worked reasoning. Keep all acceptance values consistent with `20-sample-spec-book.md`.

- [ ] **Step 2: Write `08-traps-and-timing.md`** — common Part B traps (misreading a gauge, wrong acceptance column, units), time-management tactics, tie-breaker strategy. Four beats. 20-item drill + key.

- [ ] **Step 3: Build + verify counts**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py --pdf
grep -c '^\*\*Q[0-9]' manuscript/07-specimen-scenarios.md   # expect 60
grep -c '^\*\*Q[0-9]' manuscript/08-traps-and-timing.md      # expect 20
```
Expected: build OK; `60`, `20`.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 8: Chapter 20 — original sample Book of Specifications

**Files:**
- Create: `manuscript/20-sample-spec-book.md` (reference section, no drill)

**Interfaces:**
- Produces: the canonical original acceptance values that Ch 5, 7, and the simulated exams (Task 9) all reference. **This is the single source of truth for every acceptance number in the book.**

- [ ] **Step 1: Write `20-sample-spec-book.md`** — a fully **original** miniature specification: a named-but-fictional spec ("WeldPass Sample Specification, Rev. A"), with original acceptance criteria tables for the discontinuities the book tests (porosity, undercut, reinforcement, fillet leg/throat, misalignment, cracks). State explicitly in-text that it is a teaching fiction, not any real code or the AWS BOS. Numbers are invented for teaching and internally consistent.

- [ ] **Step 2: Reconcile** Ch 5 and Ch 7 references against these values (fix any mismatched numbers introduced as placeholders in Task 7).

- [ ] **Step 3: Build + copyright/consistency scan**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py --pdf
grep -niE 'book of specifications.*(reproduc|copy)|AWS D1\.1 section [0-9]' manuscript/20-sample-spec-book.md   # expect NO matches
grep -ci 'original|teaching|not.*(AWS|real code)' manuscript/20-sample-spec-book.md   # expect >=1 (disclaimer present)
```
Expected: build OK; no banned matches; disclaimer present.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 9: Simulated Part B Exams 1–3

**Files:**
- Create: `manuscript/21-sim-exam-1.md`, `manuscript/22-sim-exam-2.md`, `manuscript/23-sim-exam-3.md` (~46 items each)

**Interfaces:**
- Consumes: `20-sample-spec-book.md` acceptance values (all judgments reference them).

- [ ] **Step 1: Write the three exams** — each a timed, mixed simulation (~46 items) blending tool-reading, specimen-judgment, and spec-lookup questions, drawing acceptance values from the sample spec book. Each opens with timing instructions and ends with its own answer key + worked rationales. Vary content across the three so they're independent rehearsals.

- [ ] **Step 2: Build + verify counts**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py --pdf
for f in 21-sim-exam-1 22-sim-exam-2 23-sim-exam-3; do echo -n "$f "; grep -c '^\*\*Q[0-9]' manuscript/$f.md; done
```
Expected: build OK; each count `40–50` (target ~46).

- [ ] **Step 3: Report task complete for user commit.**

---

### Task 10: Rapid-fire drill + back matter

**Files:**
- Create: `manuscript/24-rapid-fire-drill.md` (target 60), `manuscript/99-back-matter.md`

- [ ] **Step 1: Write `24-rapid-fire-drill.md`** — 60 one-line recall items in the flashcard format (`**1. Question?**` ... answer). Last-night cram tone.

- [ ] **Step 2: Write `99-back-matter.md`** — glossary, Part B exam-day checklist, cross-sell forward to **Book 3 (Part C: Code-Book Navigation)** and back to **Book 1 (Part A)**, "A Small Favor" review ask, about-the-author (pen name `Cole Brandt`). Mirror Book 1's back-matter sections.

- [ ] **Step 3: Build + verify**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py --pdf
grep -cE '^\*\*[0-9]+\.' manuscript/24-rapid-fire-drill.md   # expect ~60
grep -ci 'Part C\|Book 3' manuscript/99-back-matter.md        # expect >=1
```
Expected: build OK; `~60`; cross-sell present.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 11: Renumber Book 1 back-matter cross-sell

**Files:**
- Modify: `WeldPass-CWI/Book-01-Fundamentals/manuscript/99-back-matter.md` (the "Keep Going — The WeldPass CWI Series" section, ~lines 113–131)

- [ ] **Step 1: Edit the cross-sell** so **Book 2 = Part B (Practical Inspection + Simulated Exams)** and **Book 3 = Part C (Code-Book Navigation)**. Swap the two paragraph descriptions and their "Book 2/Book 3" labels accordingly. Keep the "(teaches navigation only; reproduces no code)" caveat on the Part C paragraph.

- [ ] **Step 2: Verify the swap**

Run:
```bash
grep -nE 'Book 2 — CWI Part [BC]|Book 3 — CWI Part [BC]' WeldPass-CWI/Book-01-Fundamentals/manuscript/99-back-matter.md
```
Expected: `Book 2 — CWI Part B ...` and `Book 3 — CWI Part C ...`.

- [ ] **Step 3: Rebuild Book 1 so its output reflects the renumber** (optional but recommended; Book 1 is pre-publish):

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-01-Fundamentals && python3 generate_book.py --pdf
```
Expected: build OK.

- [ ] **Step 4: Report task complete for user commit.**

---

### Task 12: Full build + whole-book QA gate

**Files:**
- No new files; produces `output/` artifacts.

- [ ] **Step 1: Full build (PDF + EPUB + DOCX + HTML)**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 generate_book.py
```
Expected: writes `CWI-PartB-Practical-KDP.pdf`, `-Kindle.epub`, `-Kindle.docx`, `.html` with no traceback and no missing-file warnings (all chapters present).

- [ ] **Step 2: Whole-book item-count tally**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical
grep -rcE '^\*\*Q[0-9]|^\*\*[0-9]+\.' manuscript/ | awk -F: '{s+=$2} END{print "total items:", s}'
```
Expected: `total items: ~500` (480–520 acceptable).

- [ ] **Step 3: Copyright scan across the whole manuscript**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical
grep -rniE 'per AWS D1\.1,|AWS D1\.1 (table|clause|figure|section [0-9])|reproduced (from|with permission)|book of specifications.*(reproduc|verbatim)' manuscript/
```
Expected: **no matches.** Any hit must be rewritten to original wording before proceeding.

- [ ] **Step 4: Confirm `[VERIFY]` tags are still present (gate not prematurely cleared)**

Run:
```bash
grep -rc '\[VERIFY\]' manuscript/ | awk -F: '{s+=$2} END{print "VERIFY tags:", s}'
```
Expected: a positive number (these are cleared only at SME sign-off, not here).

- [ ] **Step 5: Page-count check for cover spine** — open the KDP PDF and note the page count; record it for `compose_cover.py` `PAGE_COUNT` in Task 13.

- [ ] **Step 6: Report task complete for user commit.**

---

### Task 13: Cover

**Files:**
- Modify: `compose_cover.py` (constants), optionally `compose_paperback.py`
- Input: `cover/` text-free front photo (user-supplied — a weld-inspection / gauge close-up, no embedded text)

**Interfaces:**
- Consumes: final interior page count from Task 12 Step 5.

- [ ] **Step 1: Confirm the front photo input exists.** If the user has not supplied a text-free front image, pause and request it (the script composites live text over a text-free photo — same constraint that caused prior KDP cover rejections). Do not proceed without it.

- [ ] **Step 2: Edit `compose_cover.py` constants** — set `PAGE_COUNT` to the Task 12 page count, update title/subtitle text to "Part B Practical Inspection", series footer to `THE WELDPASS CWI STUDY SERIES    ·    BOOK 2`, point the front-photo load at the supplied `cover/` image, and pick a distinct cover color from Book 1 (Book 1 is gunmetal-charcoal; choose a different but on-brand tone).

- [ ] **Step 3: Build the cover**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical && python3 compose_cover.py
```
Expected: prints `wrap: <WxH>  spine: <N>px ...`; writes the wrap PDF + eBook JPG into `output/`. Confirm the spine-text gate printed (only draws spine text if it clears KDP's per-fold gap).

- [ ] **Step 4: Eyeball the generated cover** — verify no text in KDP's bottom-right barcode zone of the back panel, series footer reads "BOOK 2", title/subtitle correct, no template/placeholder text. (Per memory: KDP auto-overlays its own barcode; just keep that corner clear.)

- [ ] **Step 5: Report task complete for user commit.**

---

### Task 14: SME punchlist finalize + handoff

**Files:**
- Modify: `SME-PUNCHLIST.md`

- [ ] **Step 1: Sweep every `[VERIFY]` tag into `SME-PUNCHLIST.md`**

Run:
```bash
cd /home/development1/Desktop/kbp/WeldPass-CWI/Book-02-Practical
grep -rnoE '.{0,60}\[VERIFY\].{0,60}' manuscript/ | sort
```
For each hit, ensure there's a corresponding row in `SME-PUNCHLIST.md` (claim, chapter, why, source-to-confirm, cleared=No).

- [ ] **Step 2: Write the handoff summary** at the top of `SME-PUNCHLIST.md`: total items, total `[VERIFY]` count, the hard-rule attestation (no code/BOS reproduced), and the explicit gate: **do not publish until every row is cleared.**

- [ ] **Step 3: Final report to user** — book is draft-complete and build-clean; list artifacts in `output/`, the `[VERIFY]` count, and that it is **gated on SME review before any KDP upload.** (No git commit; user commits.)

---

## Self-Review

**1. Spec coverage:**
- Purpose / framing (spec §1, §4) → Tasks 3–10 (content), architecture reused in Task 1. ✓
- Hard rule / copyright (spec §2) → Global Constraints + copyright scans in Tasks 4, 8, 12. ✓
- Scope decisions (spec §3) → constants in Task 1, framing in content tasks. ✓
- Content outline (spec §5) → Tasks 3–10 one-to-one with outline rows. ✓
- Tooling reuse (spec §6) → Task 1. ✓
- Data flow / build (spec §7) → Tasks 1, 12. ✓
- Error handling / `[VERIFY]` / SME gate (spec §8) → Global Constraints + Tasks 12, 14. ✓
- Renumber side task (spec §9) → Task 11. ✓
- Out of scope (spec §10) → no publish/upload tasks; no physical tools; no Part C content. ✓
- Build sequence (spec §11) → Task order matches. ✓
- Git note (spec §12) → Global Constraints (no agent commits). ✓

**2. Placeholder scan:** No "TBD/TODO/implement later." Content tasks specify exact files, item targets, format, and a verify command each. (Note: this is a content-authoring plan, so "complete code" maps to exact templates/conventions + build/verify commands rather than full prose — the ~500 items are the *deliverable* of execution, not pre-written in the plan.)

**3. Type/name consistency:** `SLUG=CWI-PartB-Practical`, `AUTHOR=Cole Brandt`, folder `Book-02-Practical`, and the 17 `CHAPTER_ORDER` filenames are identical everywhere they appear (Task 1 list ↔ per-task filenames ↔ verify greps). Sample-spec acceptance values are single-sourced in Task 8 and referenced by Tasks 7 and 9. ✓
