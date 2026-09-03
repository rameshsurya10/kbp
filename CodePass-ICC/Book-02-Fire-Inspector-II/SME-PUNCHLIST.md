# SME-PUNCHLIST.md — Exam-Fact Verification Punchlist

**Book 2 — CodePass ICC: Fire Inspector II (Exam 67), 2024 edition.**

This is a **documented-verification punchlist, not a finished fact sheet.** Every row below is an
exam-*program* claim the book asserts — format, timing, question count, open-book status, code
editions, permitted references, published domain weights, eligibility, scheduling. Each must be
confirmed against the actual current ICC Exam 67 program (`iccsafe.org` certification-exam catalog
and candidate handbook) and, where applicable, `EXAM67-BOK-2024.txt`, before this book is published.

Every row still marked **N** is tagged `[VERIFY]` inline in `manuscript/` and is stripped from
`manuscript-publish/` by `strip_verify.py`. A stripped tag is **not** a cleared claim — the tag's
removal is a typesetting step, not a verification step.

**Total rows: 29 · Cleared: 24 (Y) · Outstanding: 5 (N)**

---

## Pre-cleared this session — 2026-08-25

Thirteen rows were verified against ICC's live systems on 2026-08-25 and are marked **Y** with their
evidence recorded in the row. Three sources were used:

1. **ICC Exam 67 content outline (PDF)** — carries the item count, the time limit, the open-book
   status, and the four domain percentages.
2. **ICC store listing for Exam 67** — corroborates item count, time limit and open-book status.
3. **ICC certification exam catalog** — `iccsafe.org` certification-exam-catalog, queried via
   `POST /wp-admin/admin-ajax.php` with `action=exam_search`, read **2026-08-25**. This payload
   carries the permitted-reference set per code year and shows Exam 67 offered in **both** the 2021
   and 2024 code-year configurations. It names IFSTA *Fire Inspection and Code Enforcement*,
   **9th edition** for both code years; the string "8th edition" appears nowhere in the payload.
   (This is the same correction that was applied to Book 1 — Book 1 had shipped telling candidates
   to carry the 8th edition into an open-book exam.)

**One row is cleared as a negative assertion (row 13):** ICC does not publish a passing score in a
form safe to repeat, so the book must never assert one. This was verified mechanically, not by eye —
a regex sweep for any numeric passing-score assertion (`passing score … NN`, `NN% to pass`,
`score of N`, `cut score`) across both `manuscript/` and `manuscript-publish/` returns **0 hits**,
against 7 occurrences of the phrase "passing score", all in the "this book will not state one,
confirm at iccsafe.org" framing. **If any future edit introduces a passing-score number, this row
reverts to N and the book must not ship.**

**Not cleared as of 2026-08-25:** eligibility (the Fire Inspector I prerequisite), PRONTO
scheduling mechanics, ID and reporting-time rules, the sub-topic count and the Exam 66 ↔ Exam 67
sub-topic overlap arithmetic. These came from the BOK file and from drafting-time notes, not from a
live ICC read.

---

## Second clearing pass — 2026-08-27

Eleven further rows (14–21, 24–26) were cleared against a live read of ICC's Exam 66 and Exam 67
content outlines and the ICC certification exam catalog, recorded in
`.superpowers/sdd/2026-08-25-codepass-book2-fire-inspector-ii/VERIFIED-LOCATIONS.md` section E.

**Five rows remain N, deliberately:**

- **Row 22** — that current availability and check-in rules are published live at iccsafe.org. The
  catalog confirms PRONTO availability, but nothing in the read covers *check-in* rules.
- **Row 23** — what a booking confirmation lists (ID and reporting-time requirements). No ICC
  source read supports this; it would take a live Exam 67 booking to confirm. **Do not clear on
  inference.**
- **Row 27** — the 2021 / 2024 / 2027 three-year code cycle "with no edition in between". ICC's
  catalog confirms the 2021 and 2024 configurations exist; it says nothing about 2027 or about the
  absence of an intervening edition. This needs ICC code-development-cycle documentation.
- **Row 28** — the 2.4-minutes-per-question pacing framing (arithmetic is sound; the advice around
  it is drafting-time judgment).
- **Row 29** — the identify → evaluate/witness/compare verb distinction between the two levels.

---

| # | Claim | Where it appears (file) | Source to check | Cleared (Y/N) |
|---|-------|--------------------------|------------------|---------------|
| 1 | Exam 67 consists of **50 multiple-choice questions** ("fifty multiple-choice items"). | 01-exam-decoded.md §1.2 (L33); reflected in the 2 × 50-item sims (21-sim-exam-1.md, 22-sim-exam-2.md) | ICC Exam 67 content outline PDF; ICC store listing for Exam 67 | **Y** — 2026-08-25: ICC Exam 67 content outline PDF states 50 multiple-choice questions; corroborated by the ICC store listing. |
| 2 | Exam 67 carries a **2-hour (120-minute) time limit** — "a hard stop at two hours". | 01-exam-decoded.md §1.2 (L33), §1.4; 00-front-matter.md; 99-back-matter.md | ICC Exam 67 content outline PDF; ICC store listing for Exam 67 | **Y** — 2026-08-25: ICC Exam 67 content outline PDF states a 2-hour limit; corroborated by the ICC store listing. |
| 3 | Exam 67 is **open book** — permitted references stay on the desk for the full sitting. | 01-exam-decoded.md §1.2 (L33); 00-front-matter.md; 99-back-matter.md | ICC Exam 67 content outline PDF; ICC store listing for Exam 67 | **Y** — 2026-08-25: ICC Exam 67 content outline PDF states the exam is open book; corroborated by the ICC store listing. |
| 4 | A **2024-edition configuration** of Exam 67 exists and is the configuration this book targets. | 00-front-matter.md (L56); 01-exam-decoded.md §1.3 (L41); 99-back-matter.md (L299) | ICC current national exams list / certification exam catalog | **Y** — 2026-08-25: ICC's current national exams list shows Exam 67 offered in the 2024 code edition. |
| 5 | A **separate 2021-edition configuration** of the same exam also exists, built on the 2021 IFC and 2021 IBC. | 01-exam-decoded.md §1.3 (L43); 99-back-matter.md (L304) | ICC current national exams list / certification exam catalog | **Y** — 2026-08-25: ICC's current national exams list shows Exam 67 offered in **both** the 2021 and 2024 code editions. |
| 6 | The **permitted-reference set is exactly three documents**: the 2024 IFC, the 2024 IBC, and IFSTA *Fire Inspection and Code Enforcement*. | 00-front-matter.md (L56); 01-exam-decoded.md §1.3 (L41); 99-back-matter.md (L301, L306–309) | ICC certification exam catalog (`admin-ajax.php`, `action=exam_search`) | **Y** — 2026-08-25: ICC exam catalog payload lists exactly these three references against the Exam 67 2024 code-year record. |
| 7 | The IFSTA manual is the **9th edition** (not the 8th). | 00-front-matter.md (L56); 01-exam-decoded.md §1.3 (L41); 99-back-matter.md (L301, L308); 11-navigation-maps.md (Lookups 31–32) | ICC certification exam catalog (`admin-ajax.php`, `action=exam_search`) | **Y** — 2026-08-25: catalog payload names *Fire Inspection and Code Enforcement*, **9th Edition**, for both the 2021 and 2024 code-year records; "8th edition" appears nowhere in the payload. |
| 8 | Domain **01 · General Inspection Administration = 20%** of scored items. | 01-exam-decoded.md §1.3 weights table; item allocation across 03-domain01-admin.md | ICC Exam 67 content outline PDF | **Y** — 2026-08-25: ICC Exam 67 content outline PDF publishes 20% for Domain 01. |
| 9 | Domain **02 · General Provisions for Fire Safety = 36%** of scored items. | 01-exam-decoded.md §1.3 weights table; items across 04-/05-/06-/07-domain02*.md | ICC Exam 67 content outline PDF | **Y** — 2026-08-25: ICC Exam 67 content outline PDF publishes 36% for Domain 02. |
| 10 | Domain **03 · Occupancies = 22%** of scored items. | 01-exam-decoded.md §1.3 weights table; 08-domain03-occupancies.md | ICC Exam 67 content outline PDF | **Y** — 2026-08-25: ICC Exam 67 content outline PDF publishes 22% for Domain 03. |
| 11 | Domain **04 · Regulated Materials and Processes = 22%** of scored items. | 01-exam-decoded.md §1.3 weights table; 09-domain04-regulated-materials.md | ICC Exam 67 content outline PDF | **Y** — 2026-08-25: ICC Exam 67 content outline PDF publishes 22% for Domain 04. |
| 12 | The four published domain percentages **sum to exactly 100%** with no rounding artifact. | 01-exam-decoded.md §1.3 (L56) | Arithmetic on the cleared row-8..11 values | **Y** — 20 + 36 + 22 + 22 = 100, computed from the four independently cleared weights above. |
| 13 | The book **never states a passing score**, on the stated ground that ICC does not publish one in a form safe to repeat as settled fact. | 00-front-matter.md (L58); 01-exam-decoded.md §1.2 (L35), §1.7 (L114); 99-back-matter.md (L311–313) | ICC candidate handbook (confirm ICC still publishes no repeatable figure) + mechanical sweep of the manuscript | **Y** — 2026-08-25: regex sweep of `manuscript/` and `manuscript-publish/` for any numeric passing-score assertion returns **0 hits**; 7 occurrences of "passing score" all instruct the reader to confirm at iccsafe.org. Re-run this sweep if the text is edited. |
| 14 | Exam 67 is sorted into **twenty-six named sub-topics** across the four domains. | 01-exam-decoded.md §1.3 (L47) | EXAM67-BOK-2024.txt + ICC Exam 67 content outline | **Y** — 2026-08-27: counted from ICC's Exam 67 content outline — 10 + 10 + 3 + 3 = 26 named sub-topics. |
| 15 | **Twenty-two of Exam 67's twenty-six sub-topics** also appear on the Exam 66 outline. | 01-exam-decoded.md §1.5 (L72) | Side-by-side of the ICC Exam 66 and Exam 67 content outlines | **Y** — 2026-08-27: ICC's Exam 66 and Exam 67 outlines joined on ICC's own sub-topic codes — 22 of the 26 appear on both. |
| 16 | **Four sub-topics are unique to Exam 67**, with no Exam 66 counterpart. | 01-exam-decoded.md §1.5 (L76) | Side-by-side of the ICC Exam 66 and Exam 67 content outlines | **Y** — 2026-08-27: same join of the ICC Exam 66 and Exam 67 outlines — 4 sub-topics have no Exam 66 counterpart. |
| 17 | Those four Exam-67-only sub-topics are **0213 Installation 4%, 0211 Fire Protection 4%, 0212 Exposures 2%, 0112 Scheduling 2%**. | 01-exam-decoded.md §1.5 (L76–85) | ICC Exam 67 content outline (sub-topic codes, names and percentages) | **Y** — 2026-08-27: ICC Exam 67 content outline lists 0213 Installation 4%, 0211 Fire Protection 4%, 0212 Exposures 2%, 0112 Scheduling 2%. |
| 18 | Those four sub-topics **total 12%** of the exam. | 01-exam-decoded.md §1.5 (L85) | Arithmetic on row 17 once row 17 clears (4+4+2+2=12 hand-checked) | **Y** — 4 + 4 + 2 + 2 = 12, computed from the four sub-topic percentages cleared in row 17. |
| 19 | The **Exam 66 outline totals 99%**, not 100%, because of how its own sub-topic percentages round. | 01-exam-decoded.md §1.3 (L56) | ICC Exam 66 content outline (sum the published sub-topic percentages) | **Y** — 2026-08-27: summed from ICC's Exam 66 content outline, which totals 99%; the Exam 67 outline sums to exactly 100%. |
| 20 | **Fire Inspector I certification is a hard prerequisite** for scheduling Exam 67 — part of ICC's eligibility rule. | 00-front-matter.md (L66); 01-exam-decoded.md §1.1 (L29) | ICC candidate handbook / Exam 67 eligibility requirements | **Y** — 2026-08-27: the ICC exam catalog record for Exam 67 carries "Prerequisite Certification: Fire Inspector I". Note this line is absent from the outline PDF — only the catalog states it. |
| 21 | Exam 67 is scheduled **on demand through PRONTO**, either remotely proctored or at a physical test center. | 01-exam-decoded.md §1.2 (L33); 99-back-matter.md (L315–317) | ICC candidate handbook / current Exam 67 scheduling page | **Y** — 2026-08-27: ICC exam catalog, "Available via PRONTO In-person or Online Remote Proctoring"; the PRONTO tooltip adds "Take an exam in any secure location (home/office) with a remote proctor. Available 24/7, 365 d[ays]". |
| 22 | **Current availability and check-in rules** for either test path are published live at iccsafe.org rather than fixed here. | 01-exam-decoded.md §1.2 (L33), §1.7 (L112) | ICC candidate handbook / current Exam 67 scheduling page | N |
| 23 | The **booking confirmation lists the ID and reporting-time requirements** for the specific appointment. | 99-back-matter.md (L315–317) | ICC candidate handbook / a live Exam 67 booking confirmation | N |
| 24 | **ICC's exam rules exclude study guides and practice-question materials** from the testing room. | 00-front-matter.md (L60); 01-exam-decoded.md §1.2 (L35); 99-back-matter.md (L319–321) | ICC candidate handbook, permitted-reference / prohibited-materials rules | **Y** — 2026-08-27: ICC exam catalog comment, verbatim: "You may bring copyrighted, bound books to the test administration, including those specifically listed as approved references. However, training materials such as presentations, study guides, or practice questions are not permitted." |
| 25 | The **2021-edition configuration keeps the same IFSTA manual** as the 2024-edition configuration. | 01-exam-decoded.md §1.3 (L43); 99-back-matter.md (L302–304) | ICC exam catalog, 2021 code-year record for Exam 67 | **Y** — 2026-08-27: the ICC exam catalog's 2021 code-year record for Exam 67 lists IFSTA *Fire Inspection and Code Enforcement*, 9th edition — the same manual as the 2024 code-year record. |
| 26 | **Both certification levels (Exam 66 and Exam 67) draw from one shared reference set** — identical three spines, same year and edition stamps. | 01-exam-decoded.md §1.3 (L41) | ICC exam catalog, Exam 66 and Exam 67 records side by side | **Y** — 2026-08-27: all four ICC catalog records (Exam 66 and Exam 67 x 2021 and 2024 code years) list the same three references — the IFC, the IBC and IFSTA *Fire Inspection and Code Enforcement*, 9th ed. |
| 27 | ICC revises the underlying codes on a **roughly three-year rhythm — 2021, 2024, 2027** — with no edition in between. | 01-exam-decoded.md §1.3 (L43) | ICC code-development cycle documentation | N |
| 28 | Pacing of **2.4 minutes per question** (50 questions ÷ 120 minutes). | 01-exam-decoded.md §1.4 | Arithmetic on cleared rows 1 and 2 (120 ÷ 50 = 2.4) | N — arithmetic is sound on cleared inputs; left N because the *advice framing* around it is drafting-time judgment, not an ICC-published figure |
| 29 | Exam 67 pushes the shared subject list from **identify** (Fire Inspector I) to **evaluate / witness / compare** (Fire Inspector II). | 01-exam-decoded.md §1.5 (L74) | EXAM67-BOK-2024.txt Section 3 job-task verbs vs the Exam 66 outline | N — paraphrased in original wording from the BOK job-task lines, never quoted; the verb-level *distinction* still needs SME confirmation |

---

## Notes for the reviewing SME

- **Rows 14–29 are the live work.** Rows 1–13 are done and evidenced; please spot-check rather than
  re-derive them.
- **Row 13 is a standing constraint, not a one-time check.** It must be re-verified after any edit
  to the front matter, Chapter 1, or the back matter.
- **Rows 17–18 move together.** If the sub-topic codes or percentages are wrong, the 12% figure in
  §1.5 and the "genuinely unfamiliar ground" framing built on it both change.
- **Code-location claims are not in this file.** Every "which chapter/section covers X" claim lives
  in `SME-PUNCHLIST-LOCATIONS.md`. This file covers exam-program facts only.
