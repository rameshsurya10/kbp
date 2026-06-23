# Content Outline — PTCB Exam Prep 2026-2027

**Target:** 380–420 pages, 8.5 × 11 trim, B&W interior, 1,000+ practice questions across chapters + 5 full tests + 2 weak-area drill kits.

**v1 MVP actual count (2026-06-01):** 1,055 questions = 645 chapter-end + 410 Part 7 (Test 1 full 90 + Tests 2–5 at 60 each + Drill Kits A/B at 40 each). v2 expansion target: 1,215+ (Tests 2–5 expanded to full 90 each; Drill Kits to 60 each).

**Alignment:** PTCE Content Outline effective January 6, 2026 ([PTCB official PDF](https://ptcb.org/wp-content/uploads/2025/07/PTCE-Content-Outline.pdf)).

## v1 MVP Scope (locked 2026-05-26, deep R&D additions 2026-05-30)

### Architectural decisions (locked)

1. **Drug profile cards stay isolated in Section 2.9** (per user; not distributed into 2.1–2.8 despite Book Co-Author rec)
2. **Drug profile count: 100 in v1 MVP** (cut from 200; full 200 in 2nd edition)
3. **Chapter-end question shape: 10 quick-recall + 8 application + 1 card-pull + 1 common-trap callout** per sub-chapter (~20 Qs per chapter, mixed-retrieval pedagogy)
4. **Practice test ladder: 5 full-length tests (90 Q each) + 2 weak-area drill kits (60 Q each)** — not the original 7 escalating tests; matches working-adult capacity (Book Co-Author rec)

### Deep R&D feature additions (locked 2026-05-30 after 7-agent synthesis)

**5 features cited by 3+ independent agents — non-negotiable for v1:**

5. **Retake-buyer stack** (4-agent convergence): inside-back-cover Score Tracker page logging Test 1→5 + Drill Kits A/B with domain rows; back-matter 60-Day Retake Playbook tied to scaled-score bands; dedicated post-fail protocol page; Day-15 plateau intervention sidebar. Source: `research/deep-rd-candidate-journey.md` §5, `research/deep-rd-content-gap-audit.md` §7, `research/deep-rd-reader-pain-mining.md` §4, `research/psychology-buyer-mindset.md` §2.

6. **4-way rationale format on every Part 7 question** (3-agent convergence): correct answer + why-not-B + why-not-C + why-not-D + chapter back-reference. v2 target (~25 pp added across 1,215+ Qs). v1 MVP uses 2-move rationales (state + reference) for compactness. Source: `research/deep-rd-question-quality.md` §4, `research/deep-rd-reader-pain-mining.md` praise #1, `research/deep-rd-content-gap-audit.md` §5.

7. **Common Trap Catalog systematized** (3-agent convergence): 4-line "Common Trap" format + back-matter Appendix B index by topic. 1 per sub-chapter × 30 chapters = 30 pp distributed (absorbed from medication overview prose). Source: `research/deep-rd-unique-features.md` Feature 4, `research/deep-rd-content-gap-audit.md` §2, `research/deep-rd-reader-pain-mining.md` §3.

8. **Auditable Source Margin** (3-agent convergence): inline source tags on every drug fact, federal-law citation, and math answer; back-matter source ledger. Doubles as CPhT reviewer audit framework AND liability defense. Source: `research/deep-rd-unique-features.md` Feature 10, `research/deep-rd-question-quality.md` §1 criterion 1, `research/deep-rd-federal-law-dossier.md`.

9. **Application-heavy question distribution per Bloom-adapted taxonomy** (3-agent convergence): 35% Recall / 25% Understanding / 30% Application / 10% Analysis across all questions. Counters the #1 reader complaint that competitor practice tests are easier than the real PTCE. Source: `research/deep-rd-question-quality.md` §6, `research/deep-rd-reader-pain-mining.md` §3, `research/deep-rd-content-gap-audit.md`.

### Additional features (single-agent picks, all adopted)

10. **Distractor Decoder** (early in book, 2 pp) — 8 wrong-answer archetypes the PTCE uses + how to detect them. Source: `research/deep-rd-unique-features.md` Feature 1.

11. **90-Minute Pacing Strip** on every full test (0 net pp) — visual strip at the top of each test page showing where you should be by Q15, Q30, Q45, Q60, Q75. Source: `research/deep-rd-unique-features.md` Feature 5.

12. **HIGH / MED / LOW PTCE frequency tag** on every drug profile card (0 net pp) — addresses the #1 reader pain ("memorized drugs that weren't on my exam"). Source: `research/deep-rd-reader-pain-mining.md` §1.

13. **Per-chapter front-matter standard** (~17 pp distributed; absorbed by compacting Part 7 answer keys 80→70 pp): every sub-chapter opens with 3 Learning Objectives + 5-term Key Terms glossary + 5-item Self-Check Checklist. Source: `research/deep-rd-content-gap-audit.md` §7.

14. **Day-0 Exam Protocol page** (1 pp) — three-column tear-out grounded in Ramirez & Beilock (expressive writing) + Jamieson (arousal reframing) test-anxiety research. Source: `research/deep-rd-candidate-journey.md` §7.

15. **Post-pass and post-fail protocol pages** (2 pp) — explicit pathway for both outcomes; post-fail designed to retain candidate for retake with same book. Source: `research/deep-rd-candidate-journey.md` §8.

### Page budget reconciliation (post-deep-R&D)

| Source | Pages |
|---|---|
| Original architecture target | 380–420 |
| Common Trap Catalog (30 sub-chapters × 1 p) | absorbed (offsets prose) |
| Per-chapter front matter (30 × 0.5 p) | absorbed (Part 7 keys compress 80→70) |
| Score Tracker + 60-Day Retake Playbook | +4 pp (back matter 5→9) |
| Distractor Decoder | +2 pp |
| Day-0 Exam Protocol | +1 pp |
| Post-pass + post-fail protocols | +2 pp |
| **Adjusted target** | **400–435 pp** |

### Anti-features (explicit "do NOT include")

- **No gamification layer** — badges, streaks, completion percentages, level-up animations. Anxious test-takers don't need streak loss adding stress; retake buyers find badge systems patronizing; ESL learners interpret missed badges as another barrier. Source: `research/deep-rd-candidate-journey.md` §10.
- **No color tabs / Premium Color** — adds $1.80 per unit margin kill at $24.99. Solved instead with position-based black page-edge bars (CSS, 0 cost). Source: `research/deep-rd-usability-patterns.md` §1.
- **No motivational filler** — covered in VOICE-STYLE-GUIDE.md; reinforced here as architectural.
- **No fabricated reader testimonials, "trusted by N students" claims, or outcome promises** — per legal compliance audit.

---

## Domain Weights (drives chapter page allocation)

| Domain | 2026 Weight | Pages in book | % of book |
|---|---|---|---|
| Medications | 35% | ~95 pp | 25% |
| Patient Safety & QA | 23.75% | ~50 pp | 13% |
| Order Entry & Processing | 22.5% | ~45 pp | 12% |
| Federal Requirements | 18.75% | ~55 pp | 14.5% |
| **Pharmacy Math (not a PTCE domain but tested via all four)** | n/a | ~30 pp | 8% |
| **Overview + practice tests + matter** | n/a | ~105 pp | 27.5% |

Note: Math is not a separate PTCE domain but appears in all four; we give it its own chapter because that's how candidates study it.

---

## Part-by-Part Structure

### Front Matter (8 pp)
- Title page (1)
- Copyright + ISBN + edition notice (1)
- **Trademark and certification mark disclaimer** (1) — full template in manuscript/00-front-matter.md
- **Educational-purposes-only and liability disclaimer** (1)
- Table of contents (2)
- "How to Use This Book" + recommended 30-day study plan (2)

### Part 1 — The PTCE 2026 at a Glance (12 pp)
1. What the PTCE tests (90 questions, 1h 50min, scaled 1,000–1,600, passing 1,400)
2. What changed Jan 2026 (DSCSA, recalls expansion, weight shifts)
3. Eligibility, fee ($129), retake rules, scheduling
4. Score interpretation and what happens after passing
5. Study-plan templates (7-day cram / 30-day standard / 90-day deep)
6. Exam-day checklist

### Part 2 — Medications (35% domain → 95 pp)
**Sub-chapters by body system. Each ends with 30 practice questions + rationales.**

| Chapter | Topic | Pages | End-of-chapter Qs |
|---|---|---|---|
| 2.1 | Cardiovascular medications (ACE/ARB, beta-blockers, CCBs, diuretics, statins, anticoagulants, antiplatelets, antiarrhythmics) | 15 | 30 |
| 2.2 | Diabetes & endocrine (insulins, oral antidiabetics, thyroid, corticosteroids) | 10 | 25 |
| 2.3 | GI & respiratory (PPIs, H2RAs, antiemetics, bronchodilators, ICS, biologics) | 10 | 25 |
| 2.4 | CNS & psychiatry (SSRIs, SNRIs, antipsychotics, mood stabilizers, anticonvulsants, ADHD stimulants) | 12 | 30 |
| 2.5 | Pain & analgesics (NSAIDs, acetaminophen, opioids — CSA scheduling, migraine) | 8 | 20 |
| 2.6 | Anti-infectives (penicillins, cephalosporins, macrolides, fluoroquinolones, antivirals, antifungals) | 10 | 25 |
| 2.7 | Oncology & immunology (chemo basics, MoAbs, biologics, hazardous handling crosswalk to USP <800>) | 8 | 20 |
| 2.8 | OTC + supplements (analgesics, antihistamines, cough/cold, GI, common drug-supplement interactions) | 8 | 20 |
| 2.9 | **100 Prescribed Drug Profile cards** (data-driven, 4 cards per page in 2-column layout) — v1 MVP scope; full 200 in 2nd edition | 8 | n/a (cards) |

**Drug profile schema (each card):**
- Brand name(s) and generic name
- Pharmacological class
- Indication (1 line)
- Common strengths and dosage forms
- Storage rule (room / refrigerator / hazardous / special)
- Key counseling or safety note (1 line)
- `[VERIFY]` source flag — Drugs.com / AHFS / package insert + date

### Part 3 — Patient Safety & Quality Assurance (23.75% → 50 pp)

| Chapter | Topic | Pages | Qs |
|---|---|---|---|
| 3.1 | High-alert medications (ISMP list, KCl, insulin, heparin, warfarin, methotrexate) | 8 | 20 |
| 3.2 | Look-alike / sound-alike (LASA) names + Tall Man lettering | 6 | 15 |
| 3.3 | Medication error prevention + reporting (event reporting, root-cause analysis basics) | 8 | 20 |
| 3.4 | USP <797> — sterile compounding fundamentals (CSP categories, BUD, environmental controls, garbing) | 12 | 30 |
| 3.5 | USP <800> — hazardous drug handling (NIOSH list crosswalk, containment, PPE, spill kits, waste) | 10 | 25 |
| 3.6 | Workplace safety (needle-stick, biohazard, recall handling at the pharmacy level) | 6 | 15 |

### Part 4 — Order Entry & Processing (22.5% → 45 pp)

| Chapter | Topic | Pages | Qs |
|---|---|---|---|
| 4.1 | Prescription workflow (intake → DUR → fill → check → counsel → dispense) | 6 | 15 |
| 4.2 | Rx interpretation (sig codes, abbreviations, deciphering written orders, e-prescribing) | 8 | 25 |
| 4.3 | NDC number anatomy (5-4-2, package size, manufacturer code) | 4 | 10 |
| 4.4 | Days-supply math and refill calculations | 6 | 20 |
| 4.5 | Drug Utilization Review (DUR) basics — what triggers a hold, override codes | 6 | 15 |
| 4.6 | Third-party billing (BIN/PCN/Group/Member ID, rejection codes, prior auth basics) | 8 | 20 |
| 4.7 | Inventory management — par levels, expiration, returns, recalls workflow | 7 | 15 |

### Part 5 — Federal Requirements (18.75% → 55 pp, **revised for 2026**)

| Chapter | Topic | Pages | Qs |
|---|---|---|---|
| 5.1 | Controlled Substances Act (CSA) — Schedules I–V, examples per schedule, prescriber DEA registration | 10 | 30 |
| 5.2 | DEA Form 222, e-CS prescribing, partial fills, transfers, theft/loss reporting (DEA-106) | 8 | 25 |
| 5.3 | **DSCSA — Drug Supply Chain Security Act (NEW EXPANDED)** — serialization (T3 information), track-and-trace, suspect product, verification | 12 | 30 |
| 5.4 | **FDA medication recalls (NEW EXPANDED)** — Class I/II/III, MedWatch, pharmacy-level handling | 8 | 20 |
| 5.5 | HIPAA and patient privacy (PHI, minimum necessary, disclosures, patient rights) | 8 | 20 |
| 5.6 | OBRA '90, FDCA basics, REMS programs, expedited approval pathways | 9 | 20 |

### Part 6 — Pharmacy Math (30 pp)

| Chapter | Topic | Pages | Qs |
|---|---|---|---|
| 6.1 | Unit conversions (metric / apothecary / household) and rounding rules | 4 | 15 |
| 6.2 | Dose calculation (weight-based, BSA, pediatric) | 6 | 20 |
| 6.3 | IV drip rates (gtt/min, mL/hr, drops factor) | 5 | 15 |
| 6.4 | Concentration & dilution (percent strength, ratio strength, mEq, mOsm) | 5 | 15 |
| 6.5 | Alligation (medial and alternate) | 4 | 10 |
| 6.6 | Business math (markup, AWP, discount, days supply remaining, inventory turnover) | 6 | 15 |

### Part 7 — 5 Full-Length Practice Tests + 2 Weak-Area Drill Kits + Answer Keys with Rationales (80 pp)

| Test | Composition | Pages |
|---|---|---|
| Test 1 — Diagnostic | 90 Qs weighted to 2026 domains, rationales reference chapters | 12 |
| Test 2 | 90 Qs, mixed difficulty | 11 |
| Test 3 | 90 Qs, mixed difficulty, exam-day simulation | 11 |
| Test 4 | 90 Qs, mixed difficulty, exam-day simulation | 11 |
| Test 5 — Final | 90 Qs, hardest set, exam-day simulation | 13 |
| **Drill Kit A** | **60 Qs targeted on Medications (35% domain) — pharmacology, drug classes, drug profile recall** | 11 |
| **Drill Kit B** | **60 Qs targeted on Federal Requirements (18.75% domain, the 2026 outline's biggest shift) — DSCSA, CSA, HIPAA, recalls** | 11 |

5 full tests × 90 Qs = 450 Qs. 2 drill kits × 60 Qs = 120 Qs. Total Part 7 = 570 questions.

Each full-test question follows PTCE format: 4-option multiple choice, no "all of the above" / "none of the above" — matches actual exam. Each answer key entry: correct letter, 1-paragraph rationale, chapter back-reference.

Drill kits use shorter, drillable formats — including some single-answer fill-in for drug brand/generic recall and some grouped "which of these belong to class X" questions. Designed for the 60-day retake candidate who knows their two weakest domains.

### Back Matter (5 pp)
- Top 200 brand-to-generic quick reference (2 pp)
- Common sig codes table (1 p)
- Glossary of acronyms (1 p)
- Index (auto-generated, 1 p)

---

## Question Count Reconciliation

### v1 MVP — Actual count as drafted (2026-06-01)

| Source | Sub-chapters | Qs per chapter | Total |
|---|---|---|---|
| Part 1 chapter-end (overview) | 1 | 15 | 15 |
| Part 2 chapter-end (medications 2.1–2.8) | 8 | 20 | 160 |
| Part 3 chapter-end (safety/QA) | 6 | 20 | 120 |
| Part 4 chapter-end (order entry) | 7 | 20 | 140 |
| Part 5 chapter-end (federal) | 6 | 20 | 120 |
| Part 6 chapter-end (math) | 6 | 15 | 90 |
| **Chapter-end subtotal** | **34** | — | **645** |
| Part 7 Test 1 (full diagnostic) | — | 90 | 90 |
| Part 7 Tests 2–5 (v1 MVP) | 4 | 60 | 240 |
| Part 7 Drill Kits A, B (v1 MVP) | 2 | 40 | 80 |
| **Part 7 subtotal** | — | — | **410** |
| **v1 GRAND TOTAL** | — | — | **1,055** |

**Subtitle (v1):** "1,000+ Questions" — actual count 1,055 honestly exceeds the threshold.

### v2 expansion target (3rd edition)

- Part 6 expanded from 15 → 20 Qs per section: +30 (= 120 chapter-end)
- Tests 2–5 expanded from 60 → 90 Qs each: +120 (= 360 in Tests 2–5)
- Drill Kits A, B expanded from 40 → 60 Qs each: +40 (= 120 in drill kits)

**v2 grand total target: 1,245 questions.** Subtitle update at v2 launch: "1,200+ Questions".

---

## Writing Sequence (Batches)

1. **Batch 0 (COMPLETE):** Front matter + Part 1 + Part 6 (deterministic math)
2. **Batch 1 (COMPLETE):** Part 5 (Federal — the differentiator)
3. **Batch 2 (NEXT):** Sourced-research dispatch → then Part 3 (Patient Safety) + Part 4 (Order Entry)
4. **Batch 3:** Sourced-research dispatch (8 drug-class source files) → then Part 2.1–2.8 (drug-class prose chapters)
5. **Batch 4:** Sourced-research dispatch (100 PTCE-frequency drugs from current package inserts) → then Part 2.9 (100 drug profile cards)
6. **Batch 5:** Sourced-research dispatch (PTCE question patterns + domain templates) → then Part 7 (5 full tests + 2 drill kits)

**Mandatory per-batch gate (added 2026-05-30):** Each batch begins with a sourced-research dispatch that pulls authoritative source content into `research/sources/batch-N-*.md`. The draft references those source files via the Auditable Source Margin. No fact-sensitive sentence may be drafted without a backing source file. See `COMPLIANCE-CHECKLIST.md §K` for the binding rule.

This sequence puts deterministic / structural content first, fact-sensitive content last — with sourced-research dispatch as a gate before each batch, the fact-sensitive batches (3, 4, 5) get the strongest source discipline.

---

## Reviewer Hand-Off (After Batch 5)

`[VERIFY]` flag inventory will be auto-extracted into `research/verify-flags.md` for the CPhT reviewer. Expected flag density (revised for v1 MVP scope):

- Drug profiles: 1 flag per card (**100 flags** — half of original after MVP cut)
- Math answer keys: 1 flag per problem (~90 flags)
- Federal-law citations: 1 flag per cited rule (~30 flags)
- Drug interactions: 1 flag per claimed interaction (~40 flags)

Reviewer budget: **~260 flags** × 30 seconds each = ~2 hr scan + ~2 hr fix proposals = **~4 hours** at $50–80/hr Upwork CPhT rate = **$200–320 total** (down from original $300–500 estimate; MVP cut saves ~$130).

**Reviewer attestation requirement (per Legal Compliance Audit §H):** The CPhT/PharmD reviewer must sign a written attestation that they audited the manuscript's answer keys and drug-profile facts. Attestation retained for **6 years** (matches FDA/DEA recordkeeping conventions). This is not optional — it is the single biggest liability shield if a reader disputes a fact.
