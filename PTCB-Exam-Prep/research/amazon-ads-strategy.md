# Amazon Ads Strategy — PTCB® Exam Prep 2026-2027

**Compiled:** 2026-05-26
**Book ASIN:** TBD (post-launch)
**Author:** Marina Kalb
**Account posture:** ELEVATED SCRUTINY — Ads compliance must mirror KDP listing compliance. No forbidden superlatives in any ad copy, ever.

The "creative" lever on Amazon Sponsored Products is the cover + listing combo. The strategic levers are keyword/ASIN selection, bid logic, Sponsored Brands headline copy, and Sponsored Display image creative. This document covers all four.

---

## 1. Sponsored Products — Keyword Bucket Structure

Four campaigns. Identical creative (the book listing), separated by match type and intent so we can isolate bid logic and search-term harvest.

### Bucket A — Exact Match (High-Intent Buyer Terms)

Campaign name: `SP_PTCB_Exact_Buyer_Intent`
Bid strategy: Fixed bids. ACoS target: 25–35%.

| Keyword | Est. CPC | Suggested Bid | Logic | Imp Share Target |
|---|---|---|---|---|
| `ptcb exam study guide 2026` | $1.10–$1.60 | $1.35 | Direct buyer query, current edition signal | 30–40% |
| `ptcb study guide 2026 2027` | $1.05–$1.55 | $1.30 | Two-year edition match | 30–40% |
| `pharmacy technician certification book` | $0.90–$1.40 | $1.15 | Generic high-intent | 15–25% |
| `ptcb practice test book` | $0.85–$1.30 | $1.05 | Question-volume buyers (we lead with 1,200+) | 25–35% |
| `ptce exam prep 2026` | $0.95–$1.45 | $1.20 | Exam-name variant, less competed than PTCB | 30–40% |
| `pharmacy tech exam study guide` | $0.80–$1.20 | $1.00 | Generic, broad buyer pool | 10–20% |
| `cpht study guide 2026` | $0.70–$1.10 | $0.90 | Slot-1 keyword alignment | 25–35% |

**Defensive note:** Bid floor $0.85 on exam-year terms. The 2026 edition window is the single defensible moat — outbidding on the dated terms is rational even at higher CPC.

### Bucket B — Phrase Match (Discovery + Harvest)

Campaign name: `SP_PTCB_Phrase_Harvest`
Bid strategy: Dynamic bids — down only. ACoS target: 35–45%.

| Keyword | Est. CPC | Suggested Bid | Logic |
|---|---|---|---|
| `"pharmacy technician exam"` | $0.55–$0.95 | $0.75 | Wide funnel; captures variants |
| `"ptcb prep book"` | $0.70–$1.10 | $0.85 | Prep-specific intent |
| `"pharmacy tech practice questions"` | $0.50–$0.85 | $0.65 | Question-volume seekers |
| `"pharmacy certification study"` | $0.45–$0.75 | $0.55 | Career-changer language |
| `"dscsa pharmacy"` | $0.35–$0.65 | $0.45 | Niche federal-law angle; almost no competition |
| `"pharmacy law book"` | $0.40–$0.70 | $0.50 | Federal-law adjacency |
| `"top 200 drugs flashcards"` | $0.45–$0.80 | $0.60 | Drug-profile angle, lateral intent |

**Harvest rule:** Any phrase-match search term that converts twice in 14 days migrates to Bucket A as an exact-match keyword at a bid 15% above its current performing CPC.

### Bucket C — Broad Match (Spend-Capped Exploration)

Campaign name: `SP_PTCB_Broad_Exploration`
Bid strategy: Dynamic — down only. Daily cap: 20% of total ad spend. ACoS tolerance: 45–60% (this is a discovery bucket; ACoS is expected high).

| Keyword | Est. CPC | Suggested Bid | Logic |
|---|---|---|---|
| `pharmacy technician` | $0.40–$0.75 | $0.50 | Wide; will produce search-term gems |
| `pharmacy exam` | $0.50–$0.90 | $0.65 | Variant capture |
| `medical certification books` | $0.35–$0.65 | $0.45 | Adjacent vertical |
| `pharmacology study guide` | $0.45–$0.80 | $0.60 | Slot-4 keyword echo |
| `pharmacy math` | $0.30–$0.60 | $0.40 | Slot-5 keyword echo |
| `usp 797 800` | $0.25–$0.55 | $0.40 | Slot-6 angle; tiny audience but pure intent |
| `pharmacy career change` | $0.30–$0.60 | $0.40 | Buyer-stage 1 capture |

Run broad for 21 days, harvest converters into Bucket A/B, then dial broad bids down 20%.

### Bucket D — ASIN / Product Targeting

Campaign name: `SP_PTCB_ASIN_Competitor`
Bid strategy: Fixed bids. Placement bid modifier: +50% on Product Pages.

Target the top-of-shelf ASINs — your cover gets shown in the "Sponsored products related to this item" strip on competitor PDPs. This is the highest-leverage placement for an indie launch because intent has already been declared.

| Competitor (ASIN placeholder) | Title | Est. CPC | Bid | Logic |
|---|---|---|---|---|
| `B0...` Ascencia 9th Ed | PTCB Exam Study Guide 2026-2027 | $0.90–$1.40 | $1.25 | Same edition year; primary swap target |
| `B0...` Test Prep Books 11th Ed | PTCB Exam Study Guide 2026-2027 | $0.85–$1.30 | $1.15 | Same edition year |
| `B0...` Mometrix Secrets 8th Ed | PTCB Exam Study Guide 2025-2026 | $0.80–$1.20 | $1.10 | Older edition — currency angle wins |
| `B0...` Hartwell indie 2026-2027 | PTCB Exam Prep 2026-2027 | $0.55–$0.85 | $0.75 | Indie competitor, weaker reviews |
| `B0...` Hudson indie 2026-2027 | PTCB Study Guide 2026-2027 | $0.50–$0.80 | $0.70 | Indie competitor |
| `B0...` Harris indie 2026-2027 | PTCB Exam Prep 2026-2027 | $0.45–$0.75 | $0.65 | Lowest-review indie |
| `B0...` Top 200 Drugs flashcards | 200 Drug Flashcards (Mometrix) | $0.40–$0.70 | $0.55 | Lateral — drug-profile angle |
| `B0...` Pharmacy Math Workbook | Various | $0.35–$0.65 | $0.50 | Lateral — math chapter angle |

Pull live ASINs at launch via the SP_search ASIN audit (search "PTCB exam study guide 2026" and capture the 12 top organic + sponsored results).

**Expected total Bucket A–D impression share at $50/day:** 8–14% on exact, 4–8% on phrase, 2–4% on broad, 6–10% on ASIN-target placements.

---

## 2. Sponsored Brands Headline Ad Copy

Sponsored Brands shows a custom 3-book carousel at the top of search results with a headline ad slot. 50-char max on the headline. All three variants below are compliance-safe (no `best`, `#1`, `ultimate`, `guaranteed`, `free`, `bonus`, `$`, `proven`, `complete`, `most`).

### Variant 1 — "Currency / New Outline" Angle (44 chars)
```
Aligned to the new PTCE outline. Jan 2026.
```
**Why it works:** Single sharpest differentiator vs. 2025-edition books still on shelf. "New" is allowed (not on banned list); "aligned to" is descriptive, not promotional. Drives clicks from buyers who know the outline changed.

### Variant 2 — "Spec Ladder" Angle (49 chars)
```
7 practice tests. 1,200 questions. 200 drugs.
```
**Why it works:** Numbers do the selling. No adjectives, no superlatives, just spec match against buyer filter criteria (question count is the #1 filter in this niche per RESEARCH-BLUEPRINT.md §2). Plays well next to Ascencia/Test Prep Books carousel slots that lead with vague claims.

### Variant 3 — "Federal Law / DSCSA" Angle (46 chars)
```
DSCSA, USP 797 + 800, pharmacy math worked.
```
**Why it works:** Pure SEO-keyword headline. Captures the deep-intent searcher who knows DSCSA is new for 2026 and is filtering for it. Lower CTR overall but highest conversion rate because pre-qualified intent. Run as the third creative for split-share.

**Bid + budget:** $0.60–$0.90 CPC on Sponsored Brands. Run all three variants in parallel for 21 days; kill the lowest CTR after 5,000 impressions per variant.

---

## 3. Sponsored Display — Image Ad Concepts

Sponsored Display retargets viewers and competitor-page visitors. The image asset is separate from the book cover. Below: 3 concepts. All compliance-safe; none use the book cover directly.

### Concept 1 — "Outline Chart" (Authority / Differentiation)
- **Image hook:** Clean infographic on warm off-white background. Two horizontal bar groups: "2024-2025 outline" on top in muted gray, "2026 outline" below in deep teal. Federal Requirements bar visibly grows from 12.5% to 18.75%. No people, no medical imagery, no logos.
- **Headline (50 char max):** `Federal Requirements grew from 12.5% to 18.75%.` (49 chars)
- **CTA:** `Shop now` (Amazon-supplied)
- **Why:** Educates while it sells. Buyers who see this on a competitor PDP instantly understand why a 2025 book is now stale.

### Concept 2 — "Spec Card" (Buyer-Filter Match)
- **Image hook:** Deep teal panel with a checklist in off-white, mimicking the back-cover spec block. Five lines: `7 practice tests`, `1,200+ questions`, `200 drug profiles`, `DSCSA federal law`, `USP <797> + <800>`. No human models, no exam-result mockups.
- **Headline:** `Pharmacy Tech Certification Study Guide` (40 chars)
- **CTA:** `Shop now`
- **Why:** Matches what buyers ctrl-F for in the niche. Spec-only creative outperforms emotional creative in evergreen test-prep categories.

### Concept 3 — "Question + Rationale Sample" (Product Demo)
- **Image hook:** Mockup of an interior page. Top half: sample multiple-choice question on USP <800> handling. Bottom half: the worked rationale, with the chapter-section back-reference visible. Brick-red highlight on the correct answer letter. Communicates "every question has a worked rationale" without saying it.
- **Headline:** `Every question worked out, step by step.` (40 chars)
- **CTA:** `Shop now`
- **Why:** Shows, doesn't tell. Counters the #2 reader complaint in the niche (wrong answers / no rationales — see RESEARCH-BLUEPRINT.md §3).

All three: no forbidden words, no superlatives, no outcome claims, no PTCB logo, no review-stars graphic. Use the brand palette from COVER-BRIEF.md (deep teal #1F4E5F, warm off-white #F4EFE6, brick red #B5483A accent).

---

## 4. Negative Keyword Starter List (Day 1)

These 15 terms attract impressions that almost never convert in this niche. Negative-exact at campaign level on all four buckets.

1. `free` — free-seekers do not buy paid prep
2. `pdf` — pirated/free intent
3. `download` — pirated/free intent
4. `online course` — competing format, low book intent
5. `youtube` — video-first searcher, not book buyer
6. `app` — app intent, not book intent
7. `flashcards only` — wants flashcards SKU, not study guide
8. `naplex` — pharmacist exam, wrong audience
9. `pharmacy school` — PharmD path, not technician
10. `pharmacist exam` — wrong credential
11. `cpht renewal` — already certified; needs CE, not prep
12. `ce credit` — continuing education buyer, not new candidate
13. `compounding pharmacy job` — job-seeker intent, not study
14. `pharmacy salary` — income research, not study
15. `mometrix` — branded competitor (avoid bidding on competitor brand name — Amazon will flag this, and it wastes spend)

Add `kaplan` and `princeton review` as negatives after week 2 if they appear in search terms (RESEARCH-BLUEPRINT.md flags they do not maintain PTCB titles, so traffic is mis-intent).

---

## 5. Budget Pacing — Three Scenarios

### $5/day (Conservative validation — first 30 days post-launch)
- **Allocation:** $2 Exact (Bucket A), $1 Phrase (B), $0 Broad (C — pause), $2 ASIN-target (D)
- **Bid strategy:** Fixed bids on Exact and ASIN; phrase on down-only dynamic
- **Placements:** Top of search +25%; Product pages +50% on ASIN-target campaign
- **Weekly split:** Mon–Fri at $5, weekends $3 (lower study-shopping intent)
- **ACoS expectation:** 35–50% — accept it; you're buying review velocity, not profit yet
- **Goal:** 3–5 conversions/week to build organic rank signal

### $15/day (Standard launch — months 2–4)
- **Allocation:** $6 Exact, $3 Phrase, $2 Broad, $4 ASIN-target
- **Bid strategy:** Dynamic up-and-down on Exact (Amazon has enough data by month 2); fixed on ASIN; down-only on Phrase/Broad
- **Placements:** Top of search +50%; Rest of search +0%; Product pages +75% on ASIN-target
- **Weekly split:** Mon–Wed +20% (peak study-shopping per Amazon retail data); Fri–Sat baseline
- **ACoS expectation:** 28–40% blended
- **Goal:** 10–15 conversions/week; harvest 5 new exact keywords/week from phrase + broad

### $50/day (Aggressive — post-review-floor, ~50+ reviews secured)
- **Allocation:** $20 Exact, $10 Phrase, $5 Broad, $15 ASIN-target
- **Bid strategy:** Dynamic up-and-down on all buckets except Broad (down-only stays)
- **Placements:** Top of search +75%; Product pages +100% on ASIN-target (max swap pressure on competitor PDPs)
- **Weekly split:** Mon–Wed +25%; Sun-evening boost (a study-week resolution window)
- **ACoS expectation:** 22–32% blended; ASIN-target campaign may run 40–55% and that's fine because each conversion steals from a top-shelf competitor
- **Goal:** 35–60 conversions/week; defend organic rank on top 5 buyer terms

Across all three: never let any single keyword exceed 10% of campaign spend without 2+ conversions. Diversification beats concentration in an unproven launch.

---

## 6. 30-Day Optimization Cadence

### Daily (5 min)
- Check yesterday's spend vs. daily budget (catch runaway bids)
- Confirm no policy flags on any ad or keyword

### Every 3 days
- Review search-term report — add new negatives for any term with 15+ clicks, 0 conversions
- Promote any phrase/broad term with 2+ conversions to exact in Bucket A

### Weekly (every Monday)
- Pull 7-day ACoS per keyword
- Bid adjustments:
  - Keyword with ACoS < 20% and impression share < 50% → raise bid +15%
  - Keyword with ACoS 30–45% → hold
  - Keyword with ACoS > 60% AND 2+ conversions → cut bid 20%
  - Keyword with 25+ clicks, 0 conversions → cut bid 50% (still gather data)
- Check placement performance: if Product Pages converting at < 50% of Top-of-Search rate, drop the modifier

### Every 14 days
- Pull ad strength / CTR by keyword
- Identify creative fatigue on Sponsored Brands variants — CTR drop > 25% vs. first-week baseline = swap the headline

### Kill-the-Keyword thresholds (hard cuts)
- 40+ clicks, 0 conversions → pause
- 30 clicks, 1 conversion, ACoS > 80% → pause
- $15 cumulative spend on a single keyword, no conversion → pause
- Any keyword that triggered a search-term mis-match flag (e.g., "naplex" sneaking through broad) → pause + add negative

All thresholds halved for ASIN-target keywords (competitor PDP placement is more expensive to learn from; cut faster).

---

## 7. Three Creative Tests for the First 60 Days

You can't easily A/B-test the cover on Amazon Ads. Here's what you CAN test, with hard hypotheses.

### Test 1 — Sponsored Brands Headline (Variants 1 vs. 2 vs. 3)
- **Hypothesis:** The "Currency / New outline" angle (V1) will out-CTR the spec-ladder (V2) and the federal-law angle (V3), because every legacy 2025 book is currently stale and that's the sharpest differentiator.
- **Variant setup:** Run all 3 in parallel on identical keyword set, equal bid, for 21 days.
- **Primary metric:** CTR at 5,000 impressions per variant
- **Secondary metric:** Conversion rate per click
- **Decision rule:** Winner is variant with highest CTR if CR within 20% of others. If V3 wins on CR despite lower CTR, run V1 + V3 going forward and kill V2.

### Test 2 — ASIN-Target Bid Aggression (Mometrix vs. Ascencia vs. Test Prep Books)
- **Hypothesis:** Bidding aggressively on Mometrix's older (2025-2026) PDP will produce higher conversion than bidding on Ascencia/Test Prep Books current 2026-2027 PDPs, because Mometrix shoppers have a stale-edition objection ready to flip.
- **Variant setup:** Identical $1.25 max bid across all three competitor ASINs for 14 days, then switch — Mometrix bumped to $1.60, Ascencia/Test Prep Books cut to $0.95 — for another 14 days.
- **Primary metric:** Conversions per $10 spent per competitor ASIN
- **Decision rule:** If Mometrix wins by 30%+, lock the asymmetric bid pattern. Reapply quarterly as competitor inventory shifts.

### Test 3 — Sponsored Display Image Concept (Outline Chart vs. Spec Card vs. Question Mockup)
- **Hypothesis:** The Outline Chart (Concept 1) wins on CTR because it teaches a fact the buyer didn't know; the Spec Card (Concept 2) wins on conversion rate because it matches the filter criteria the buyer was already using.
- **Variant setup:** All three running on the same retargeting audience, equal bid ($0.45 CPC), for 28 days.
- **Primary metric:** Cost per acquisition (CPA)
- **Decision rule:** Lowest CPA wins; pause the worst, keep the top two running for diversity (retargeted users see the same ad too many times = fatigue).

---

## 8. Banned Phrases for Amazon Ads (Beyond COMPLIANCE-CHECKLIST.md)

The KDP listing compliance checklist covers metadata. Amazon Ads has additional policy surfaces — terms that pass KDP but get rejected on Sponsored Brands / Sponsored Display creative review. The following five are not in COMPLIANCE-CHECKLIST.md yet and should be:

1. **"Pass the exam"** — outcome claim. Amazon Ads policy treats "pass X" as a results promise; Sponsored Brands disapproves on creative review.
2. **"Trusted by [number] students"** — testimonial claim without verifiable source; Amazon Ads requires substantiation for any "trusted by"/"used by" claim, even on educational products.
3. **"Updated for 2026"** — sounds fine, but Amazon flags it as a freshness claim that needs explicit version-date justification. Use `Aligned to the 2026 outline` instead.
4. **"As featured on..." / "As seen in..."** — third-party endorsement claim. Auto-flag on Sponsored Brands creative review.
5. **"Limited time"** / **"Now available"** / **"New release"** — urgency/recency claims trigger Sponsored Display creative review delays (often 3–5 business days), even when factually true. Avoid in ad copy; save for A+ Content on the PDP where they're allowed.

**Add to COMPLIANCE-CHECKLIST.md §A (KDP Metadata Posture) as a new sub-section "H. Amazon Ads Creative Policy" with these five.**

---

## Cross-Reference

- Keywords align to KDP-LISTING.md 7-keyword slots (no conflict; ads target buyer-language terms, not the back-end SEO keywords)
- Compliance posture inherited from COMPLIANCE-CHECKLIST.md §A
- ASIN target list pulled from RESEARCH-BLUEPRINT.md §2 competitor table
- Creative palette + tone matches COVER-BRIEF.md
- Account-level cool-off rules from COMPLIANCE-CHECKLIST.md §G apply: do not launch ads same day as listing upload; wait 7 days post-publish for listing indexing before turning on Sponsored Products
