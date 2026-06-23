# Haul Pass — Growth Strategy (Owned Free-Quiz Demand Engine)

**Owner:** Wade Calloway
**Asset:** Static CDL practice-quiz site (separate owned property — zero KDP account risk)
**Series:** Book 1 Hazmat, Book 2 Air Brakes, +4 future endorsements (Tanker, School Bus, Passenger, Doubles/Triples, General Knowledge)
**Core thesis:** CDL buyers originate on Google searching for *free* practice tests, not on Amazon. The site captures that demand on long-tail terms, harvests emails, and funnels to the paid books. This is a slow-compounding SEO play (3–9 months to traction), not a launch spike.
**Build order:** Air Brakes pages ship first (matches Book 2 launch). Hazmat pages second. Then templated rollout per endorsement.

Last updated: 2026-06-12

---

## 1. SEO Keyword Map

Pages are grouped by **search intent**. Each cluster lists the dedicated page that targets it. One page = one primary intent. Don't cannibalize by targeting the same head term with two pages.

### A. PRACTICE-TEST INTENT (highest volume, head of the funnel)
User wants to *take a test right now*. These are the traffic anchors. The quiz itself must be above the fold, no signup to start.

| Target query | Page | Intent |
|---|---|---|
| `air brakes practice test` / `cdl air brakes practice test` | `/air-brakes/practice-test/` | Take a 25-question air brakes quiz now |
| `cdl air brakes test questions` / `air brake test questions and answers` | `/air-brakes/questions/` | Browse/study the question bank with explanations |
| `air brakes test 2026` | (same practice-test page, year in H1/title) | Wants current-year version |
| `free cdl air brakes practice test` | (same practice-test page) | Price-sensitive; reassure "free, no signup to start" |
| `air brakes practice test [STATE]` (CA, TX, NY, PA, OH, IN, FL, GA…) | `/air-brakes/practice-test/[state]/` *(Phase 2 — only build states with confirmed search demand)* | State-specific reassurance (note: written test is federal CDL-manual based; state pages differentiate on local DMV process, not different questions) |

### B. PROCEDURE / "HOW DO I DO X" INTENT (study + featured-snippet bait)
User is studying a specific maneuver. These rank for snippets and feed the quiz via internal links. High intent, lower volume, easy to win.

| Target query | Page | Intent |
|---|---|---|
| `seven step air brake check` / `7 step air brake check` | `/air-brakes/seven-step-air-brake-check/` | Memorize the in-cab + walkaround inspection sequence |
| `air brake check cdl steps` / `air brake test cdl skills` | (same page, FAQ block) | Skills-test version of the check |
| `cdl air brake pressure numbers` / `psi for cdl air brakes test` | `/air-brakes/pressure-numbers/` | Memorize the numbers (governor cut-out, warning, spring brake pop-out, leakage rates) |
| `air brake leakage test psi per minute` | (same pressure-numbers page) | Specific number lookup |

### C. CREDENTIAL / OUTCOME INTENT (decision-stage, strong book buyers)
User is figuring out *what the test gets them*. These convert best to email + book because the reader is goal-oriented.

| Target query | Page | Intent |
|---|---|---|
| `how to remove L restriction` / `remove air brake restriction cdl` | `/air-brakes/remove-l-restriction/` | Understand the written + skills steps to clear the L restriction |
| `what is the L restriction on a cdl` | (same page, definition block) | Definition + why it matters for jobs |
| `do i need air brakes endorsement` / `is air brakes an endorsement or restriction` | `/air-brakes/endorsement-or-restriction/` | Clarify it's a *restriction removal*, not an endorsement |

### D. SERIES HUB / NAVIGATION INTENT (internal authority + brand)
| Target query | Page | Intent |
|---|---|---|
| `cdl practice test` / `cdl practice test 2026` | `/` (homepage hub) | Pick an endorsement; routes to all quiz clusters |
| `cdl endorsements list` / `cdl endorsement practice tests` | `/cdl-endorsements/` | Overview page linking every endorsement cluster |
| `cdl test prep books` / brand term `haul pass` | `/study-guides/` | Soft bridge page that lists the paid books (Amazon links) |

### E. ENDORSEMENT TEMPLATE (clone the Air Brakes structure per book)
For each future endorsement, build the **same five page types**. Swap the noun and the procedure/number specifics:

| Endorsement | Practice-test page | Signature procedure page | Credential/decision page |
|---|---|---|---|
| **Hazmat (H)** | `/hazmat/practice-test/` | `/hazmat/placards-guide/` | `/hazmat/tsa-background-check/` |
| **Tanker (N)** | `/tanker/practice-test/` | `/tanker/liquid-surge-baffles/` | `/tanker/tanker-vs-hazmat-x/` |
| **School Bus (S)** | `/school-bus/practice-test/` | `/school-bus/loading-unloading-procedure/` | `/school-bus/s-endorsement-requirements/` |
| **Passenger (P)** | `/passenger/practice-test/` | `/passenger/pre-trip-passenger-safety/` | `/passenger/p-endorsement-requirements/` |
| **Doubles/Triples (T)** | `/doubles-triples/practice-test/` | `/doubles-triples/coupling-uncoupling/` | `/doubles-triples/t-endorsement-requirements/` |
| **General Knowledge** | `/general-knowledge/practice-test/` | `/general-knowledge/pre-trip-inspection/` | `/general-knowledge/cdl-requirements/` |

**Per-endorsement keyword template** (find/replace `{END}`):
`{END} practice test`, `cdl {END} test questions`, `free {END} practice test`, `{END} endorsement requirements`, `how to pass the {END} test`.

---

## 2. On-Page SEO Checklist (run on every quiz page)

**Title tag** (≤60 chars, primary keyword first, year for freshness):
`Air Brakes Practice Test (2026) — 25 Free CDL Questions | Haul Pass`
Pattern: `{Primary Keyword} ({Year}) — {Differentiator} | Haul Pass`

**Meta description** (≤155 chars, includes keyword + a verb + honest hook):
`Take a free 25-question CDL air brakes practice test. Real exam-style questions with answer explanations. No signup to start. Score instantly.`

**H1** (one per page, matches primary intent, not identical to title):
`CDL Air Brakes Practice Test`

**Heading structure:** H2s map to secondary intents and FAQ questions (e.g., `What's on the air brakes test?`, `How many questions and what's passing?`, `Seven-step air brake check`). This wins People-Also-Ask boxes.

**Schema.org JSON-LD** (two blocks per quiz page):
- `Quiz` schema with `hasPart` of `Question` → `acceptedAnswer`. Marks the page as an interactive assessment.
- `FAQPage` schema for the H2 FAQ block (passing score, question count, retake, etc.).
- Add `BreadcrumbList` for the cluster hierarchy (Home › Air Brakes › Practice Test).

Minimal Quiz block:
```json
{
  "@context": "https://schema.org",
  "@type": "Quiz",
  "name": "CDL Air Brakes Practice Test",
  "about": {"@type": "Thing", "name": "CDL Air Brakes Knowledge Test"},
  "educationalLevel": "Professional certification",
  "hasPart": [
    {"@type": "Question",
     "name": "At what PSI does the low-air-pressure warning typically activate?",
     "acceptedAnswer": {"@type": "Answer", "text": "Below 60 psi."}}
  ]
}
```

**Internal linking (the compounding lever):**
- Every procedure page (seven-step check, pressure numbers) links *down* to the practice-test page ("Test yourself on these →").
- The practice-test page links *up* to procedure pages from wrong-answer explanations ("Review the seven-step check →").
- Every page links to the endorsement hub and the homepage hub. Hub links out to all clusters. This sculpts authority across the whole site so new endorsement pages rank faster (each new book inherits link equity).
- Use descriptive anchor text (the target keyword), never "click here."

**Page-speed basics (static site — should be trivially fast):**
- Pre-rendered HTML, no client framework needed for the quiz; vanilla JS for scoring (keep < 30KB).
- Inline critical CSS; defer the rest. No web fonts, or one self-hosted woff2 subset.
- All images WebP/AVIF, lazy-loaded, explicit width/height (prevent CLS).
- Quiz data as a small local JSON file, not an API call.
- Target Lighthouse 95+ mobile. Truckers are on phones — mobile-first is non-negotiable.
- Ship a `sitemap.xml` and `robots.txt`; submit to Google Search Console day one.

---

## 3. Email Capture Mechanics

**Principle:** Honest value exchange, no dark patterns. The quiz is fully usable without an email. Ask *after* the user gets value (sees their score), never before.

**Lead magnet (irresistible, cheap, instantly deliverable):**
The **"Air Brakes Cheat Sheet" — a one-page printable PDF**:
- The seven-step air brake check, in order, condensed to one card.
- The pressure numbers table (governor cut-out/cut-in, low-air warning, spring-brake pop-out, allowable leakage rates).
- The 10 most-missed exam facts.
Truckers genuinely print these and study them in the cab — high perceived value, near-zero marginal cost. One PDF per endorsement; this becomes the series' recurring magnet.

**Secondary magnet (auto-generated, no extra asset to build):**
The **"Score Report + 7-Day Study Plan"** — emailed after the quiz, recaps which topics they missed and maps a short study schedule. Personalized = high open rate.

**Where in the flow to ask:** On the **score screen**, after results render. The user has just seen "You scored 18/25 — passing is 20." That's the moment of motivated intent. The opt-in sits directly under the score, framed around fixing the gap.

**Opt-in copy (honest, no false claims):**

> **Headline:** Want the one-page Air Brakes cheat sheet?
> **Sub:** We'll email you a free printable with the seven-step check, the pressure numbers, and the 10 facts people miss most. Plus a short study plan based on the questions you got wrong.
> **Field:** Your email
> **Button:** Send me the cheat sheet
> **Microcopy under button:** No spam. Unsubscribe anytime. We never sell your email.

**What NOT to do:** No "you must enter email to see your score." No pre-checked consent. No fake countdown. No exit-intent guilt copy. The score is always free.

**Consent + compliance:** Single opt-in is fine for US; include a clear sentence that submitting opts them into study emails. Every email has a one-click unsubscribe (CAN-SPAM). Store source = which endorsement quiz (segments the nurture sequence). Use a real physical mailing address in the footer (CAN-SPAM requirement — a PO box is acceptable).

---

## 4. Email Nurture Sequence (free quiz-taker → book buyer)

6 emails over ~12 days. Segmented by endorsement (Air Brakes shown). Lead with value; the book is soft-sold and only earns the ask after delivering real help. No false urgency.

**Email 1 — Deliver the magnet (immediate, on signup)**
- Subject: `Your Air Brakes cheat sheet (print this)`
- Goal: Deliver value instantly, set expectations, build trust.
- Message: Here's your one-page cheat sheet, print it. Quick line on what's coming: "Over the next week I'll send you the stuff people get wrong on this test." No pitch. Signed by Wade.

**Email 2 — Fix the #1 failure point (Day 2)**
- Subject: `The air brake mistake that fails the most people`
- Goal: Demonstrate expertise on the highest-stakes topic.
- Message: Teach the seven-step check ordering trap (or whichever topic is most-missed). Pure teaching. Link back to the quiz to re-test. Still no pitch.

**Email 3 — The numbers email (Day 4)**
- Subject: `The 6 air brake numbers you have to memorize`
- Goal: Reduce overwhelm; be the clearest resource they've found.
- Message: The pressure-number table with a memory trick for each. One soft line at the end: "If you want every question explained like this, that's basically what the Air Brakes book is" + link. First gentle mention.

**Email 4 — Social proof / outcome story (Day 7)**
- Subject: `From L-restricted to cleared`
- Goal: Connect passing the test to the job outcome (removing the L restriction = better jobs).
- Message: Walk through what removing the L restriction unlocks. Honest, no invented testimonials — frame as "here's what passing gets you." Soft book mention as the structured path.

**Email 5 — The book, directly but low-pressure (Day 9)**
- Subject: `Want all 250 questions in one place?`
- Goal: Make the clear offer for readers who want depth.
- Message: Explain what the book adds over the free quiz: full question bank, every answer explained, organized study order, offline. Honest comparison ("the site is great for quick reps; the book is for when you want to actually study cover to cover"). Direct Amazon link. No discount theater.

**Email 6 — Cross-sell the series + stay-in-touch (Day 12)**
- Subject: `Going for more than air brakes?`
- Goal: Seed the next endorsement; keep non-buyers subscribed for future books.
- Message: Mention the other quizzes/books (Hazmat, Tanker, etc.). Invite them to take the next quiz. Keeps them on the list so each future book launches to a warm audience. This is how the list compounds across all 6 books.

**Rules:** Plain-text-feeling emails (higher deliverability than heavy HTML). One link per email max in emails 1–3. Never more than ~2 sends/week after the sequence. Re-engagement check at 90 days; prune dead addresses to protect sender reputation.

---

## 5. Funnel Math (plug-in model)

Conservative, honest assumptions. Replace each variable with real numbers from Search Console + email tool as data arrives.

```
Monthly book sales from funnel =
   V  (monthly organic sessions to quiz pages)
 × Cq (quiz completion rate)
 × Eo (email opt-in rate, of completers)
 × Ac (email→Amazon click rate, over full sequence)
 × Bc (Amazon click→purchase conversion)
```

**Conservative starting assumptions:**
| Variable | Conservative | Notes |
|---|---|---|
| `V` monthly sessions | 1,000 (month 6) → 5,000 (month 12) | SEO ramps; near-zero months 1–3 |
| `Cq` quiz completion | 0.40 | Many bounce; completers are the real audience |
| `Eo` opt-in rate | 0.15 | Of completers, asked post-score |
| `Ac` email→Amazon click | 0.20 | Cumulative across 6-email sequence |
| `Bc` Amazon conversion | 0.10 | Cold-ish traffic to a product page |

**Worked example (month 6, V = 1,000):**
`1,000 × 0.40 × 0.15 × 0.20 × 0.10 = 1.2 books/month from email`
Plus direct quiz→`/study-guides/`→Amazon clicks (model separately at ~2–3% of sessions × 10% = ~2–3 books).

**Worked example (month 12, V = 5,000):** `5,000 × 0.40 × 0.15 × 0.20 × 0.10 = 6 books/month via email`, plus direct path. As all 6 endorsement clusters publish, `V` is additive across the whole series and the email list (the durable asset) compounds independently of any single page's ranking.

**Honesty check:** This is single-digit book sales per month per endorsement in year one. The payoff is (a) the email list becomes a launch audience for every future book, and (b) SEO traffic compounds and costs nothing per visitor. The list — not any single month's sales — is the asset. Track the leading indicator (`V` and list size), not month-1 revenue.

**KENP note:** Quiz-driven readers who borrow via Kindle Unlimited also generate page-read revenue not captured above — count it as upside.

---

## 6. Free Distribution Loop (zero budget, seed initial traffic)

SEO is slow; these seed early traffic and the first backlinks/engagement signals. **Value-first or don't post.** Self-promo risk flagged per channel.

1. **r/cdl and r/Truckers (Reddit)** — *Self-promo risk: HIGH.* These subs remove blatant link-drops and can ban. Strategy: become a genuine answerer of "is the air brakes test hard / what's on it" threads with a real, complete text answer *in the comment*. Link the free quiz only when it directly answers the question, and not in every post (keep link:comment ratio low, well under 10%). Never link the Amazon book in these communities. Read each sub's self-promo rule before posting.

2. **TruckersReport.com forum (thetruckersreport.com)** — *Self-promo risk: MEDIUM.* Long-lived CDL Q&A threads rank on Google themselves. Add substantive answers to air-brakes/test threads; a signature or contextual link to the free quiz is usually tolerated if the answer stands alone without it. Forum links also pass some SEO value.

3. **Quora + Google "People Also Ask" capture** — *Self-promo risk: LOW.* Answer questions like "How do I remove the air brake restriction?" with a thorough, genuinely useful answer; link the matching free guide page as a "I wrote up the full steps here" reference. Quora answers rank and persist.

4. **Free tool / study-resource directories** — *Self-promo risk: LOW.* Submit the free quiz to legitimate "free practice test" and student-resource roundups, free-tool directories, and CDL-school resource pages (email schools offering a free study tool for their students). Avoid spammy link farms — only directories a human would actually use.

5. **YouTube/TikTok description + comment (if/when content exists)** — *Self-promo risk: LOW-MEDIUM.* On popular "how to pass air brakes" videos, leave a genuinely helpful comment; if you make even one short "seven-step check in 60 seconds" video, the description links the quiz. Optional, only if bandwidth allows.

**Golden rule for all five:** Every post must be useful even if the link were removed. If it isn't, it's spam — don't post it.

---

## 7. Compliance & Brand Notes

**KDP-listing mirror risk:** Any site copy that also appears in the Amazon book description must avoid KDP-prohibited promotional superlatives. **Banned in copy that mirrors the listing:** `#1`, `best-seller`/`bestseller`, `best`, `#1 Amazon`, `award-winning`, `top-rated`, `ultimate`, `guaranteed pass`, `99% pass rate`, and time/promo words (`free`, `sale`, `new`) *in the listing metadata*. NOTE: "free" is fine on the *website* (it describes the quiz) but must not appear in KDP keyword/title fields. Keep website marketing copy and KDP metadata as separate documents so a superlative never leaks into the listing.

**No government-affiliation claims:** The site must NOT imply DMV, FMCSA, AAMVA, state, or federal endorsement. Avoid "official," "DMV-approved," "FMCSA-certified," or state seals/logos. Don't use ".gov" styling or official-looking badges. Describe content as exam-*style* / based on the public CDL manual, never as the actual exam.

**Non-affiliation disclaimer (place in footer of every page):**
> *Haul Pass is an independent study resource created by Wade Calloway. It is not affiliated with, endorsed by, or sponsored by any state DMV, the FMCSA, AAMVA, or any government agency. Practice questions are the author's own original work, written in the style of the CDL knowledge test, and do not reproduce any official exam. Passing a practice quiz does not guarantee passing the official test.*

**Original-content attestation:** All quiz questions are Wade's own authored questions — do not copy from driving-tests.org, state manuals verbatim, or competitor banks (copyright + duplicate-content SEO penalty). Paraphrasing the public CDL manual's *facts* is fine; copying its *wording* is not.

**Honest claims only:** No "guaranteed to pass," no fabricated pass-rate percentages, no invented testimonials. Honesty is also a deliverability and trust asset for the email list.

---

## Build Priority (do in this order)

1. `/air-brakes/practice-test/` (the traffic anchor) + score screen + opt-in + cheat-sheet PDF + Email 1.
2. The three Air Brakes procedure/credential pages (seven-step, pressure numbers, remove-L-restriction) with internal links into the quiz.
3. Homepage hub + `/cdl-endorsements/` + `/study-guides/` bridge page. Submit sitemap to Search Console.
4. Full 6-email sequence in the email tool.
5. Hazmat cluster (clone template). Then seed via Reddit/forum/Quora value posts.
6. Roll out remaining endorsements one per book launch.
