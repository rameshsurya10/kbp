# Launch PRD — PTCB® Exam Prep 2026-2027 (Marina Kalb)

**Status:** Draft v1.0
**Author:** Alex (PM)
**Date:** 2026-05-26
**Stakeholders:** User (publisher/author), CPhT reviewer (TBD), KDP

---

## 1. Goals & Success Metrics

These are debut-indie targets for a 2026-aligned test-prep title at $24.99 PB / $9.99 Kindle, launching into a niche where legacy publishers' 2026-2027 editions also have <2k reviews. Targets assume no KU enrollment, modest Amazon Ads ($10–20/day), and 15 ARC reviewers.

| Horizon | Sales (units/day, blended PB+K) | Reviews | BSR — Test Prep / Professional | BSR — Pharmacy | BSR — Pharmacology | ROAS | Author Central followers |
|---|---|---|---|---|---|---|---|
| Day 1 | 0–1 | 0 | >500k | >300k | >300k | n/a (no ads yet) | 0 |
| Day 30 | 1–2 | 3–5 | <30k | <15k | <10k | 2.0+ | 5–15 |
| Day 90 | 3–5 | 12–20 | <8k | <4k | <3k | 2.5+ | 30–60 |
| Day 180 | 5–8 | 25–40 | <4k | <2k | <1.5k | 3.0+ | 60–120 |

**North star:** verified-purchase reviews per week — the only durable BSR lever an indie controls. Sales without reviews flatline by Day 60.

**Realism notes:** indie titles in this niche (Hartwell, Hudson, Harris — see RESEARCH-BLUEPRINT Section 2) sit at 3.9–4.0 stars with <100 reviews after several months. Beating that bar means the CPhT review pays off; missing it means the wrong-answer complaint pattern repeats.

---

## 2. Launch Sequence (Week-by-Week)

Manuscript completion is W0. Total runway: 12 weeks to GA + 12 weeks live monitoring.

| Week | Phase | Critical-path work | Parallel work | Blocks |
|---|---|---|---|---|
| W0 | Manuscript complete | All chapter Markdown drafted, `[VERIFY]` flags extracted to `research/verify-flags.md` | Pen-name uniqueness verification | Reviewer hand-off |
| W1 | Reviewer hand-off | CPhT/PharmD hired on Upwork ($300–500); ~360 `[VERIFY]` flags delivered with source-link requirement | Cover brief finalized; AI cover prompts iterated | Typeset |
| W2 | Reviewer in flight | Reviewer working ~6 hrs across batches; daily Slack/email checkpoint | Author Central profile set up under new email; bio finalized | Typeset |
| W3 | Reviewer returns + integration | All flag fixes applied; second-pass spot audit by author on 10% sample | Cover v1 mocks complete | Typeset, KDP upload |
| W4 | Typeset + interior QA | Run pandoc + weasyprint build; verify 8.5×11 trim consistency, fonts embedded, no mixed-trim pages; full visual scan | Cover v2 revisions; back-cover copy finalized | KDP upload |
| W5 | Cover finalization | Bot-scan checklist (no #1, no Bestseller, no PTCB logo, no review-stars, no Guaranteed); print-wrap + eBook JPG built | KDP-listing dry run (paste all metadata into a doc, eyeball for forbidden terms) | KDP upload |
| W6 | KDP upload (Tue–Thu 9am–4pm ET) | Paperback file + cover wrap + Kindle file + metadata + AI disclosure submitted; submit on Tue if possible | 14-day cooling period begins on AIMM listing (no edits) | Live availability |
| W7 | Review + listing live | Wait for KDP approval; do not touch other listings | Order author proof; verify physical print quality | ARC distribution |
| W8 | ARC distribution + soft launch | 15 ARCs sent (NetGalley + Goodreads giveaway + r/PharmacyTechnician 5 each); A+ content uploaded | Editorial Review fields populated as ARCs return early thoughts | First reviews |
| W9 | First reviews land + ads pilot | Pilot Amazon Ads at $10/day on 3 keyword-exact campaigns; daily spend/ROAS check | Solicit second-wave ARC follow-ups | Ad optimization |
| W10 | Ads scale | If pilot ROAS ≥ 2.0, scale to $20/day across 5 campaigns; add 1 auto + 1 product-targeting | First Sponsored Brands experiment if 3+ reviews live | — |
| W11 | First sales feedback loop | Read every review; if any factual error reported, immediately open a manuscript revision ticket; do not republish until W14+ | — | — |
| W12 | GA milestone (Day 30) | Day-30 metrics review against table above; decision: stay course / fix metadata / cut ad spend | — | — |
| W13–24 | Live operations | Weekly review-velocity check; monthly BSR trend; ad spend tuned to maintain ROAS ≥ 2.5 | Day-90 (W18) and Day-180 (W30) gates | — |

**Critical path:** Manuscript → reviewer (2 wks, hard dependency) → typeset → KDP upload → live → first reviews → ads. Compression of the reviewer step is the single most dangerous shortcut; it is where wrong-answer risk lives.

**Hard dependencies:**
- Cover cannot finalize until trim/page count locked (typeset settles spine width).
- KDP upload cannot start until both interior PDF and cover wrap PDF pass dimensional QA.
- Amazon Ads cannot start until book is live AND has at least 1 review (otherwise CTR collapses).

---

## 3. The Single Biggest Risk to Launch

**Risk: KDP account termination from a third strike.**

Not a trademark complaint. Not a wrong-answer lawsuit. Not bad reviews. The dominant risk is that this book — under an account on elevated scrutiny after the AIMM block — gets flagged by an automated content reviewer or competitor-driven IP complaint, and the appeal lands on a reviewer who reads "two prior issues" before reading the merits. One more strike could terminate publishing rights across every pen name on the account.

**Mitigation plan:**

1. **Triple-isolation submission.** Submit Tue–Wed 10am–2pm ET only. Do not edit AIMM, Calm-the-Chaos, or any other listing in the same browser session — or the same calendar week. Cool-off begins 14 days before upload.
2. **Pre-submission compliance sweep by an independent reader.** Have a second pair of eyes (the user themselves, in a 24-hour-later session) paste-check every metadata field against the `COMPLIANCE-CHECKLIST.md` line items. Catch one banned word and we avoid the strike.
3. **CPhT reviewer attestation in front matter.** "Reviewed for clinical accuracy by a credentialed pharmacy technician" with a date. This is a defensive document if a wrong-answer complaint ever surfaces — it is on the record before any complaint exists.
4. **No PTCB logo, no endorsement language anywhere — verified by manual cover scan + interior scan before submit.** This is the highest-likelihood automated trip; bot pattern-matches on logos.
5. **Pre-built dispute response.** Draft the nominative-fair-use response now, not after a complaint. If a trademark complaint lands, the response goes out within 24 hours, citing Mometrix/Test Prep Books/Ascencia precedent and the disclaimer page.
6. **No second book on this account until Day 90.** Each new pen-name listing during the live monitoring window adds correlation risk. Resist the urge to ship the math workbook in Month 2 even if PTCB is selling.
7. **Walk-away threshold.** If KDP holds the book in review past 10 business days post-submit, do NOT resubmit, do NOT delete and re-list. Wait. Resubmission is the evasion pattern that converts a hold into a termination.

---

## 4. Decision Gates

Each gate is binary. No "yes with caveats." If a criterion fails, the gate stays shut.

### Gate A — Manuscript ready for reviewer hand-off
- [ ] All chapters drafted, no `[DRAFT]` placeholders remaining
- [ ] `[VERIFY]` flags extracted to `research/verify-flags.md` with predicted ~360 flags
- [ ] Question count reconciled to ≥ 1,200 (subtitle promise)
- [ ] Front matter (trademark + liability disclaimers) finalized
- [ ] Reviewer hired and scope-of-work signed

### Gate B — Ready for cover finalization
- [ ] CPhT reviewer returned all flag fixes; author accepted or rejected each with rationale
- [ ] Final page count locked (drives spine width)
- [ ] Trim/bleed/paper spec locked
- [ ] Back-cover copy drafted and compliance-scanned (no superlatives, no income claims)

### Gate C — Ready to upload to KDP
- [ ] Interior PDF passes: all fonts embedded, uniform 8.5×11, no mixed-trim, no orphan pages
- [ ] Cover wrap PDF passes: bot-scan checklist (no #1, no Bestseller, no PTCB logo, no stars, no Guaranteed)
- [ ] Listing metadata pasted into dry-run doc, compliance-scanned twice by user
- [ ] AI disclosure phrasing prepared verbatim
- [ ] Submission window confirmed Tue–Thu 9am–4pm ET
- [ ] No other listing touched in past 7 days
- [ ] Pre-drafted IP dispute response saved

### Gate D — Ready to start Amazon Ads
- [ ] Book live on Amazon (not in review)
- [ ] At least 1 verified-purchase review posted (CTR floor)
- [ ] A+ content live on the product page
- [ ] Author Central profile live with bio + book linked
- [ ] Budget cap set at $10/day for pilot week with hard stop at $70 if ROAS < 1.0

### Gate E — Ready for second book in series
- [ ] Day 90 review count ≥ 12
- [ ] Day 90 average rating ≥ 4.2 (below 4.0 = wrong-answer signal, fix first)
- [ ] Day 90 sales ≥ 3 units/day blended
- [ ] No active KDP review, hold, or trademark complaint
- [ ] AIMM-block cool-off fully elapsed (≥ 6 months from 2026-04-22 = post 2026-10-22)
- [ ] User has bandwidth for another 12-week production cycle

---

## 5. MVP (6 weeks) vs. v1 (12 weeks)

If a real-world constraint compresses the launch to 6 weeks, the following cut list applies.

### Non-negotiable (ship even at 6 weeks)
1. CPhT/PharmD reviewer audit of all answer keys and drug profiles
2. Full trademark disclaimer + liability disclaimer in front matter
3. 7 full-length practice tests with rationales (the spec-line buyer filter)
4. 2026 outline alignment — DSCSA chapter is the headline differentiator
5. All bot-scan compliance items (no logo, no #1, no superlatives, AI disclosure)

### Cut-list (defer to v1.1 or never)
1. 200 prescribed drug profile cards → drop to 100 (still differentiated; saves 7 pages and significant reviewer flag time)
2. Test 7 "hardest set" simulation → cut, ship with 6 tests at 540 questions (still meets 1,200+ promise when combined with chapter-end)
3. A+ content on product page → defer 2 weeks post-launch (no first-day SEO impact)
4. NetGalley distribution → cut, rely only on Goodreads + Reddit ARC (saves coordination time)
5. Author Central long-form bio + custom photo → ship with short-form bio and no photo (improves later)

---

## 6. Competitive Response: Mometrix or Ascencia 2026-2027 Edition Launches During Our Window

This is the most plausible non-account risk. Ascencia's 9th edition already exists; the threat is a Mometrix 9th edition or a Test Prep Books 12th edition refresh landing in our Day 0–90 window.

**Contingency plan:**

1. **Do not panic-discount.** Indie price below $24.99 collapses royalty and signals weakness. Hold price.
2. **Pivot the description headline.** Top fold becomes "1,200+ practice questions with rationales — more than any single 2026-2027 edition." Quantitative differentiation. Mometrix and Ascencia both ship ≤ 1,000.
3. **Lean into the federal-law angle.** Our DSCSA chapter is deeper than competitors'. Move the DSCSA bullet to the top of the description and re-shoot the A+ content to highlight it.
4. **Reallocate ad spend to product-targeting against the new competitor's ASIN.** Within 7 days of their launch, run a sponsored-product campaign with their ASIN as the target. Bid moderately; the conversion is "shopper comparing options."
5. **Accelerate ARC review velocity.** The competitor will be at zero reviews on launch day too. The first 30 days are a foot-race to review count. Push remaining ARC pipeline harder.
6. **Do NOT republish a revised edition mid-launch.** Resubmitting metadata on this account during scrutiny window is dangerous. Wait until Day 180.
7. **Quarterly competitive monitoring.** User checks competitor BSR + review velocity every 7 days throughout the live window. If a competitor crosses 50 reviews while we sit below 15, that is the trigger to revisit positioning at Day 90.

---

## 7. Second-Book Decision

**Earliest commit point:** Day 60 (W14).
**Hard commit deadline:** Day 90 (W18) — earlier than this and we are guessing; later than this and we lose the production runway for a Q4 2026 release.

**Go/no-go trigger metric:** sustained sales of **≥ 3 units/day for 14 consecutive days** at Day 60, combined with **≥ 8 verified-purchase reviews at 4.2+ average**. Both conditions must hold.

| Day 60 reading | Decision |
|---|---|
| ≥ 3 units/day AND ≥ 8 reviews AND ≥ 4.2 avg | GO — commit to Pharmacy Tech Math Workbook for Q4 2026 |
| 2–3 units/day OR reviews 4.0–4.2 | WAIT — re-read at Day 90, hold production decision |
| < 2 units/day OR avg < 4.0 | NO-GO — diagnose first book before any sequel; likely a content quality issue surfaced by reviewers |

The order of subsequent books is locked by adjacency, not by user enthusiasm: **Math Workbook → Top 200 Drug Cards → 2nd edition PTCB**. Each builds Marina Kalb's cumulative author trust on Amazon, which compounds.

---

## 8. Three Explicit Non-Goals

This launch will NOT try to:

1. **Compete with Mometrix or Ascencia for the top-5 BSR slot.** Those slots are protected by 1,500–3,000 review moats. Our target is BSR 1,500–4,000 in the Pharmacology subcategory by Day 180 — a profitable position, not a category-leading one. Aiming higher invites ad over-spend and disappointment.
2. **Enroll in Kindle Unlimited.** Exam-prep KU buyers binge-read and return; royalty math is worse, and the account-scrutiny posture forbids any KDP Select churn that draws automated attention. Same posture as Calm-the-Chaos.
3. **Build a companion course, flashcards SKU, or downloadable PDF portal at launch.** All three are valid v2 expansions. None is a launch requirement. Scope creep here means the book misses its window; the book itself must ship first. Companion materials get evaluated at the Day 90 gate, not before.
