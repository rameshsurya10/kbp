# PTCB Exam Prep 2026-2027

**Status:** Draft in progress (started 2026-05-26)
**Pen name:** Marina Kalb (proposed — verify uniqueness before locking)
**Trim:** 8.5 × 11 paperback, B&W interior
**Page target:** 380–420 pp
**Pricing:** PB $24.99 / Kindle $9.99
**Account posture:** Elevated scrutiny (see `COMPLIANCE-CHECKLIST.md` — AIMM-derived rules)

## Master index

### Strategy & spec files (root)
| File | Purpose |
|---|---|
| `README.md` | This index |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, 3 categories, pricing — paste-ready |
| `COMPLIANCE-CHECKLIST.md` | AIMM-safety + PTCB trademark + medical-content disclaimers |
| `CONTENT-OUTLINE.md` | 7-part structure, page targets, Jan 2026 outline alignment |
| `PEN-NAME-PROFILE.md` | Marina Kalb bio (Author Central setup) |
| `VOICE-STYLE-GUIDE.md` | Voice, reading level, forbidden vocabulary, formatting conventions |
| `COVER-BRIEF.md` | Cover design spec |
| `RESEARCH-BLUEPRINT.md` | Competitor snapshot + PTCE Jan 2026 outline + sources |

### Manuscript (`manuscript/`)
| File | Status |
|---|---|
| `00-front-matter.md` | ✅ Drafted (8 pp); Q14 fixed 2026-05-30 |
| `part-01-overview.md` | ✅ Drafted (12 pp, 15 Qs); Q14 fixed 2026-05-30 |
| `part-05-federal-2026.md` | ✅ Drafted (55 pp, 120 Qs); 4 factual errors + 5 Q quality fixes applied 2026-05-30; all [VERIFY] flags resolved |
| `part-06-math.md` | ✅ Drafted (30 pp, 90 Qs); Q80/Q88 answer-key artifacts cleaned 2026-05-30; 3 legitimate [VERIFY] flags retained for CPhT reviewer (cyclophosphamide, epinephrine, KCl) |
| `part-02-medications.md` | Pending Batch 3 |
| `part-03-patient-safety.md` | Pending Batch 2 |
| `part-04-order-entry.md` | Pending Batch 2 |
| `part-07-practice-tests.md` | Pending Batch 5 |
| `99-back-matter.md` | Pending final batch |
| Tier 3 new pages (Day-0 Protocol, Post-pass/fail, Score Tracker, Retake Playbook, Distractor Decoder) | Pending Tier 3 (next session) |

### Specialist research (`research/`) — 19 files total

**Round 1 (2026-05-26 dispatch via /route — 12 files):**

| File | From agent | Headline finding |
|---|---|---|
| `psychology-buyer-mindset.md` | Psychologist | Design for the retake buyer; diagnostic language beats therapeutic |
| `ux-buyer-journey.md` | UX Researcher | 3 personas + Look Inside priority order + 5 review-mined UX fixes |
| `launch-prd.md` | Product Manager | Day-1 target = 0–1 unit/day; north star = reviews/week |
| `manuscript-architecture-review.md` | Book Co-Author | Drug cards should distribute into 2.1–2.8 (override locked: user kept isolated) |
| `listing-copy-and-arc-outreach.md` | Content Creator | Improved description (HTML), back-cover copy, 3 ARC emails, 2 backup subtitles, 3 A+ Content blocks |
| `cover-design-direction.md` | UI Designer | Type-only is right; 3 directions with risk per; Direction A recommended |
| `brand-marina-kalb.md` | Brand Guardian | 5 brand DNA attributes; "Unflattering" guards against motivational drift |
| `legal-compliance-audit.md` | Legal Compliance Checker | Publish-blocker fixed: subtitle trimmed to 195 chars + 5 tightenings |
| `launch-growth-playbook.md` | Growth Hacker | $300 tier recommended; 5 hrs/week compounding stack |
| `reddit-playbook.md` | Reddit Community Builder | r/PharmacyTechnician only true posting sub; 60–90 day karma runway |
| `amazon-ads-strategy.md` | Ad Creative Strategist | 4-bucket campaign structure; ASIN-target highest leverage |
| `market-deeper-dive.md` | Trend Researcher | DO NOT pivot; second book = Pharmacy Tech Math Workbook |

**Round 2 (2026-05-30 dispatch — 7 deep R&D files):**

| File | From agent | Headline finding |
|---|---|---|
| `deep-rd-content-gap-audit.md` | Trend Researcher | 3 white-space gaps: Score Tracker, Retake Playbook, full Glossary. 5 content elements no competitor has |
| `deep-rd-usability-patterns.md` | UX Researcher | Position-based black page-edge bars solve Saunders color-tab problem at $0 cost. Three-weight drug-card typography |
| `deep-rd-reader-pain-mining.md` | Psychologist | 4-way rationale format hits pain #10 + praise #1 + retake #1 + return-trigger #5 simultaneously |
| `deep-rd-unique-features.md` | Content Creator | 10 unique features ranked by ROI; top 5: Auditable Source Margin, Distractor Decoder, Common Trap Catalog, 90-Min Pacing Strip, Exam-Eve Pocket Page |
| `deep-rd-question-quality.md` | AI Engineer | 10-criterion framework + audit of 345 drafted Qs; 5 publish-blocker fixes flagged (all now resolved) |
| `deep-rd-candidate-journey.md` | Workflow Architect | 12 friction points mapped across first-timer/retake/ESL lanes; Day-0 protocol grounded in Ramirez & Beilock + Jamieson research |
| `deep-rd-federal-law-dossier.md` | Trend Researcher | Source-of-truth for Part 5; resolved all 8 [VERIFY] flags; surfaced 4 publish-blocker factual errors (all now fixed) |

**Cross-agent convergence (Round 2):**

5 priorities appeared in 3+ independent agent reports each:
1. **Retake-buyer features** (4 agents): Score Tracker + 60-Day Retake Playbook + post-fail protocol + Day-15 plateau intervention
2. **4-way rationale format** (3 agents): correct + why-not-B + why-not-C + why-not-D + chapter back-reference
3. **Common Trap Catalog systematized** (3 agents): 4-line format + back-matter index
4. **Auditable Source Margin** (3 agents): inline source tags + back-matter ledger; CPhT-audit framework + liability defense
5. **Application-heavy questions** (3 agents): Bloom 35/25/30/10 distribution vs. competitors' ~70% recall

All 5 are locked in `CONTENT-OUTLINE.md` § "Deep R&D feature additions".

### Build assets (`cover/`, `output/`)
| Folder | Purpose |
|---|---|
| `cover/` | Cover wrap HTML/CSS + assets (TBD per cover-design-direction.md Direction A) |
| `output/` | Built PDF + JPG + DOCX for KDP upload |

## Build pipeline

Copy `generate_book.py`, `generate_cover.py`, `kdp_style.css` from `../Calm-the-Chaos/` once manuscript is drafted. 8.5×11 trim requires CSS adjustment (page size, multi-column drug-card layout). Same pandoc + weasyprint stack.

## Critical pre-publish gates

1. **CPhT or PharmD review** of every `[VERIFY]` flag in manuscript before typeset. Budget: $300–500 on Upwork. Single biggest review-protection move.
2. **Trademark disclaimer page** (in `manuscript/00-front-matter.md`) — non-negotiable.
3. **Cover scan** — no PTCB logo, no "endorsed by", no "#1", no review-stars graphic.
4. **AI-content disclosure** on KDP submission = Yes, "minimal — editing assistance and table formatting".
5. **Submit Tue–Thu 9am–4pm ET only.** No AIMM-listing edits in same session.

## Risk acknowledgment

This book is being built on a KDP account under elevated scrutiny (one prior AIMM block; one more strike could terminate publishing rights). The user has chosen to proceed despite the risk after a full niche audit. See `RESEARCH-BLUEPRINT.md` Section 9 for the risk register.
