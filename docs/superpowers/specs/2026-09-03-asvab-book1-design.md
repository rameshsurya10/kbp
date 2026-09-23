# ASVAB Exam Prep — Book 1 — Design

**Date:** 2026-09-03 · **Status:** DESIGN (awaiting user review) · **Series:** new vertical, first title
**Working dir (to create):** `/home/development1/Desktop/kbp/ASVAB/Book-01-Full-ASVAB/`

## 1. Decision record — why this vertical

Four titles are live (CodePass ICC ×2 pending, PressurePass API ×3, WeldPass CWI) and the catalogue
grosses roughly **$306/month at best**. A BSR sweep on 2026-09-03 established why, and it was a
systematic error rather than bad luck: three verticals in a row were selected for *weak competitors*
without ever measuring *market size*.

Measured Best Sellers Rank, US Books (public BSR→units heuristics; order-of-magnitude only):

| Vertical | Top-3 BSR | Est. sales |
|----------|-----------|-----------|
| **ASVAB** | **#420 · #4,953 · #19,171** | 10–200/day |
| Journeyman electrician | #21,149 · #31,004 · #35,161 | 5–15/day |
| ICC (CodePass) | #452k · #717k · #751k | ~1 per 1–3 weeks |
| CWI (WeldPass) | #451k · #499k · #503k | ~1 per 1–3 weeks |
| API (PressurePass) | #1,051,140, two unranked | near zero |

**ASVAB is ~50× the electrician market and ~1000× the ICC market**, with *fewer* competitors
(378 results vs the electrician shelf's 787).

**Why not electrician:** the top four electrician titles all published Nov–Dec 2025, ahead of the
2026 code year; both June-2026 entrants sit at #47k–101k. The window was Q4 2025. Worse, the 2026
NEC is the most restructured edition in years (new Article 750, Chapter 2 reorganised, Chapter 8
loses stand-alone status) and **is not freely verifiable** — NFPA LiNK requires an account and
UpCodes serves only chapter titles. A navigation-first book cannot be built on nine chapter titles.

**Why not F3 Fire Plans Examiner:** same NFPA verification wall for 35% of the exam.

**What ASVAB changes:** there is **no code book at all**. Content is arithmetic, vocabulary,
paragraph comprehension, general science, electronics, mechanical and spatial reasoning — general
knowledge. The copyright-and-verification constraint that shaped every previous title does not apply.

**The honest trade-off, recorded so it is not forgotten:** that constraint was also the moat.
"We teach code navigation and verified every pointer" does not exist here. ASVAB is a quality fight
against well-reviewed incumbents (77–84% five-star; no quality gap to exploit) in the category where
AI-churned prep is thickest. We are trading *a defensible niche with no buyers* for *a large market
with a real fight*. The catalogue's weakest point — **zero reviews across four live titles** — is a
bigger barrier here than the disclaimer in §3.

## 2. Verified exam facts (Gate 0)

Sourced from the official DoD site `officialasvab.com`, retrieved 2026-09-03.

### Subtests — ten, across four domains

| Subtest | Measures | Domain |
|---------|----------|--------|
| General Science (GS) | physical and biological sciences | Science/Technical |
| Arithmetic Reasoning (AR) | arithmetic word problems | Math |
| Word Knowledge (WK) | word meaning in context; best synonym | Verbal |
| Paragraph Comprehension (PC) | obtaining information from written passages | Verbal |
| Math Knowledge (MK) | high-school mathematics principles | Math |
| Electronics Information (EI) | electricity and electronics | Science/Technical |
| Auto Information (AI) | automobile technology | Science/Technical |
| Shop Information (SI) | tools, shop terminology and practices | Science/Technical |
| Mechanical Comprehension (MC) | mechanical and physical principles | Science/Technical |
| Assembling Objects (AO) | how an object looks when its parts are assembled | Spatial |

**Paper-and-pencil differences:** AI and SI are combined into a single subtest labelled **AS**, and
**AO IS administered on paper (25Q/15min)**. The book must state this; a reader sitting the paper test is preparing
for a different instrument.

### Scoring

- Subtest scores are **Standard Scores**: about half the population scores at or above 50; about
  16% at or above 60.
- **AFQT is computed from four subtests only: AR, MK, PC, WK.** It determines enlistment
  eligibility. The other six affect job placement.
- AFQT is reported as a **percentile, 1–99**, against a reference group of 18–23 year olds who took
  the ASVAB in a **1997 national norming study**. A reader's percentile compares them to a fixed
  1997 cohort, not to this year's applicants.

### CAT-ASVAB

Computer-adaptive: items are drawn from a pool spanning very easy to very hard, and after each item
the next is selected to match the examinee's estimated ability. This yields higher score precision
and **shorter tests** than paper. Paper administers identical items to everyone.

### Open `[VERIFY]` items

- **Per-subtest question counts and time limits** for both CAT and P&P — not published on the pages
  consulted. Must be resolved before the practice tests are built, or the book must describe test
  length in general terms and direct readers to officialasvab.com.

## 3. Positioning constraints — DoD's anti-deceptive-prep statement

`officialasvab.com` publishes *"Official Statement Regarding Deceptive ASVAB Test Preparation
Claims."* It states the ASVAB Enlistment Testing Program does **NOT**:

- provide actual test questions to any third-party test preparation service;
- endorse any paid program claiming to guarantee passing scores;
- recommend specific commercial ASVAB prep courses **or study guides**;
- authorize any entity to sell "correct answers" to the test.

It further names the only preparation it recommends: high-school/college coursework in mathematics,
English and science; **free** practice material at `asvabprogram.com/student` and
`officialasvab.com/applicants/sample-questions`; and the Army's **free** programs at
`march2success.com`.

**Binding rules for this book:**

1. **Never claim to contain actual ASVAB questions.** Every item is original.
2. **Never guarantee a score, a percentile, or enlistment eligibility.**
3. **Never imply DoD endorsement, affiliation or approval.**
4. Front matter states plainly that this is an independent study aid, that free official practice
   material exists, and where to find it. Naming the free alternatives is both honest and a
   credibility signal; hiding them is the behaviour the disclaimer warns against.
5. Marketing copy is bound by the same four rules.

## 4. The differentiator

This market has no navigation moat, so the book needs a genuine angle. The official source supplies
one: **the CAT-ASVAB is adaptive, and prep books overwhelmingly teach paper-test habits.**

On an adaptive test the examinee **cannot skip, cannot return, and cannot change an answer**, and
early items disproportionately shape the ability estimate that drives item selection. Standard
advice — skim first, skip the hard ones, come back at the end — is actively harmful on CAT.

**Positioning: "The test adapts. Your strategy should too."**

This is defensible because it is *true and sourced*, it is *absent from competitors*, and it costs
nothing to verify. The 1997 norming-sample detail (§2) serves the same purpose: specifics that only
come from reading the primary source.

## 5. Interior architecture (800 items)

| Part | Content | Items |
|------|---------|-------|
| 1 | **The ASVAB Decoded** — the ten subtests; AFQT vs line scores; CAT vs paper; what adaptive testing changes about how to answer; the 1997 norming reference | — |
| 2 | **Diagnostic** — a short test per subtest so the reader learns where their time is worth spending | 60 |
| 3 | **AFQT Core** — AR, MK, WK, PC taught then drilled (the eligibility-deciding four) | 240 |
| 4 | **Technical & Spatial** — GS, EI, AI, SI, MC, AO for job placement | 180 |
| 5 | **Two full practice tests**, fully worked (160 items each) | 320 |
| 6 | Back matter — formula card, 200-word high-frequency vocabulary list, score-tracking sheet | — |

**Total = 800 items** (60 diagnostic + 420 practice + 320 across two tests).

### Item allocation

| Subtest | Diagnostic | Practice | Per test ×2 |
|---------|-----------|----------|-------------|
| AR | 6 | 70 | 30 |
| MK | 6 | 70 | 30 |
| WK | 6 | 60 | 25 |
| PC | 6 | 40 | 15 |
| GS | 6 | 35 | 12 |
| EI | 6 | 30 | 10 |
| AI | 6 | 30 | 10 |
| SI | 6 | 30 | 10 |
| MC | 6 | 35 | 12 |
| AO | 6 | 20 | 6 |
| **Total** | **60** | **420** | **160 each** |

AFQT subtests take **240 of 420** practice items (57%) — the AFQT weighting, made concrete.

## 6. QA harness

Most of the CodePass harness carries over; two gates change.

**Carried over unchanged:**
- `measure.py` — item counts, 4-option integrity, letter balance ~25%, no run >2, no repeated
  4-window, keyed-longest ≤35% (≤27% at >10% margin). **Run per file**; these gates are
  mathematically meaningless on a concatenation.
- `absolutes.py` — absolute-word rate, keyed vs distractor, gap ≤8 points **in either direction**.
- `intra_overlap.py` — chapter-to-chapter convergence, gate 4.0%.

**Dropped:** `citation_check.py` and `overlap.py` (cross-book). There are no code citations, and
there is no prior ASVAB title to compare against. `intra_overlap.py` still applies.

**Replaced:** `scenario_gate.py`. ASVAB items are direct questions, not scenarios, so the
scenario rule does not apply. It is replaced by:

**NEW — `answer_check.py`, and this is the significant one.** For AR and MK, every item is a
self-contained mathematics problem, which means **the keyed answer can be machine-verified**, not
merely reviewed. The gate parses each math item, evaluates it independently with `sympy`, and
confirms the keyed option equals the computed result. Any mismatch is a hard failure.

This is a stronger guarantee than anything in the CodePass books, where correctness ultimately
rested on an SME punchlist. Here, roughly a third of the book is provably correct. It should be
treated as the book's core quality claim, and stated in the marketing.

**NEW — `distractor_check.py`.** For math items, every distractor must correspond to a *named
plausible error* (sign flip, wrong operation order, using diameter for radius, forgetting to
convert units) rather than a random number. The gate requires each answer key to name the error each
distractor represents — the "Wrong paths" pattern that produced the strongest pages in Book 1.

## 7. Production targets

| Item | Value |
|------|-------|
| Trim | 6 × 9 |
| Estimated pages | ~400 (ASVAB items are short, but worked answers with "Wrong paths" run long; the #2 seller at BSR #4,953 is 330pp) |
| Paperback price | **$46.99** — the shelf's standard price point, held by four of the top titles |
| Estimated print cost | ~$5.80 |
| Estimated royalty | **~$22.39/copy** (0.60 × 46.99 − (1.00 + 400 × 0.012)) |
| Kindle | $9.99 |
| Pen name | NEW — military/education persona. Not Marcus Vance (fire/building codes) or Cole Brandt (petroleum/welding) |
| Cover | Same live-composited 300 DPI pipeline. `SAFE = round(0.45 * DPI)`. Distinct palette from CodePass navy/oxblood and PressurePass navy/gold |

## 8. Build tooling

Clone from `CodePass-ICC/Book-02-Fire-Inspector-II/`: `generate_book.py`, `kdp_style.css`,
`strip_verify.py`, `compose_cover.py`, and the `qa/` harness. No `format_cover.py`.

**Two traps carried forward from the CodePass build, both already paid for:**

1. **`generate_book.py` defaults to `manuscript/`, which contains `[VERIFY]` tags.** A publish build
   MUST run as `MANUSCRIPT_DIR_OVERRIDE="$PWD/manuscript-publish" python3 generate_book.py`.
   Running it the obvious way silently ships every annotation tag into the PDF. **Invert this
   default in the clone rather than documenting around it.**
2. **`CHAPTER_ORDER` must stay glob-driven.** Book 1 shipped a hand-listed order trimmed to two
   stubs and silently omitted every chapter while reporting success.

## 9. Risks and mitigations

| Risk | Severity | Mitigation |
|------|----------|------------|
| No moat — commodity quality fight | **High** | The adaptive-testing angle (§4); machine-verified math (§6); "Wrong paths" distractor explanations |
| Zero reviews vs incumbents' 210–571 | **High** | Unresolved. This is the catalogue's standing weakness and a marketing problem, not a content one — see §10 |
| DoD anti-prep disclaimer | Medium | The four binding rules in §3; name the free alternatives openly |
| Free official alternatives (march2success) | Medium | Compete on structure and explanation, not on question volume; never pretend free options don't exist |
| Question counts/time limits unverified | Medium | `[VERIFY]`; resolve before practice tests, or describe length generally and point to officialasvab.com |
| AI-churn saturation | Medium | 378 results is *below* the electrician shelf's 787; the weak tail (#56k, #128k, #164k with 2–45 ratings) shows entry is possible |

## 10. The open question this design does not solve

Four live titles have produced approximately zero sales, and **none has ever been marketed** — no
ads, no review generation, A+ Content built but upload unconfirmed. This design fixes *niche
selection*, which was demonstrably a real error. It does not address promotion.

Publishing a fifth title into a better market without marketing it would test one hypothesis and
leave the other untested. **The launch plan matters at least as much as the manuscript**, and should
be decided before the build completes rather than after.

## 11. Open items for spec review

- Confirm the pen name.
- Confirm $46.99 / $9.99 pricing.
- Resolve per-subtest question counts and time limits (`[VERIFY]`, blocks Part 5).
- Decide the launch/marketing plan (§10) before build completion.
