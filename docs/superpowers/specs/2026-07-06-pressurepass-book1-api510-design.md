# PressurePass Book 1 — API 510 Pressure Vessel Inspector Exam Prep

**Date:** 2026-07-06
**Series:** PressurePass — API fixed-equipment inspector exam-prep line, Book 1 of 3.
Series roadmap: Book 1 = API 510 (Pressure Vessels) → Book 2 = API 570 (Piping) → Book 3 = API 653 (Aboveground Storage Tanks). Optional later expansion (NOT in scope): API 571 standalone, API 580/RBI, API 936.
**Pen name:** Cole Brandt (same as WeldPass — deliberate: heavy CWI ↔ API 510/570 audience overlap enables cross-sell both ways).
**Status:** Design complete 2026-07-06, grounded in a 104-agent verified deep-research run + the official API 510 Body of Knowledge (Sept 2025–May 2026 cycle, fetched from api.org 2026-07-06). Next step: implementation plan.

---

## 1. Decision record — why API 510 (verified research, 2026-07-06)

Deep-research run (104 agents, 22 sources, 25 claims adversarially verified 3-vote; 22 confirmed / 3 refuted) ranked ~15 licensed-trade niches. API inspection certs won on **every** pillar — the only candidate with all pillars verified:

- **Demand (API's own ICP statistical reports, primary source):** 19,056 active API 510 certs Nov-2023 → 21,612 by Nov-2025; ~2,000–3,200 candidates/yr across three windows (Jan/May/Sep; May-2023 alone = 1,084, Sep-2023 = 1,167); US = 44.5% of the worldwide holder base (4× the #2 country); pass rates only 45–68% → structural retake/repeat-purchase demand.
- **Price ceiling (strongest of any niche researched):** incumbent = ASME's Clifford Matthews handbook, 815 pp covering all three certs in one volume at **$179 list**. Validates a $37.99–41.99 focused per-cert book with huge headroom — and the bundle-of-three incumbent leaves the focused-single-cert lane open.
- **Amazon competition ≈ zero:** only recent dedicated KDP entrant (Dec-2025, $42.99, mass-production pen name) is a dead listing — BSR #5.6M, zero ratings, out-of-print flag (live-verified 2026-07-04). No entrenched bestseller holds the shelf.
- **Model fit:** the exam is a 7.5-hour code-navigation test (110 closed-book + 60 open-book of 170 Qs, 140 scored) where the reference PDFs are supplied **on-screen at Prometric** — candidates cannot bring tabbed hard copies. Prep therefore = document-structure mastery + original questions + calculation fluency. This is exactly the WeldPass copyright-safe model, transplanted.
- **Runner-up (next series after this one, NOT now):** NICET Fire Alarm Systems Levels I–IV (open-book NFPA 72 navigation; beatable 2018-vintage incumbent at 4.4★/270 ratings; exam basis moves to NFPA 72-2025 ~mid-2027 → planned revision cycle).

**Why API 510 first within the cluster:** largest cert population (19–21.6k), largest verified per-window candidate counts, deadest Amazon shelf. API 570 (17.9k certs) is Book 2; API 653 (9.8k) is Book 3.

## 2. HARD RULE — copyright (account is one strike from termination)

Reproduce **NO** copyrighted standard text: API 510, API RP 571/572/576/577/578, ASME BPVC Sections V / VIII Div 1 / IX, ASME PCC-2 — not a sentence, not a close paraphrase, not a reproduced table. Same discipline that passed clean on WeldPass Books 1–3.

**Copyright-safe apparatus (four instruments):**
1. **Locations-and-concepts only.** Drills reference paragraph/table/article *numbers* and *topics* ("Which ASME VIII table gives weld joint efficiency, and what two inputs select the row and column?") — never quoted or closely-paraphrased code sentences. Paragraph locations are functional facts, not protected expression.
2. **All numeric inputs are given in the problem stem.** This is how the real exam works too: allowable stress S, dimensions, pressures, thickness readings are supplied per-problem. We NEVER reproduce ASME Section II-D allowable-stress tables, UCS-66 curve values, or any real code table. Every worked calculation runs on invented-but-realistic values stated in the stem.
3. **Original "PressurePass Practice Vessel File"** — an invented plant's set of 6–8 pressure-vessel data sheets (U-1-style nameplate data, thickness-survey CMLs, invented joint-efficiency practice table clearly labeled PressurePass-original) so every calculation and record-review drill is computable without owning any code. Same tactic as WeldPass Book 2's "Sample Specification Rev.A" and Book 3's "Practice Clause Set". Carries an end-of-file VALUES-INDEX comment as single source of truth.
4. **Formulas:** the physics/engineering formulas themselves (t = PR/(SE−0.6P), corrosion rate = Δt/Δtime, 0.433 psi/ft static head, 0.7 fillet throat↔leg factor) are facts/ideas, not expression — teach them in original words with original derivation-lite explanations. Never reproduce the code's surrounding text, conditions tables, or figures.

**Disclaimers (front matter, REQUIRED):** not affiliated with, authorized by, endorsed by, or sponsored by the American Petroleum Institute (API), ASME, or ASM International; API 510®-adjacent marks used nominatively to identify the exam only; book contains no text from any API/ASME publication; readers must use the current official editions per the API effectivity sheet for exam prep.

## 3. Exam facts the book is built around (all [VERIFY] until SME-cleared)

From the official BOK (Sept 2025 / Jan 2026 / May 2026 cycle) + API exam pages:

- 170 questions, 140 scored; **110 closed-book (2.75 h) + 60 open-book (3.75 h)**; 7.5-h exam day; CBT at Prometric; reference PDFs on-screen for the open-book half. `[VERIFY]`
- Three windows/yr (Jan / May / Sep). Eligibility by education+experience ladder. `[VERIFY]`
- **Reference publications (the "effectivity stack"):** API 510; API RP 571 (15 listed damage mechanisms only — see §5); API RP 572 (incl. Annexes A–B, not C); API RP 576 (body only, no annexes); API RP 577 (entire); API RP 578 (entire); ASME V (Articles 1, 2, 6, 7, 23/SE-797 only); ASME VIII Div 1; ASME IX (welding only, no brazing); ASME PCC-2 (14 listed articles: Article 101 Introduction + 13 repair-technique articles). `[VERIFY against the September 2026 BOK/effectivity sheet before publish — see §8 gate 0]`
- Candidates must handle **both US customary and SI units**. `[VERIFY]`
- BOK Section I explicitly lists 22 engineering topics **excluded** from the exam (external-pressure calcs, flange calcs, relief sizing, Zick analysis, etc.) — the book teaches this exclusion list as strategy (what NOT to study), a differentiator no competitor leads with.

## 4. Architecture — four-part structure mirroring the real exam's two halves

- **Part 1 — The exam, decoded (shared method):** how the 7.5-h day runs; closed vs open book psychology; the effectivity-sheet system (which editions apply); eligibility ladder; scoring and the 45–68% pass-rate reality; the official exclusion list as a study-scope weapon; how on-screen PDF navigation differs from paper (search, bookmarks, no tabs).
- **Part 2 — Closed-book core (working knowledge, ~7 chapters):** API 510 code knowledge (scope, definitions, inspection types & intervals, data evaluation, repairs/alterations/rerating authority chain); damage mechanisms (the 15 tested API 571 mechanisms, each on the fixed template: what it is / where it lives / what it looks like / critical factors / on the test); pressure-relieving devices (API 576); welding for inspectors (API 577 + API 510/ASME VIII welding rules); the WPS/PQR/WPQ review workshop (Section IX essential-variables method under the BOK's stated single-process/P-No. 1-3-4-5-8 limits); NDE methods (ASME V Articles 1, 2, 6, 7, SE-797); material verification (API 578); repair methods (the 13 tested PCC-2 repair-technique articles (of 14 BOK-listed incl. the 101 Introduction) as a decision map).
- **Part 3 — The calculation bench (flagship differentiator):** nine "stations" tracking BOK Section I exactly — (1) corrosion rate, metal loss, remaining life, remaining corrosion allowance, inspection intervals; (2) joint efficiency selection logic (weld categories → RT level → E); (3) static head (0.433 psi/ft; vessel vs part MAWP); (4) internal pressure: shell/head required-thickness and MAWP (cylindrical UG-27-type, ellipsoidal/hemispherical UG-32-type); (5) pressure-test pressures with temperature correction; (6) impact-test exemption logic (MDMT concept flow); (7) fillet-weld throat↔leg conversion + attachment welds at openings; (8) nozzle-reinforcement concepts (no full calcs — mirrors BOK); (9) external pressure rules-only awareness. Every station: taught method → 2–3 fully worked examples on Practice Vessel File data → drill set. All inputs invented and stated per-problem.
- **Part 4 — Open-book navigation training:** structure maps ("what lives where") for API 510, 571, 572, 576, 577, 578, ASME V/VIII/IX, PCC-2 — locations only, every location claim `[VERIFY]`-tagged; find-the-paragraph timed drills; the 60-question open-book pacing method (3.75 min/Q).
- **Part 5 — Simulation:** full closed-book sim exam (110 Qs, timed 2.75 h) + full open-book sim exam (60 Qs, timed 3.75 h) — mirroring the real 170-Q day; rapid-fire last-night drill.
- **Back matter:** formula card (original layout), units/conversion sheet, glossary, exam-day checklist, cross-sell to WeldPass CWI series (shared audience) and forward-sell to PressurePass Books 2–3.

## 5. Scope & content targets

- **~740 practice items** (market as "700+ practice questions" — series-topping; WeldPass Book 1 = 580, Book 3 = 600). Indicative split: Part 1–2 chapter drills ~305 · calculation bench ~80 · navigation drills ~50 · mixed reviews 3×20 · sims 110+60 · rapid-fire ~60.
- **~497 pp** PDF (built 2026-07-10; original ~340–380 pp estimate under-counted the dual-unit calculation bench + Practice Vessel File — legitimate, 1.50 items/page vs WeldPass B3 1.85), 6×9 in, Grade 8–10 technical reading level. KDP print cost ~$6.96; well under the 828-pp 6×9 limit.
- **Item format (series-locked):** teaching beats *what it is / why it matters / on the test / memory hook*; MCQ blocks (4 options, no all/none-of-above), `**Q1.**` stems / `**Q1: B**` keys / `A.`–`D.` force-broken by build regex; answer-key letter balance ~25% each (run rebalance script — drafters skew B). Calculation drills show full worked solutions step-by-step in the key.
- **The 15 tested API 571 damage mechanisms (from the official BOK):** amine SCC, atmospheric corrosion, boiler-water/condensate corrosion, brittle fracture, caustic corrosion, caustic SCC, chloride SCC, corrosion under insulation, erosion/erosion-corrosion, high-temp H2/H2S corrosion, high-temperature hydrogen attack, HCl corrosion, naphthenic acid corrosion, sulfidation, wet H2S damage (blistering/HIC/SOHIC/SSC), + Section 2 terms. Chapter 5 covers exactly these — no more (scope discipline is a selling point).

## 6. Build & tooling (clone from WeldPass Book 3)

- **Folder:** `PressurePass-API/Book-01-Vessels/`. **SLUG:** `API510-Inspector`. **AUTHOR:** Cole Brandt.
- Copy `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `kdp_style.css` from `WeldPass-CWI/Book-03-CodeNav/`; edit constants only (SLUG, AUTHOR, PAGE_COUNT, cover strings, CHAPTER_ORDER). Do NOT introduce `format_cover.py`.
- Build: `python3 generate_book.py` → KDP PDF + EPUB + DOCX; EPUB cover renamed to SLUG before EPUB build; 0-blank-page and force-break QA same as Book 3.
- **Cover:** live-text-on-text-free-photo pattern (never AI-baked lettering). **New series identity:** industrial refinery/pressure-vessel photography, safety-orange + charcoal/steel palette (distinct from WeldPass blue). Hi-res text-free source photo (Pexels/Unsplash, license recorded in `cover/front-art-SOURCE.txt`). Front: PRESSUREPASS eyebrow · "API 510 EXAM STUDY GUIDE 2026-2027" · "Pressure Vessel Inspector Certification" · "700+ practice questions · full calculation workshop · closed-book + open-book sim exams" · Cole Brandt. Spine: "API 510 PRESSURE VESSEL INSPECTOR". Back: WHAT'S INSIDE + API/ASME non-affiliation disclaimer; barcode corner clear (KDP overlays its own).

## 7. Pricing & listing

- **Paperback $41.99 / Kindle $9.99 + KDP Select.** Anchors: ASME incumbent $179; dead competitor $42.99; WeldPass Book 3 $41.99. Premium-flagship posture.
- **KDP-LISTING.md:** title "API 510 Exam Study Guide 2026-2027" + subtitle rich in long-tail ("Pressure Vessel Inspector Certification Prep — 700+ Practice Questions, Calculation Workshop, Closed-Book & Open-Book Exams"); 7 keywords seeded: `api 510 study guide`, `api 510 practice questions`, `pressure vessel inspector`, `api 510 exam prep`, `pressure vessel inspection code`, `api inspector certification`, `api 570` (adjacency capture) — all `[VERIFY market]`; categories: Technology & Engineering › Industrial Technology (or › Welding shelf we already rank in) + Study Aids › Professional & Career Exams `[VERIFY]`; description leads with the "45–68% pass rate — navigate, calculate, pass" hook. Nominative use of "API 510" (exam identification) is standard shelf practice; disclaimer carries the trademark statement.

## 8. Gates before publish (WeldPass discipline + one new gate)

0. **NEW — Effectivity-cycle gate:** this book launches into the **September 2026** exam cycle. API has already announced an updated BOK + effectivity sheet for Sept 2026. Before the SME pass, reconcile the manuscript against the Sept-2026 BOK (topic list, reference editions, any added/dropped damage mechanisms or PCC-2 articles) and re-date the book accordingly. The design above is based on the Sept-2025→May-2026 BOK, which is the current published baseline.
1. **SME GATE** — `SME-PUNCHLIST.md`: every real paragraph/table/article location, every exam-logistics number (170/140/110/60, hours, windows, pass rates), every eligibility claim, all 15 damage-mechanism scope claims → `[VERIFY]` rows; cleared only by an API-510-certified inspector or against current official documents. Highest-risk category: Part 4 navigation-map location claims (same as WeldPass Book 3).
2. **Copyright scan** — whole-book, zero API/ASME text or close paraphrase; Practice Vessel File values internally consistent with its VALUES-INDEX.
3. **Answer-key balance + build-clean** (0 blank pages, force-broken rendering, worked-solution formatting).
4. **KDP-LISTING.md finalized** (keywords/categories confirmed, pricing locked).
5. **Cover** wrap + eBook at final page count (re-run compose_cover.py if PAGE_COUNT changes).
6. User commits git manually (never auto-commit kbp/ books). No publish/upload actions by agents. Conservative KDP posture throughout.

## 9. Out of scope (YAGNI)

- API 570 / 653 content (Books 2–3 — same skeleton, different BOK; do not pre-build).
- API 571 standalone, 580/RBI, 936, SIFE/TES source-inspector certs.
- External-pressure calculations, flange calcs, relief-device sizing and the rest of the BOK's 22-item exclusion list (teaching the *existence* of the list is in scope; teaching the excluded math is not).
- Reproducing any real allowable-stress values, UCS-66 curves, or code tables — even "just one row".
- A combo 510+570+653 mega-volume (that's the incumbent's lane; our edge is the focused per-cert flagship).
