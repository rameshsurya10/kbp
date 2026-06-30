# Haul Pass — CDL Endorsement Prep Series

**Status:** In build (started 2026-06-11)
**Series name:** Haul Pass *(trademark-cleared GREEN; backup: "Pass Lane")*
**Pen name:** **[PROVISIONAL — verify uniqueness on Amazon + Goodreads before locking]** Wade Calloway *(plain name, no credential claims; alternatives: "Dale R. Conover", "Travis Lane")*
**Trim:** 6 × 9 in paperback, B&W interior *(industry-standard for this niche; not the 8.5×11 used for PTCB)*
**Account posture:** Elevated scrutiny — one more KDP strike risks termination. See `SERIES-COMPLIANCE.md`.

---

## Why a series (the strategy in one paragraph)

Live Amazon data (2026-06-11) shows the general "CDL Study Guide" head term is **brand-locked** (top titles at 459–1,242 ratings, Best Seller flywheels) and unwinnable for a new book. The **single-endorsement long-tail** is winnable — the #1 dedicated Hazmat book is a thin 68-page title with only ~40 ratings — **but** each endorsement title is **low-velocity** (that leader sits at BSR #736,292 overall, #32 in Driver's Education). No single endorsement book carries revenue. A **series** that owns the endorsement long-tail under one brand, cross-promotes between titles, and ships each one lean-but-accurate is how the economics work. We win on the two things the rushed clones can't fake: **regulatory accuracy** and **real teaching structure**, plus the **audio/QR multi-modal feature** the 4.8★ leader proved buyers want.

## Series roadmap (ship order = winnability × demand)

| # | Book | Endorsement / test | Why this order | Status |
|---|---|---|---|---|
| 1 | **Hazmat** | H endorsement (30-Q test, 80% pass) | Highest intent + anxiety (TSA check); proven segment; thin leader | **In build** |
| 2 | **Air Brakes** | Air Brakes test (25 Q) + L-restriction | Near-universal need; almost every CDL candidate | Planned |
| 3 | **School Bus** | S endorsement (20 Q; needs P first) | Distinct buyer (district hires), child-safety stakes, under-served | Planned |
| 4 | **Passenger** | P endorsement (20 Q) | Transit/motorcoach; pairs with School Bus | Planned |
| 5 | **Tanker** | N endorsement (20 Q) | Pairs with Hazmat (X = H+N); fewer dedicated titles | Planned |
| 6 | **Doubles & Triples** | T endorsement (20 Q) | Smallest standalone demand; rounds out the set | **DRAFT BUILT 2026-06-24** (274 Q, 128 pp; AAMVA §7; QA-passed; SME-gated on [VERIFY]/[UNCONFIRMED]) |

*(A general "Class A / Combination + General Knowledge" book is intentionally NOT in the roadmap — that's the brand-locked head term. Stay in the long-tail.)*

## Shared assets vs. per-book assets

**Written once at series level (this folder):**
| File | Purpose |
|---|---|
| `SERIES-OVERVIEW.md` | This index + strategy + roadmap |
| `SERIES-COMPLIANCE.md` | Trademark, AAMVA copyright, disclaimers, KDP posture — applies to every book |
| `SERIES-VOICE-STYLE-GUIDE.md` | Voice, reading level (middle-school/ESL-aware), forbidden vocab, formatting, question-quality bar |

**Per book (`Book-0N-*/`):**
| File | Purpose |
|---|---|
| `README.md` | Book index + status |
| `RESEARCH-BLUEPRINT.md` | That test's facts, blueprint, competitor data, sources |
| `CONTENT-OUTLINE.md` | That book's part/chapter structure + question counts |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, 3 categories, pricing |
| `COVER-BRIEF.md` | Cover design spec (consistent series look) |
| `manuscript/` | Markdown chapters |
| `research/sources/` | Sourced-research extractions (gate before drafting facts) |
| `cover/`, `output/`, `launch/` | Build + launch assets |

## Series brand consistency (so the 6 books read as one shelf)

- **Cover:** same template, same typography, one accent color **per endorsement** (e.g., Hazmat = orange/red diamond motif echoing placards; Air Brakes = blue; School Bus = yellow). Series name "Haul Pass" in a consistent banner. Live text only — no logos, no agency seals, no "#1"/review-star graphics (KDP bot-scan rules).
- **Interior:** identical chapter architecture, identical question/rationale format, identical study-plan pages. A reader who buys two books recognizes the system.
- **Author:** one pen name, one Author Central page listing all books as a series.

## Build pipeline

Adapt `generate_book.py`, `generate_cover.py`, `kdp_style.css` from `../PTCB-Exam-Prep/` (pandoc + weasyprint stack), adjusted to **6×9 trim**. The math/structure scripts are reusable across all six books — build once, reuse per book.

## Audio/QR feature (designed-in now, wired-later)

The 4.8★ leader's real edge is QR codes → audio narration + flashcards. Decision (2026-06-11): **design the manuscript so QR/audio slots exist, but do not produce/host audio this session.** Each book reserves a back-matter "Audio & Flashcards" page with placeholder QR targets and a how-to. Production (TTS + hosting) is a later, separate task. See `SERIES-COMPLIANCE.md §Audio` for KDP rules on linking to external content.
