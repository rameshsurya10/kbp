# PressurePass Book 3 — API 653 Aboveground Storage Tank Inspector Exam Prep

**Date:** 2026-07-20
**Series:** PressurePass — API fixed-equipment inspector exam-prep line, **Book 3 of 3 (final)**.
Series: Book 1 = API 510 (Pressure Vessels, PUBLISHED) → Book 2 = API 570 (Piping, PUBLISHED) → **Book 3 = API 653 (Aboveground Storage Tanks, this doc)**.
**Pen name:** Cole Brandt (same as Books 1–2 + WeldPass — deliberate cross-sell).
**Status:** Design approved 2026-07-20. Grounded in the **official, currently-live API 653 Body of Knowledge (March / July / November 2026 cycle, "Replaces March 2025")**, fetched from api.org and saved to `.superpowers/sdd/API653-BOK-2026.txt`. Next step: implementation plan (writing-plans).

This is the **API-653 transplant of the proven, published Books 1 (API 510) and 2 (API 570) model.** Everything not called out as an API-653 difference is inherited from `2026-07-15-pressurepass-book2-api570-design.md`. Read this alongside that doc.

---

## 1. Decision record — why API 653, why now

Book 3 completes the API inspection-cert series selected by the 2026-07-06 deep-research run. It inherits the verified niche thesis (empty Amazon shelf, $179 all-three ASME incumbent, copyright-safe navigate-and-calculate model). API 653 is the **highest-population** of the three certs (aboveground storage tanks span refineries, terminals, pipeline/midstream, and bulk storage), so the audience is the broadest of the series. Cross-sells to Books 1 & 2 and the WeldPass CWI line.

**Advantage (same as Book 2):** API 653's 2026 BOK is already published and effective (March/July/Nov 2026), so Book 3 is grounded on live documents — Gate 0 is light (confirm no newer effectivity sheet before publish).

## 2. HARD RULE — copyright (account posture)

Reproduce **NO** text or tables from API 653, API 650, API RP 571/575/576/577/651/652, ASME BPVC Section V, or Section IX — not a sentence, not a close paraphrase, not a reproduced table (not even one row of API 653 Table 4.2 joint-efficiency values, an API 650 allowable-stress value, or a settlement-acceptance table). Same discipline that passed clean on Books 1 & 2.

**Copyright-safe apparatus — inherited instruments + tank-specific dataset:**

1. **Locations-and-concepts only.** Drills cite paragraph/table/annex numbers and topics; never quoted or closely-paraphrased code text. Red-flag words ("shall be/shall not", long quoted strings) are forbidden.
2. **All numeric inputs stated in the problem stem** — invented, realistic values (shell-course thicknesses, tank diameter D, specific gravity G, allowable stress S, joint efficiency E, settlement readings). NEVER reproduce a real API 653/650 table value.
3. **🆕 Original "PressurePass Practice Tank File"** — an invented aboveground storage tank (verify the plant/tank name is not a real facility): shell-course data (diameters, nominal thicknesses, materials, corrosion allowance), bottom-plate thickness readings, a settlement-survey point set (for cosine-curve/edge-settlement drills), roof and nozzle data, and dated thickness histories per location. Feeds every calculation-bench station. Carries an end-of-file `VALUES-INDEX` HTML comment as the single source of truth. Tank-side analog of Book 2's Practice Piping Circuit File.
4. **Joint-efficiency drills** use invented practice E-selection values in the stem (teach the API 653 Table 4.2 / API 650 §8.1 *lookup method*; never reproduce the real table).
5. **Formulas as facts.** `remaining life = (t_actual − t_min)/CR`; corrosion averaging; **max fill height `H = S·E·t_min / (2.6·D·G)`** (BOK states this formula is provided in-exam — teach it in original words with original worked examples); settlement cosine-curve fit — all taught in original prose with original worked examples. Never copy the code's surrounding text.
- Front matter carries API/ASME/ASM non-affiliation + no-reproduction disclaimers.

## 3. Exam facts the book is built around (all [VERIFY] until SME-cleared)

From the official BOK (March/July/Nov 2026), fetched 2026-07-20:

- 170 questions, 140 scored (30 pretest); **110 closed-book (2.75 h) + 60 open-book (3.75 h)** `[VERIFY]`; 7.5-h CBT day at Prometric with on-screen reference PDFs.
- **Three windows/yr: March / July / November** `[VERIFY]` (NOTE: different from 510's Jan/May/Sep and 570's Feb/Jun/Oct — highest cross-contamination risk with the sister books).
- Both US customary and SI units; some API 653 tables are single-unit (e.g., Table 4.1a/4.1b) and must be used as the question presents `[VERIFY]`.
- **Reference stack (Gate 0 confirms editions):** `[VERIFY]`
  - API Standard **653** (Tank Inspection, Repair, Alteration, Reconstruction) — the core code; entire document in scope unless excluded.
  - API Standard **650** (Welded Steel Tanks for Oil Storage) — the tank design/construction code (the API-653 analog of B31.3/ASME VIII).
  - API RP **571** — **10 listed damage mechanisms** (see §5) + Section 2 terms.
  - API RP **575** (Inspection Practices for Atmospheric & Low-pressure Storage Tanks) — the AST inspection-practice reference (analog of 570's RP 574 / 510's RP 572); all of RP 575 applies unless excluded.
  - API RP **576** — **only §4.3.2 and §6.7** (weight-loaded pressure/vacuum-relief valve; minimal).
  - API RP **577** (Welding Processes, Inspection, Metallurgy).
  - API RP **651** (Cathodic Protection of Aboveground Petroleum Storage Tanks) — tank-unique; with a stated "not examined on" exclusion list.
  - API RP **652** (Lining of Aboveground Petroleum Storage Tank Bottoms) — tank-unique.
  - ASME BPVC Section **V** — Articles **1, 2, 6 (incl. Mandatory Appendix II), 7 (MT yoke & prod only, excluding T-765/T-766), 23 (SE-797 only)**. (Same article set as Book 1; NOT Book 2's added Art 9/10.)
  - ASME BPVC Section **IX** — welding only, no brazing; **PQR/WPS on the exam will not include heat-treatment requirements** `[VERIFY]`.
- **Excluded-topics lists** (BOK Section I.B "calculations candidates will NOT know", the API 650 new-tank-design exclusions, and the RP 651 "not examined on" list) — taught as a study-scope weapon, same as Books 1 & 2.

## 4. Architecture — same 5-part structure, tank content

- **Part 1 — The exam, decoded:** 7.5-h day; closed vs open book; the effectivity-sheet system; eligibility ladder; scoring/pass-rate reality (no numeric pass-rate asserted); the excluded-topics lists as a scope weapon; on-screen PDF navigation.
- **Part 2 — Closed-book core (~7–8 chapters):**
  - **API 653 code knowledge** — scope, definitions, inspection types & intervals, suitability-for-service, and the **repair/alteration/reconstruction/rerating authority chain** (API 653 handles this itself — there is NO PCC-2 in this book).
  - **Tank damage mechanisms** — the 10 tested API 571 mechanisms (fixed template) — see §5.
  - **API 575 AST inspection practices** — external/internal inspection, floor/shell/roof/appurtenances, measurement-thickness (MRT/minimum-remaining-thickness) practice, inspection intervals.
  - **API 651 cathodic protection** — corrosion of aboveground tanks, CP methods/monitoring (tank-unique chapter, no analog in Books 1–2).
  - **API 652 tank-bottom linings** — lining types, selection, inspection (tank-unique chapter).
  - **Pressure/vacuum relief** (RP 576 §4.3.2 + 6.7 — minimal, weight-loaded PV valve).
  - **Welding for inspectors** (RP 577 + API 650/653 welding rules).
  - **WPS/PQR/WPQ review workshop** (Section IX; note the heat-treatment exclusion vs Books 1–2).
  - **NDE methods (ASME V)** — Articles 1, 2, 6, 7 (yoke/prod), 23 (SE-797).
- **Part 3 — The calculation bench (flagship) — 9 stations = the BOK's 9 tank calc categories:**
  1. **Metal loss / corrosion averaging, corrosion rate, remaining life, remaining corrosion allowance, inspection interval** (API 653 §4/§6, API 575 §7.1/7.2).
  2. **Joint efficiency E** (API 653 Table 4.2 / §12; API 650 §8.1) — feeds min-thickness & fill-height.
  3. **Maximum fill height (hydrostatic)** `H = S·E·t_min / (2.6·D·G)` (API 653 §4.3.3.1) — the signature AST calc.
  4. **Weld sizes for shell & roof openings.**
  5. **Hot tapping.**
  6. **Settlement evaluation** — cosine-curve (planar/rigid tilt vs out-of-plane) and edge-settlement acceptance (API 653 Annex B). The genuinely tank-unique math.
  7. **Number of settlement measurement points.**
  8. **Impact-test exemption.**
  9. **Existing tank shell minimum thickness.**
  - Each station: taught method (original words, both units) → 2–3 fully worked examples on Practice Tank File data → drill set with full worked-solution keys. All inputs invented and stated per-problem.
- **Part 4 — Open-book navigation training:** structure maps for all **10 documents** (API 653, 650, 571, 575, 576, 577, 651, 652, ASME V, ASME IX); find-the-paragraph timed drills; every location `[VERIFY]`-tagged (→ `SME-PUNCHLIST-LOCATIONS.md`).
- **Part 5 — Simulation:** full closed-book sim (110 Q, 2.75 h) + full open-book sim (60 Q, 3.75 h) + rapid-fire last-night drill (60 flashcards).
- **Back matter:** original-layout formula card (remaining life, corrosion averaging, max fill height, settlement), units/conversion sheet, glossary, exam-day checklist, cross-sell to WeldPass + Books 1 & 2 (both PUBLISHED — "completes the series"), review ask, disclaimers, no fabricated author credentials.

## 5. Scope & content targets (exact parity with Books 1 & 2)

- **745 practice items** = **685 MCQ + 60 rapid-fire flashcards**. Indicative per-file budget mirrors Book 2; finalized in the plan.
- **~340–530 pp**, 6×9, Grade 8–10 technical (dual-unit calc bench + Practice Tank File push page count up as in Books 1–2). Well under KDP's 828-pp 6×9 limit.
- **Item format (series-locked):** teaching beats (*what it is / why it matters / on the test / memory hook*); MCQ 4 options A–D (no all/none-of-above); `**Qn.**` stems / `**Qn: X**` keys force-broken by the build regex; answer-letter balance ~25% each; calculation keys show full worked dual-unit solutions; every numeric key recomputed before a chapter is done. Gameability defenses baked in from Task 1 (keyed-longest ≤35% by >10%-margin metric; no distractor-only/keyed-only em-dash/absolutes; `[VERIFY]` keyed-only and stripped pre-publish via `strip_verify.py`).
- **The 10 tested API 571 tank damage mechanisms** (RP 571 paragraph numbers): Atmospheric Corrosion (3.8), **Brittle Fracture (3.11)**, Caustic Corrosion (3.14), Caustic SCC (3.15), **Concentration Cell Corrosion (3.19)**, CUI (3.22), **Ethanol SCC (3.28)**, MIC (3.45), Soil Corrosion (3.57), **Sulfuric Acid Corrosion (3.62)** + Section 2 terms. **Bolded four are tank-specific and are NOT in Book 1's (vessel) or Book 2's (piping) sets.** Ten mechanisms, no more — scope discipline is a selling point.

## 6. Build & tooling (clone from Book 2 — `Book-02-Piping/`)

- **Folder:** `PressurePass-API/Book-03-Tanks/`. **SLUG:** `API653-Inspector`. **AUTHOR:** Cole Brandt. **Internal TITLE:** "API 653 Exam Prep 2026-2027".
- Copy `generate_book.py`, `compose_cover.py`, `compose_paperback.py`, `strip_verify.py`, `kdp_style.css` from `Book-02-Piping/`; edit constants only (TITLE, SUBTITLE, SLUG, CHAPTER_ORDER). Do NOT introduce `format_cover.py`.
- Build → KDP PDF + EPUB + DOCX; publish edition built from `manuscript-publish/` with `[VERIFY]` stripped.
- **Cover:** the **cinematic trade-cover style adopted for Book 2** — full-bleed vanishing-point photo + Montserrat (small orange PRESSUREPASS mark, tracked tagline, big tracked "API 653 / EXAM PREP", gold subtitle, selling line + Cole Brandt at bottom, soft scrims, no bars). Use a **storage-tank photo** (tank farm / a row of aboveground tanks with depth) — distinct image, same treatment, so all three covers read as one series. Hi-res text-free source (Unsplash/Pexels, license recorded in `cover/front-art-SOURCE.txt`). Spine "API 653 STORAGE TANK INSPECTOR". Reuse the Montserrat fonts already in the repo.

## 7. Pricing & listing (parity)

- **Paperback $41.99 / Kindle $9.99 + KDP Select.**
- **KDP-LISTING.md:** KDP title "API 653 Exam Prep 2026-2027" (matches the cover, per the Book-2 lesson that KDP requires title=cover; do NOT use "Study Guide"); keyword-rich subtitle reflecting the cover ("Aboveground Storage Tank Inspector — 685 Practice Questions, Calculation Workshop & 2 Simulated Exams"); 7 long-tail keywords not duplicating title words (e.g., `api 653 practice test questions and answers`, `aboveground storage tank inspection`, `api 650 welded steel tanks exam`, `tank settlement evaluation`, `api 510 570 inspector study`, `tank shell corrosion remaining life`, `api icp authorized tank inspector`) — all `[VERIFY market]`; categories Test Preparation + Engineering (Petrochemical/Industrial) `[VERIFY]`; description leads with the navigate/calculate/pass hook; no pass-rate figure. Description ≤4000 chars (Book 2 lesson — the full draft ran over; keep it trimmed).

## 8. Gates before publish (Books 1–2 discipline)

0. **Effectivity-cycle gate (light):** grounded on the live March/July/Nov 2026 BOK + effectivity sheet; re-check api.org that nothing supersedes it before the SME pass, re-date if so.
1. **SME GATE** — `SME-PUNCHLIST.md`: every real location, exam-logistics number (170/140/110/60, hours, March/Jul/Nov windows), eligibility, the 10-mechanism scope, ASME V article scope, RP 576 §4.3.2/6.7 scope, RP 651 exclusions, all calc-location citations → `[VERIFY]` rows cleared against the BOK / api.org / authoritative public literature (same method that cleared Books 1 & 2). Highest-risk: Part 4 navigation-map locations + the settlement/fill-height calc-location citations.
2. **Copyright scan** — whole-book, zero API/ASME text or close paraphrase; Practice Tank File internally consistent with its VALUES-INDEX; confirm no real API 653/650 table value appears.
3. **Answer-key balance + build-clean** (0 blank pages, force-broken rendering, worked-solution format; every numeric key recomputed by an independent script — Book 2 lesson: never trust the implementer's own numbers).
4. **KDP-LISTING.md finalized** (keywords/categories confirmed, pricing locked, title=cover).
5. **Cover** wrap + eBook at final page count.
6. **strip_verify.py** run into `manuscript-publish/` (tags are an answer leak); 4-option integrity re-verified post-strip.
7. **User commits git manually + uploads.** No publish/upload actions by agents.

## 9. Out of scope (YAGNI)

- ASME PCC-2 and ASME B16.5 (not in the API 653 BOK).
- API 650 **new-tank design** calculations beyond what the BOK explicitly includes (the BOK excludes most new-tank design; teach the exclusion, not the math).
- The RP 651 topics on the BOK's "not examined on" list.
- Reproducing any real API 653/650 table value (joint efficiency, allowable stress, settlement acceptance) — even one cell.
- A combined 510+570+653 mega-volume (the incumbent's lane; our edge is the focused per-cert flagship, now completed as a 3-book set).
