# Voice & Style Guide — PTCB Exam Prep 2026-2027

**Purpose:** Lock voice, tone, formatting, and forbidden vocabulary before manuscript drafting so every batch is consistent.

---

## Voice (one paragraph)

Plain, current, and useful. The reader is a working adult preparing for a high-stakes certification while also clocking shifts, raising kids, or balancing a full-time job. Every paragraph respects their time. Sentences are short. Explanations move from "what" to "why" to "what you do" without ceremony. Where the exam wants memorization, the book says so. Where the exam wants reasoning, the book walks the reasoning. No motivational filler. No "you've got this" closers. Earned warmth shows up only in rationales after a question is worked.

## Reading level

- **Target:** Grade 9–10 (Flesch-Kincaid ~9.5)
- **Why:** PTCE candidates include high-school graduates, ESL learners, career changers. Higher reading level = lower comprehension = lower pass rate = bad reviews.
- **Tools:** Run drafts through Hemingway Editor; flag every sentence over 25 words.

## Tense & POV

- **POV:** Second person ("you") when addressing the reader; third person when describing pharmacy practice. Never first-person plural ("we", "our") in exam prep — sounds club-like.
- **Tense:** Present tense for everything ("the technician verifies", not "the technician will verify"). Exam questions are present-tense by convention.

## Forbidden vocabulary (KDP / AIMM heritage)

These cannot appear in title, subtitle, description, keywords, or cover:

| Banned word | Why |
|---|---|
| best, bestseller, #1, top (in promotional sense), ultimate, complete, most | Promotional superlatives — KDP bot-flag |
| free, bonus, gift | Promotional incentives — KDP bot-flag |
| guaranteed, guarantee, proven, money-back | Outcome claims — KDP bot-flag |
| $, dollar, INR, ₹, salary, income, earn | Income claims — AIMM heritage |
| pass rate, pass the exam (in promotional sense) | Outcome implication — heightens trademark risk |

**Allowed in body text only (NEVER in metadata):**

| Word | Context |
|---|---|
| "top 200 drugs" | Industry-standard reference list; appears in body |
| "best practices" | Pharmacy operations context only |
| "completeness" / "completion" | Workflow context only |
| "passing score" | Factual reference to the 1,400 passing score |

## Forbidden voice patterns

| Avoid | Reason |
|---|---|
| "You've got this!" | Motivational filler; not exam-prep tone |
| "Don't worry if you didn't get this — it's tricky!" | Patronizing; readers can self-assess |
| "Believe in yourself!" | Off-tone for technical study |
| "As we discussed earlier..." | Lazy callback; just say "see Chapter X" |
| "Now let's talk about..." | Speakers' filler; text doesn't need pauses |
| "It's important to remember that..." | Padding; cut it |
| "Studies show that..." (without source) | If a study is cited, name it; otherwise drop |
| Rhetorical questions in body text | Reads as filler; ask actual practice questions instead |

## Forbidden content patterns

| Avoid | Reason |
|---|---|
| Specific patient dosing advice | "You should take X" — liability; the book teaches *how dosing is calculated*, not what dose to take |
| Outdated DEA scheduling | Schedule changes happen; cite "as of [date]" |
| PTCB endorsement implication | "PTCB-approved", "PTCB-trusted", "the PTCB recommends" — never |
| "Pass guaranteed" / "100% pass" | Outcome claim violation |
| Comparing to other study guides by name | Trademark + libel risk |
| Personal anecdotes about specific patients | HIPAA-adjacent risk; use composite/anonymized scenarios instead |

## Required content patterns

| Pattern | Where |
|---|---|
| **`[VERIFY]` flag** | Every drug profile fact, math answer key, federal-law citation, drug-interaction claim. Format: `[VERIFY: source — date]`. Reviewer scans for these. |
| **Source attribution** | Every claim about FDA, DEA, USP, DSCSA includes the source document name. Format: `(per DSCSA Section 582)` or `(per USP <797> 2023 revision)`. |
| **Chapter back-references in rationales** | Every practice-test rationale ends with `(See Chapter X.Y)` pointing to the teaching section. |
| **Worked examples for math** | Every math concept gets one fully worked example before practice problems. Show every step. |
| **Counseling point on every drug profile** | One line of "what the technician needs to know to flag" — this is what differentiates this book from a drug encyclopedia. |

## Formatting conventions

| Element | Style |
|---|---|
| **Chapter titles** | "Part 5 · Federal Requirements" (em-dash separator, sentence-case after) |
| **Section headings** | Numbered: "5.3 DSCSA and Track-and-Trace" |
| **Sub-headings** | Bold lowercase: "**why this matters**", "**worked example**", "**common trap**" |
| **Drug names** | Brand name capitalized (Lipitor), generic name lowercase (atorvastatin). Format: "Lipitor (atorvastatin)". |
| **CSA schedules** | Roman numerals: Schedule II, Schedule III. Always capitalize "Schedule". |
| **USP chapters** | Format: "USP <797>" with angle brackets. |
| **Federal acts** | First mention spell out + abbreviate: "Drug Supply Chain Security Act (DSCSA)". Subsequent: DSCSA. |
| **Practice questions** | Numbered Q1, Q2, Q3 within each test. Four options labeled A, B, C, D. |
| **Answer keys** | Format: "**Q15: B** — Atorvastatin (Lipitor) is an HMG-CoA reductase inhibitor (statin). (See 2.1)" |
| **Tables** | Used liberally for drug classes, schedules, conversion factors. Markdown tables compile to weasyprint tables cleanly. |
| **Worked math** | Each step on its own line; final answer in **bold**. Show units throughout. |

## Drug profile card layout (200 cards)

Each card occupies one cell in a 2-column × 2-row grid (4 cards per page). Schema:

```
┌────────────────────────────────────┐
│ LIPITOR (atorvastatin)             │
│ Class: HMG-CoA reductase inhibitor │
│ Indication: Hyperlipidemia         │
│ Strengths: 10, 20, 40, 80 mg tab   │
│ Storage: Room temp, light-protect  │
│ Counsel: Muscle pain → report      │
│ [VERIFY: Drugs.com 2026-05]        │
└────────────────────────────────────┘
```

CSS handles the box rendering. The `[VERIFY:]` tag stays in the typeset book — it functions as a "last verified" stamp for the reader and a transparency signal.

## Practice question quality bar

- **Plausible distractors only.** Wrong answers must be wrong, but plausibly so. "All of the above" / "none of the above" forbidden (real PTCE doesn't use them).
- **One correct answer.** No "more than one might be correct."
- **No trick questions.** Reasonable interpretation should lead to the right answer.
- **Rationale explains why the right answer is right AND why the most tempting distractor is wrong.**
- **Reading level matches body chapters.** Don't use vocabulary the chapter doesn't introduce.
- **Domain weight respected per test.** Each 90-question test must hit Medications ~32, Patient Safety ~21, Order Entry ~20, Federal ~17. Off-weight tests = bad practice exposure.

## Anti-AI-tells checklist

Things to scrub from any AI-drafted content before commit:

- [ ] "Furthermore" / "Moreover" / "Additionally" stacking — replace with paragraph breaks
- [ ] "It is important to note that" / "It should be noted that" — cut
- [ ] "In conclusion" / "To summarize" — cut
- [ ] Em-dashes at the rate of one per paragraph — keep but use sparingly
- [ ] "Delve into" / "Dive into" / "Navigate" / "Robust" / "Comprehensive" / "Tapestry" / "Realm" / "Landscape" — cut
- [ ] Three-item lists with parallel structure repeated — vary list lengths
- [ ] "Not only X but also Y" — cut
- [ ] Sentences starting with "Indeed" or "Furthermore" — cut
- [ ] Repetition of "in essence" / "essentially" / "fundamentally" — cut
- [ ] Closing every chapter with "Remember:" or "Key takeaway:" — vary or drop

## Voice samples (target)

**Good — Federal Requirements opener:**
> The Federal Requirements domain grew the most in the January 2026 outline — from 12.5% of the exam to 18.75%. That is roughly 17 questions out of 90, up from 11. Two changes drive the increase: DSCSA serialization moved into testable scope, and medication recalls expanded into a fuller treatment.
>
> This chapter walks both.

**Good — drug profile rationale:**
> **Q22: C** — Warfarin is an oral anticoagulant that competitively inhibits Vitamin K epoxide reductase. Option A (heparin) is correct as an anticoagulant but is parenteral, not oral. Option B (aspirin) is an antiplatelet, not an anticoagulant. Option D (clopidogrel) is an antiplatelet. (See 2.1)

**Good — math worked example:**
> **Example: A patient is to receive 1,000 mg of vancomycin in 250 mL of D5W over 90 minutes. Calculate the infusion rate in mL/hr.**
>
> Volume = 250 mL
> Time = 90 minutes ÷ 60 = 1.5 hours
> Rate = 250 mL ÷ 1.5 hr = **166.7 mL/hr**

**Bad — too motivational:**
> Don't worry if federal law feels overwhelming — you've got this! Let's dive into the world of DSCSA together and unlock its secrets.

**Bad — too padded:**
> It is important to note that the Drug Supply Chain Security Act, which is often referred to by its acronym DSCSA, was passed in 2013 and is fundamentally a piece of legislation that, in essence, governs the tracking of pharmaceuticals throughout the supply chain in a comprehensive manner.

**Better:**
> The Drug Supply Chain Security Act (DSCSA), passed in 2013, requires the pharmaceutical supply chain to track every prescription drug from manufacturer to dispenser using serialized product identifiers. The January 2026 PTCE outline added DSCSA to the Federal Requirements domain.

---

## Practice Question Quality Standard (post deep R&D, 2026-05-30)

These rules supersede the earlier "Practice question quality bar" section. Source: `research/deep-rd-question-quality.md`.

### The 10-criterion elite question framework

Every question must pass all 10 checks before publishing:

1. **Source-traceable correctness** — the correct answer can be verified against a primary source (PTCB, FDA, DEA, HHS, USP, etc.); the source goes in the rationale or the Auditable Source Margin
2. **Single defensible answer** — exactly one option is correct under any reasonable interpretation
3. **Distractor plausibility** — every wrong option could be chosen by a candidate who knows ~50% of the material
4. **Domain vocabulary parity** — the question uses terms defined in the chapter or its predecessors; no out-of-vocabulary surprises
5. **Stem self-containment** — the question stem stands alone; no "see Q22 above"
6. **Reading level** — Flesch-Kincaid ≤10; sentences ≤25 words; technical terms only after first introduction
7. **One concept under test** — no double-barreled questions; if the question asks two things, split it
8. **Exam-format fidelity** — 4-option MCQ, no "all/none of the above", no true/false hybrid, no Likert scales
9. **Rationale tied to chapter** — every rationale ends with `(See [chapter.section])`
10. **Verifiability stamp** — every fact-sensitive question carries an Auditable Source Margin tag the CPhT reviewer can confirm

### The 4-move rationale structure (mandatory for all Part 7 Qs)

Every full-test and drill-kit answer key uses exactly this structure:

```
**Q[N]: [LETTER]** — [STATE: 1 sentence stating why the correct answer is correct, with source.]
[DEFEND: 1 sentence defending the correct answer against the closest distractor.]
[ELIMINATE: 1 sentence eliminating the top distractor by name.]
[REFERENCE: (See [chapter.section]) — back-reference to the teaching section.]
```

Target length: 35–80 words. Chapter-end Qs may use a shorter 2-move rationale (state + reference); Part 7 Qs always use 4-move.

### The 5 distractor-design rules

1. **Off-by-one** — wrong by one decimal place, one zero, or one unit conversion
2. **Mechanism-vs-class swap** — drug from the same class but wrong mechanism (or vice versa)
3. **Schedule mix-up** — Schedule III drug labeled as II, Schedule IV labeled as III, etc.
4. **Decimal / unit trap** — mg vs mcg vs g; mL vs L; teaspoon vs tablespoon
5. **Plausible non-compliant shortcut** — what the candidate would do if they forgot the federal rule

Wrong options must come from these five buckets in some combination. No joke distractors, no jargon-soup options, no near-blank options.

### Option-length parity rule

Across all four options of a question, character count must vary by ≤ ±5 words from the median. Length asymmetry telegraphs the correct answer ("the longest option is usually right"). Editor scans length on every Q.

### Bloom-adapted difficulty distribution (across 1,245 Qs)

| Band | Description | Target % | Per 90-Q test | Per 60-Q drill kit |
|---|---|---|---|---|
| Recall | "What is the schedule of oxycodone?" | 35% | ~32 | ~21 |
| Understanding | "Why are Schedule II refills prohibited?" | 25% | ~22 | ~15 |
| Application | "A patient brings a Sch II Rx 35 days after issue. What do you do?" | 30% | ~27 | ~18 |
| Analysis | "Two federal rules conflict in this scenario. Which controls and why?" | 10% | ~9 | ~6 |

Domain weight overrides band weight when in conflict — i.e., always hit the 2026 outline domain weights first (Medications 35%, Patient Safety 23.75%, Order Entry 22.5%, Federal 18.75%), then balance bands within each domain.

### The 8 indie-author failure modes to never trip

1. Stale federal scheduling (e.g., still labeling marijuana Schedule I as-of-2024)
2. Math answer-key errors (re-solve every problem twice)
3. "All of the above" or "none of the above" options (real PTCE doesn't use them)
4. Joke distractors that telegraph the answer
5. Stem-leak (the stem contains the answer)
6. Easy-only sets (no Application or Analysis questions)
7. Vocabulary drift (using terms the chapter never defined)
8. Outdated federal facts (REMS programs, CMP amounts, scheduling)

---

## Anti-features (do NOT include in any chapter)

Per deep R&D candidate-journey analysis, these patterns LOOK helpful but break the reader's journey:

- **No gamification layer** — no completion badges, streak counters, "level up" mechanics, or "you're 47% through!" progress meters
- **No motivational filler** — "you've got this", "believe in yourself", "your dream is within reach"
- **No fabricated reader testimonials** in the manuscript itself ("Sarah from Texas said...")
- **No outcome promises** — "you will pass", "guaranteed score improvement"
- **No comparison-to-competitor language** ("better than Mometrix")
- **No fake author credentials** (Marina Kalb claims no CPhT/PharmD/RPh)
