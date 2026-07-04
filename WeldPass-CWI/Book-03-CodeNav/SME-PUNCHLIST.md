# SME PUNCH-LIST — CWI Book 3 (Part C Code Book Navigation)

## What this gate is

This is the running registry of every `[VERIFY]`-tagged claim in the Book 3
manuscript — every specific fact sourced from the real AWS D1.1 code, the real API
1104 standard, or the real CWI Part C exam procedure that this book states as true.
Nothing on this list has been confirmed by a Certified Welding Inspector or checked
against the current official documents. Drafting tasks **append** new rows to this
table as chapters are written; Task 15 (final sweep) reconciles every inline
`[VERIFY]` tag in `manuscript/` against a row here before the book is considered
gated-clear.

Book 3 is the **highest copyright- and accuracy-risk book in the WeldPass series**:
it is the only book that teaches real clause/table/figure **locations** inside the
actual AWS D1.1 and API 1104 documents. A wrong location sends a candidate to the
wrong page under exam time pressure — this is a real-world accuracy risk, not just
a legal one. The account is also one strike from termination on the copyright side
(see `BOOK3-DRAFTING-CONVENTIONS.md`), so no `[VERIFY]` claim should ever be
resolved by guessing.

**Do NOT publish to KDP until every row below reads Cleared = Yes** (or an
explicitly approved variant — see "How to clear an item" at the bottom).

---

## HANDOFF SUMMARY (Task 15 final sweep — 2026-07-02)

- **Status:** DRAFT-COMPLETE, BUILD-CLEAN, SME-GATED. Interior fully drafted and built
  (PDF 326 pp + EPUB + DOCX + HTML). Cover pending user's text-free photo. **NOT published.**
- **Scope:** 600 practice items (535 MCQ + 65 flashcards); 21 chapters; ~326 pp.
- **Copyright attestation:** whole-book scan is **CLEAN** — no reproduced or paraphrased
  AWS D1.1 / API 1104 / ASME text; no real acceptance/preheat/qualification VALUE is stated
  as code fact anywhere. The book teaches clause/table/figure **locations** (facts) only, plus
  original scenarios and an original invented "WeldPass Practice Clause Set" for computable drills.
  Both API and AWS non-affiliation disclaimers are in the front matter.
- **[VERIFY] tags:** 919 inline tags across the manuscript, which collapse to **43 DISTINCT
  real-code location claims** (21 AWS D1.1 + 22 API 1104). These 43 are the make-or-break
  accuracy items — the blanket row below has been **expanded** into an individually-checkable
  list in **`SME-PUNCHLIST-LOCATIONS.md` (Appendix A)**, ranked by how many times the book
  relies on each location.
- **Two documents to clear before publish:** (1) the 7 general-fact rows + blanket row in the
  Checklist below; (2) all 43 rows in Appendix A (`SME-PUNCHLIST-LOCATIONS.md`).
- **Also outstanding (non-SME):** KDP-LISTING.md keywords/categories still tagged
  `[VERIFY market]`; cover awaits user photo.

---

## Checklist

| Claim / location | Chapter | Why it needs verifying | Source to confirm | Cleared? |
|---|---|---|---|---|
| Part C question count (items per sitting) | `01-partc-at-a-glance`, `21-sim-exam-d11`, `22-sim-exam-api1104`, `24-rapid-fire-drill`, `99-back-matter`, `CONTENT-OUTLINE.md` | Both sim exams and every pacing/timing coaching claim in the book are built around this number; if AWS has changed the Part C question count, the exam-simulation structure is mis-framed | Current AWS QC1 / CWI Candidate Handbook (latest edition) | No |
| Part C time limit (~2.5–3.3 min/question clock, and total sitting length) | `01-partc-at-a-glance`, `05-find-the-clause-method`, `21-sim-exam-d11`, `22-sim-exam-api1104`, `24-rapid-fire-drill` | The entire "navigate fast, don't memorize" teaching premise and every timing-discipline drill depend on this figure being correct | Current AWS QC1 / CWI Candidate Handbook | No |
| Part C passing score / scoring mechanics (pass/fail as its own independently-scored part) | `01-partc-at-a-glance`, `05b-mixed-review-1` | Overstating or understating how Part C is scored mis-calibrates candidate confidence; AWS may not publish a raw cutoff, and part-averaging rules must not be invented | Current AWS QC1 / CWI Candidate Handbook | No |
| AWS D1.1 real page count / relative code size | `06-which-code-decision`, `10-d11-structure-map` | The "D1.1 is large, API 1104 is compact" positioning claim in the decision chapter is a direct page-count comparison; a wrong figure undermines the book's signature differentiator | Current published edition of AWS D1.1 (front matter / publisher page count) | No |
| API 1104 real page count / relative code size | `06-which-code-decision`, `13-api1104-structure-map` | Same comparison, other side — must be checked against the same current edition cycle as the D1.1 figure above | Current published edition of API 1104 (front matter / publisher page count) | No |
| Candidates bring their own codebook to the exam (post-July-2025 rule change) | `01-partc-at-a-glance`, `00-front-matter`, `99-back-matter` | AWS changed Part C codebook-provisioning policy; if this book states the wrong policy (furnished vs. bring-your-own, and any annotation/tabbing restrictions that come with it), candidates could show up unprepared or in violation of exam rules | Current AWS QC1 / CWI Candidate Handbook (post-July-2025 edition); AWS exam administration notice | No |
| Endorsement-portability claim (candidate may test Part C on one code — e.g., API 1104 — and still be qualified to work under a different code — e.g., D1.1 — in the field) | `06-which-code-decision` | This is a significant career-planning claim; if AWS/employer/industry practice does not actually work this way, the decision chapter is giving materially wrong guidance | Current AWS QC1 / CWI Candidate Handbook; industry/employer practice confirmation | No |
| **BLANKET ROW — every real clause/table/figure location cited anywhere in Chapters 10–15 and both simulated exams** (`10-d11-structure-map`, `11-d11-lookups-traps`, `12-d11-nav-drills`, `13-api1104-structure-map`, `14-api1104-lookups-traps`, `15-api1104-nav-drills`, `21-sim-exam-d11`, `22-sim-exam-api1104`) | Ch 10–15, `21-sim-exam-d11`, `22-sim-exam-api1104` | This is the make-or-break accuracy category for the whole book: every individual clause/table/figure number cited as "go here to find X" must be checked against the current edition of the actual code. Task 15's final sweep must expand this blanket row into one explicit, individually-checkable row per distinct location claim before the book can be considered gated-clear — this row is a placeholder for that expansion, not a substitute for it | Current published editions of AWS D1.1 and API 1104 (matching editions used by current CWI exam); CWI/SME with hands-on Part C experience | No |

---

## How to clear an item

1. Look up the current AWS QC1 / CWI Candidate Handbook, the current published
   edition of AWS D1.1 or API 1104, or rely on direct CWI Part C exam experience.
   - If the manuscript's claim matches the confirmed value — mark
     Cleared = **Yes** and note the source and date.
   - If the manuscript is wrong — correct the chapter text, re-run the build
     (`python3 generate_book.py`), then mark Cleared = **Yes (corrected)**.
   - If the real value is not publicly available — reword the manuscript to a safe
     conceptual statement with no numeric assertion, then mark
     Cleared = **Yes (reworded)**.
2. For the blanket clause-location row specifically: do not mark it cleared as a
   single row. Expand it into one row per distinct location claim (Task 15 does
   this sweep), and clear each individually — a single wrong clause location is
   enough to fail this gate even if every other row is clean.
3. Do not publish until every row reads Cleared = **Yes**, **Yes (corrected)**, or
   **Yes (reworded)**.

_SME reviewer: please add your name, credential number, and review date when
clearing items._

---

**Do NOT publish to KDP until every row above is cleared by a CWI/SME.**
