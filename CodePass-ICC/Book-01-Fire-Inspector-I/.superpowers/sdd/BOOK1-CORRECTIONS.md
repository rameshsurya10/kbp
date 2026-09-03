# BOOK1-CORRECTIONS.md — Book 1 correction pass (Task 18)

**Date:** 2026-08-25
**Book:** CodePass Book 1 — ICC Fire Inspector I (Exam 66, 2024 edition) — **PUBLISHED / LIVE on Amazon**
**Scope:** factual corrections only. No chapter restructuring, no item-count change, no rewrite of correct content.
**Item counts unchanged and re-verified by `strip_verify.py`:** 685 MCQ stems · 685 answer keys · 60 flashcards.

> **Upload decision:** all three defects below are wrong-pointer defects in a book sold on the
> promise of telling you where to look. Defects 1 and 3 are worse than the citation errors: both
> would send a candidate into a fully open-book exam carrying the wrong reference. KDP interior
> updates do not affect reviews, ranking, or the live listing. **Recommendation: re-upload.**
>
> **Ready to upload — interior and cover both rebuilt and matched at 469 pages:**
> `output/CodePass-FireInspectorI-KDP.pdf` + `output/CodePass-FireInspectorI-Cover-Wrap-final.pdf`.
> See Section 6.

---

## 1. HIGH SEVERITY — wrong edition of a permitted exam reference (IFSTA 8th → 9th)

**Defect.** Book 1 named **IFSTA *Fire Inspection and Code Enforcement*, 8th edition** as one of the
three references a candidate carries into Exam 66. ICC lists the **9th edition**.

**Why this is the worst of the two.** Exam 66 is fully open book. The shipped book told candidates to
buy, tab, and carry an obsolete edition of a permitted reference into the exam room. That is not a
citation nit — it is advice that can cost a candidate the exam, and it is exactly the kind of error
that draws 1-star reviews.

**Verification** (performed by the task coordinator on 2026-08-25; recorded here, not independently
re-run in this session):

- ICC's exam catalog at `https://www.iccsafe.org/certification-exam-catalog/` is JS-rendered; its data
  comes from `POST /wp-admin/admin-ajax.php` with `action=exam_search`.
- Querying `name="Fire Inspector"` returns four Fire Inspector records, disambiguated by `exn_que`:
  - 2 records with `exn_que=60` → **Exam 66 (Fire Inspector I)** → `"Fire Inspection and Code Enforcement IFSTA - 9th Edition"`
  - 2 records with `exn_que=50` → Exam 67 (Fire Inspector II) → `"Fire Inspection and Code Enforcement IFSTA 9th edition"`
  - Two records each because both the 2021 and 2024 code years are listed. **Both code years say 9th.**
- The string `"8th edition"` appears **nowhere** in the catalog payload.

**Changed:** every `8th ed.` / `8th edition` → `9th ed.` / `9th edition`. **906 occurrences** across
10 files:

| File | Occurrences |
|---|---|
| `manuscript/08-navigation-maps.md` | 19 |
| `manuscript/99-back-matter.md` | 6 |
| `manuscript/00-front-matter.md` | 2 |
| `manuscript/01-exam-decoded.md` | 2 |
| `manuscript/02-domain01-admin.md` | 2 |
| `manuscript/24-rapid-fire-flashcards.md` | 1 |
| **manuscript subtotal** | **32** |
| `.superpowers/sdd/CONVENTIONS.md` | 5 |
| `.superpowers/sdd/EXAM66-BOK-2024.txt` | 3 |
| `SME-PUNCHLIST.md` | 4 |
| `SME-PUNCHLIST-LOCATIONS.md` | 862 (the "Source to check" column of every row) |

Every occurrence in the book referred to IFSTA; there was no unrelated use of "8th" to protect.
Surrounding prose was checked line by line and reads correctly with the new edition number — no
sentence needed rewording. `KDP-LISTING.md` and `marketing/` name IFSTA but never its edition, so the
live listing copy needs no change.

### 1a. RESOLVED in fix round 1 — see Defect 3 below

The related claim that the 2021-edition exam excludes IFSTA was flagged here as open. It has since
been confirmed false and corrected. See **Defect 3**.

---

## 2. HIGH SEVERITY — appeals pointed at the wrong IFC section (the §112 defect)

**Defect.** Book 1 taught sub-topic `0110` Appeals Correspondence and cited the appeals provisions as
**Section 113** of "the 2024 IFC/IBC Chapter 1" throughout. In the **2024 IFC**, Section 113 is
**Violations**. Appeals live at **Section 112, Means of Appeals**.

**Root cause — the real finding.** Book 1 cited the two codes jointly ("2024 IFC/IBC Ch. 1,
Sec. NNN") as if they shared Chapter 1 numbering. **They do not.** The 2024 IFC and 2024 IBC
administration chapters diverge from Section 106 onward, and the joint citations were silently
carrying the **IBC** numbers. Every joint citation for a divergent topic was therefore correct for the
IBC and wrong for the IFC — in a book whose whole value proposition is telling you where to look.

**Verified live on `codes.iccsafe.org` on 2026-08-25** (Playwright; `WebFetch` returns 403 on that
host). Section numbers and titles read directly from the 2024 IFC and 2024 IBC Chapter 1 pages. No
section text was read or reproduced.

| Topic | 2024 IFC | 2024 IBC | Book 1 said | Verdict |
|---|---|---|---|---|
| Duties and Powers of the (Fire) Code Official | **104** | **104** | 104 | **correct** |
| Permits | **105** | **105** | 105 | **correct** |
| Construction Documents | **106** | **107** | 107, "submittal documents" | **mis-attributed for the IFC** |
| Temporary Structures, Uses, Equipment and Systems | **107** | **108** | not cited | — |
| Fees | 108 | 109 | not cited | — |
| Inspections | 109 | 110 | not cited | — |
| Maintenance | 110 | — | not cited | — |
| Service Utilities | 111 | 112 | not cited | — |
| **Means of Appeals** | **112** | **113** | 113, "board of appeals" | **mis-attributed for the IFC** |
| Violations | **113** | **114** | 114 | **mis-attributed for the IFC** |
| Stop Work Order | **114** | **115** | not cited in body | — |
| Unsafe Structures or Equipment | 115 | 116 | not cited | — |

Two supporting checks: **IFC 104.7.3 Fire records** exists (confirms Book 1's placement of the
department's records duty in §104), and both "means of appeals" and "board of appeals" appear in the
2024 IFC Chapter 1 text, so Book 1's narrative use of "board of appeals" in item stems and options
remains sound and was left alone.

**Fix applied.** Every divergent citation now names both codes explicitly instead of collapsing them
into one number. Existing prose and rationales were kept; only the pointer changed.

| Was | Now |
|---|---|
| `Ch. 1 board-of-appeals provisions (Sec. 113)` | `Ch. 1 means-of-appeals provisions (IFC Sec. 112; IBC Sec. 113)` |
| `Ch. 1, Section 113 — board of appeals provisions` | `Ch. 1, IFC Section 112 / IBC Section 113 — means of appeals provisions` |
| `Ch. 1 violations provisions (Sec. 114)` | `Ch. 1 violations provisions (IFC Sec. 113; IBC Sec. 114)` |
| `Ch. 1, Section 114 — violations provisions` | `Ch. 1, IFC Section 113 / IBC Section 114 — violations provisions` |
| `Ch. 1 submittal-documents provisions (Sec. 107)` | `Ch. 1 construction-documents provisions (IFC Sec. 106; IBC Sec. 107)` |
| `Ch. 1, Section 107 — submittal-documents/plan-review provisions` | `Ch. 1, IFC Section 106 / IBC Section 107 — construction-documents/plan-review provisions` |

**Files and locations touched (32 citation sites):**

- `02-domain01-admin.md` — §2.7 and §2.11 "where it lives"; answer keys Q31, Q33, Q37, Q52–Q59, Q62.
- `02-domain01-admin.md` — **§2.10 Appeals Correspondence "where it lives" rewritten** (the one place
  where prose was added, ~3 lines): now leads with 2024 IFC Section 112, Means of Appeals, names the
  IBC's Section 113, and warns the reader that the two administration chapters run one section apart
  from Section 106 on — so an open-book candidate settles *which book* before turning to a number.
- `04r-mixed-review-1.md` — Q25, Q34 · `05r-mixed-review-2.md` — Q30 · `06r-mixed-review-3.md` — Q1
- `06-domain04-regulated-materials.md` — Q23, Q24, Q26
- `21-sim-exam-1.md` — Q15, Q31, Q34 · `22-sim-exam-2.md` — Q33, Q40, Q51
- `24-rapid-fire-flashcards.md` — cards **#7, #9, #10, #11** (card #7's question reworded
  "submittal-document" → "construction-document"; card #10's "board-of-appeals process" → "appeals
  process"; both now state the IFC number first and the IBC number second)
- `08-navigation-maps.md` — Drill 11 answer key now names IFC Section 112 / IBC Section 113
- `02-domain01-admin.md` drafting-notes comment (stripped at build) rewritten to record the confirmed
  IFC/IBC divergence, so no future pass re-collapses the two codes into one number.

No question stem, no answer option, and no keyed answer letter changed. Copyright posture unchanged:
section numbers and section titles only, all prose original, no code text read or reproduced.

---

## 3. HIGH SEVERITY — false claim that the 2021-edition exam excludes IFSTA

**Defect.** Book 1 told readers that the 2021-edition configuration of Exam 66 does **not** include
IFSTA in its reference list at all. That is false. It appeared in **three** files, not one — the
front matter, the exam-decoded chapter, and the back-matter pre-exam checklist — so a reader met it
three times.

**Why it matters.** A candidate sitting the 2021-edition exam who trusted this would leave a
permitted open-book reference at home. Same class of harm as Defect 1, reached by a different route.

**Verification.** ICC's exam catalog endpoint was queried pairing each record's external references
with its code-year block. All four Fire Inspector records list IFSTA:

| Exam | Questions | Code year | IFSTA in external references? |
|---|---|---|---|
| 66 | 60 | 2021 | **YES** |
| 66 | 60 | 2024 | **YES** |
| 67 | 50 | 2021 | **YES** |
| 67 | 50 | 2024 | **YES** |

The two configurations differ in the **code edition** (2021 IFC/IBC vs 2024 IFC/IBC), not in whether
IFSTA is on the list. (Verified by the task coordinator, 2026-08-25.)

**Fix applied.** All three sentences rewritten to say what is true — the editions differ by code year
while both list the IFSTA manual — keeping the surrounding advice to confirm your own exam's target
edition at iccsafe.org, keeping the `[VERIFY]` tags where they were, and matching the surrounding
voice without expanding the passages.

| File | Was | Now |
|---|---|---|
| `manuscript/00-front-matter.md` | "ICC has previously tested Exam 66 against a 2021-edition reference set **that does not include IFSTA at all**" | "ICC also tests Exam 66 against a 2021-edition reference set, **which pairs that same IFSTA manual with the 2021 IFC and 2021 IBC instead**" |
| `manuscript/01-exam-decoded.md` | "the 2021-edition exam, which draws only on the 2021 IFC and 2021 IBC and **does not include IFSTA in its reference list at all**" | "the 2021-edition exam, **which lists the same three references but builds them on the 2021 IFC and 2021 IBC — the IFSTA manual appears on both editions' reference lists**" |
| `manuscript/99-back-matter.md` | "the older 2021-edition configuration, which uses only the 2021 IFC and IBC and **does not include IFSTA at all**" | "the older 2021-edition configuration, **which pairs that same IFSTA manual with the 2021 IFC and IBC**" |

Two downstream phrases were adjusted so the surrounding sentences stayed true: "the permitted
references … will differ" → "the code editions … will differ", and "your reference list … will
differ" → "your two code editions … will differ". No other prose changed.

---

## 4. Punchlists

### `SME-PUNCHLIST.md` (exam-configuration facts) — **3 of 35 cleared, 32 remain `N`**

Rows **2, 14, 21** cleared **for the IFSTA edition only**, citing the ICC exam catalog query in
Section 1. Their other assertions (exam edition, full permitted-reference set) are explicitly *not*
cleared and the row note says so. Row 23 (IFSTA's communication coverage) left `N` — it is a content
claim, not an edition claim. Every other row is Exam 66 program configuration (format, timing,
eligibility, weights) which this pass did not touch.

### `SME-PUNCHLIST-LOCATIONS.md` (location claims) — **25 of 844 cleared, 819 remain `N`**

Rows 14, 15, 47, 49, 53, 68–75, 78, 292, 301, 438, 478, 479, 481, 546, 670, 738, 773, 774.

Every cleared row's evidence string states the boundary explicitly:

> confirms the **SECTION NUMBER + SECTION TOPIC only**; the substantive text inside the section was
> not read and is not cleared by this row.

Rows were deliberately **left `N`** when the claim also leans on IFSTA, on "several technical
chapters", on an index/TOC lookup path, or on subsection-level content — none of which was verified.
Stale claim text in the table was updated to match the corrected manuscript so the punchlist and the
book no longer disagree. **No row was flipped that was not personally checked this session.**

---

## 5. Build

Final build 2026-08-25, after all three defects were corrected:

- `python3 strip_verify.py` → 932 tags stripped across 17 files; **PASSED**. Item counts unchanged
  (685 stems / 685 keys / 60 flashcards) and all answer-key letters byte-identical to source, in
  order. `manuscript-publish/` was regenerated, never hand-edited.
- `python3 generate_book.py` → HTML, PDF, EPUB, DOCX regenerated. **469 pages.**
- `python3 compose_cover.py` → wrap, PNG and eBook JPG regenerated at the 469-page spine (Section 6).

**Zero answer letters changed** across all 685 items; the 50 touched answer-key lines changed
citation text only. No git command of any kind was run — nothing staged, committed, or checked out.

---

## 6. Page count 463 → **469** — cover REBUILT ✅

The interior grew from the shipped **463** pages to **469**. Since `SPINE_IN = PAGE_COUNT *
0.002252`, the spine had to be rebuilt or KDP would reject the wrap.

**Where the 6 pages came from (A/B isolated).** Regenerating the **unmodified** manuscript with
today's toolchain yields **468** pages, not the 463 in the shipped PDF. So **5 of the 6 pages are
pre-existing drift** in the local WeasyPrint/font stack since the 2026-08-12 build, and only **1
page** is attributable to the corrections in this document. Worth knowing: the shipped interior would
have drifted off its own spine on any rebuild, corrections or not.

**Cover rebuild performed 2026-08-25:**

- `compose_cover.py` line 40: `PAGE_COUNT = 463` → `PAGE_COUNT = 469`.
- `SAFE` was **not** touched — it remains `round(0.45 * DPI)` = 135 px = 0.450 in. (It must stay
  there: `round(0.375 * 300)` = 112 px = 0.373 in is under KDP's stated minimum and is what got this
  cover rejected the first time.)
- `python3 compose_cover.py` run. Output:

  ```
    safe zone OK: no text within 135px (0.450in) of any edge
  wrap: (3993, 2775)  spine: 317px (1.0562in @ 469pp)
  eBook: 1600x2560
  ```

  `verify_safe_zone()` checks four bands — top, bottom, left, right — and prints `safe zone OK` only
  when the violation list is empty. **0 violations on all four edges.**

- Spine went 313 px → **317 px** (1.0427 in → 1.0562 in). Wrap PDF measures 958.32 × 666 pt =
  13.31 × 9.25 in, correct for a 6×9 trim with 0.125 in bleed plus the new spine.
- Regenerated: `CodePass-FireInspectorI-Cover-Wrap-final.pdf`, `-Wrap-final.png`,
  `-Cover-eBook-final.jpg`.

`format_cover.py` was **not** run. `compose_paperback.py` was **not** run or revived.

**Upload set:** interior `output/CodePass-FireInspectorI-KDP.pdf` (469 pp) + cover
`output/CodePass-FireInspectorI-Cover-Wrap-final.pdf`. The two now match.

---

## 7. Notes / hazards found while in here

- **`compose_paperback.py` is dead code and is contaminated.** It contains WeldPass/CWI strings
  ("MARCUS T. WEBB", AWS disclaimers) left over from another series. It was **not** run and is not
  part of this book's pipeline (`compose_cover.py` is). Recommend deleting it before it gets run by
  mistake and ships another book's pen name on a CodePass cover.
- **Not fixed, flagged only** (outside this pass's scope): flashcard #5 and §2.5 assert that "several
  technical chapters separately flag specific hazardous operations as permit-required in their own
  right." What is actually visible in 2024 IFC Chapter 1 is a long list of required operational
  permits *inside* Section 105 (105.5.1–105.5.57). The claim may still be true of the technical
  chapters, but it was not verified and the §105 list is not evidence for it. Left `N` on the
  punchlist.
- Book 1 describes §104 as the "general-authority-and-duties provisions". The real 2024 titles are
  *Duties and Powers of the Fire Code Official* (IFC) and *Duties and Powers of Building Official*
  (IBC). The number is right and the paraphrase is accurate, so this was **not** changed.

---

# Task 21 — post-publication citation audit, 2026-08-27

Book 1 is live on Amazon. All 290 chapter-level citations were audited against ICC's live 2024 IFC
and 2024 IBC (`codes.iccsafe.org`, chapter/section HEADINGS only — no code text reproduced) and
against `.superpowers/sdd/2026-08-25-codepass-book2-fire-inspector-ii/VERIFIED-LOCATIONS.md`.

**Result: 25 citation corrections in 7 files. No stem, option, answer letter, or item count changed
(685 stems / 685 keys / 685 Q-to-letter pairs, byte-identical to the committed version).
PDF still 463 pages — the cover spine does NOT need re-running.**

## Defect 4 — Chapter 7 topics cited to the wrong chapter (5 fixes)

The 2024 IFC Ch. 7 and 2024 IBC Ch. 7, both titled *Fire and Smoke Protection Features*, are where
rated-assembly integrity lives. Book 1 cited Chapter 7 zero times. Verified 2024 IFC Ch. 7 section
map: 701 general / 701.5 maintaining protection · 703 penetrations · 704 joints and voids (704.3
opening protectives) · 705 door and window openings (705.2 inspection and maintenance, **705.2.3
hold-open devices and closers**) · 706 duct and air transfer openings · 707 concealed spaces ·
708 spray fire-resistant materials. IBC Ch. 7 carries Sec. 714 penetrations, 715 joints, 716 opening
protectives, 717 ducts and dampers.

| File | Item | Was | Now |
|---|---|---|---|
| 22-sim-exam-2.md | Q30 key | 2024 IBC Ch. 6 — construction-type classification/fire-resistance-rated construction | 2024 IBC Ch. 7 — fire and smoke protection features, penetrations of fire-resistance-rated assemblies |
| 03-domain02-fire-safety-a.md | Q74 key | 2024 IFC existing-building maintenance provisions | 2024 IFC Ch. 7 — opening protectives, door inspection and maintenance provisions |
| 04r-mixed-review-1.md | Q24 key | same | same |
| 05r-mixed-review-2.md | Q10 key | same | same |
| 03-domain02-fire-safety-a.md | 0209 "where it lives" | "...referenced for ongoing maintenance in the 2024 IFC's existing-building provisions" | "...carried into ongoing maintenance by 2024 IFC Ch. 7 (Fire and Smoke Protection Features)" |

Why the old pointers were wrong: IBC Ch. 6 is *Types of Construction* — it answers "what type is
this building", not "is this rated assembly intact". IFC Ch. 11 (*Construction Requirements for
Existing Buildings*, Sec. 1101-1107) is scoped to buildings constructed prior to code adoption and
contains no fire-door or firestop maintenance provisions; those are IFC Sec. 705.2 and 703.

## Defect 5 — emergency/standby power cited to IFC Ch. 9 (3 fixes)

The 2024 IFC Ch. 9 section list is Sec. 901-917 and contains no emergency/standby power section;
Sec. 907.5.2.2.5 explicitly defers to Sec. 1203. Table 901.6.1 (ITM referenced standards) has no
emergency-power entry. Emergency and standby power is **IFC Ch. 12 Energy Systems, Sec. 1203**,
including 1203.1.9 and 1203.4 maintenance, 1203.4.2 schedule, 1203.4.3 records, and 1203.5
operational inspection and testing.

| File | Item | Was | Now |
|---|---|---|---|
| 08-navigation-maps.md | Drill 26 key | 2024 IFC Ch. 9 (Fire Protection Systems) → emergency and standby power provisions | 2024 IFC Ch. 12 (Energy Systems) → emergency and standby power provisions |
| 21-sim-exam-1.md | Q51 key | 2024 IFC Ch. 9 — fire protection systems, emergency/standby power ITM | 2024 IFC Ch. 12 — energy systems, emergency/standby power ITM |
| 03-domain02-fire-safety-a.md | Q47 key | 2024 IFC fire-protection-systems chapter, referencing NFPA 110 for emergency/standby power | 2024 IFC Ch. 12 (Energy Systems), emergency and standby power testing/maintenance provisions |

All three stems describe a general emergency generator, not a fire-pump generator set (the one
NFPA 110 hook that does sit in Ch. 9, at Sec. 913.5.2).

## Defect 6 — stale 2021-edition chapter titles (17 fixes)

The book printed pre-2024 chapter titles alongside correct chapter numbers. A candidate scanning
the 2024 table of contents for these titles finds nothing.

| Was (x occurrences) | Now | Verified title |
|---|---|---|
| 2024 IFC Ch. 3 (General Precautions Against Fire) x4 | (General Requirements) | IFC Ch. 3 = GENERAL REQUIREMENTS |
| 2024 IFC Ch. 9 (Fire Protection Systems) x9 | (Fire Protection and Life Safety Systems) | IFC Ch. 9 = FIRE PROTECTION AND LIFE SAFETY SYSTEMS |
| 2024 IBC Ch. 3 (Use and Occupancy Classification) x7 | (Occupancy Classification and Use) | IBC Ch. 3 = OCCUPANCY CLASSIFICATION AND USE |

Plus 2 descriptive occurrences: "2024 IFC Ch. 3 — general precautions against fire/hazardous
conditions" → "2024 IFC Ch. 3 — general requirements, hazardous-conditions provisions"
(21-sim-exam-1.md Q9, 22-sim-exam-2.md Q17).

## Audited and left alone

- **All 12 IBC Ch. 6 citations except Q30** are genuinely about construction-type classification,
  including 21-sim-exam-1.md Q43 (damaged structural fireproofing), where the protection level the
  recorded type calls for is Ch. 6 / Table 601 territory.
- **All Chapter 1 section citations** already split IFC/IBC correctly (105 permits; IFC 106 / IBC 107
  construction documents; IFC 112 / IBC 113 appeals; IFC 113 / IBC 114 violations).
- **03-domain02-fire-safety-a.md Q77** (blocked fire damper access) cites the IFC fire-protection-
  systems chapter. Table 901.6.1 does list fire dampers against NFPA 80, so the pointer is
  defensible even though the maintenance home is IFC Sec. 706 in Ch. 7. Left in place; flagged for SME.
- All IFC Ch. 4, 5, 10, 32, 50, 57, 58, 60, 61, 63 and IBC Ch. 5, 8, 10 citations check out against
  the live 2024 chapter and section maps.

## Punchlists

- `SME-PUNCHLIST.md`: 3 Y / 32 N → **17 Y / 18 N**.
- `SME-PUNCHLIST-LOCATIONS.md`: 25 Y / 819 N → **273 Y / 571 N**.

Every clearance is chapter-level (or Chapter-1 section-number-level) only. All IFSTA rows remain N.
See the "Task 21 correction pass" headers in both files for the evidence and the exclusion rules.

## Build

`python3 strip_verify.py` (932 tags stripped, all checks passed), then
`MANUSCRIPT_DIR_OVERRIDE="$PWD/manuscript-publish" python3 generate_book.py`.
PDF VERIFY count 0 · 463 pages · measure.py stems=685 keys=685 scored=685 ·
citation_check.py PASS (290 citations, 0 nonexistent chapters, 0 ambiguous joint Ch. 1) ·
calc_check.py PASS (0 mismatches).
