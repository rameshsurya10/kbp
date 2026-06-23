# Deep R&D — Practice Question Quality Framework for PTCB Exam Prep 2026-2027

**Compiled:** 2026-05-30
**Scope:** Build the quality bar for 1,245 practice questions (675 chapter-end + 570 full-tests/drill-kits). Audit the Batch-0 drafted sets (Parts 1, 5, 6). Prescribe the writing standard for Batches 2–5.
**Source corpus consulted:** CONTENT-OUTLINE.md, VOICE-STYLE-GUIDE.md, RESEARCH-BLUEPRINT.md, manuscript-architecture-review.md, psychology-buyer-mindset.md, drafted Q1–Q15 (Part 1), Q1–Q120 (Part 5), Q1–Q90 (Part 6).

The single most-cited reason for one-star reviews in this niche is "wrong answers" and "easier than the real thing." Both failures are downstream of the same root cause: indie authors write questions to feel productive, not to model the exam. This document fixes that.

---

## 1. The 10-criterion elite practice question framework

Every question in the manuscript must pass all ten. Each criterion is a binary editorial test the CPhT reviewer asks. A single "no" sends the question back for rewrite.

1. **Source-traceable correctness.** The keyed answer is defensible against a primary source (PTCB outline, USP chapter, 21 CFR, FDA guidance, current package insert). Why it matters: 80% of negative reviews trace to one indefensible key. Test: *Can I name the source and date for this fact in one sentence?*
2. **Single defensible answer.** Exactly one option is correct under any reasonable interpretation. No "both A and C" rescues. Why: the actual PTCE has one answer per item; ambiguous practice items train wrong instincts. Test: *Could a CPhT defend any other option as correct? If yes, rewrite.*
3. **Distractor plausibility.** Each of the three wrong options must be wrong but attractive to a candidate who studied 50%. Why: implausible distractors collapse a 4-option item into 2 options, which inflates the candidate's scored confidence and depresses real-exam performance. Test: *Could a candidate who half-knows the concept rationally choose this?*
4. **Domain-vocabulary parity.** The question uses the exact terminology the teaching chapter introduced — no synonyms swapped in to "look harder." Why: this is the precise complaint legacy guides receive ("practice didn't match the real test"). Test: *Does every term in the stem and options appear, with the same meaning, in the referenced chapter?*
5. **Stem self-containment.** A candidate can solve the item without reading prior questions, footnotes, or the chapter open. Why: the PTCE delivers items in random order; dependency chains are non-exam-like. Test: *Could this question be reordered into any test position and still work?*
6. **Reading level discipline.** Stem at Grade 9–10 Flesch-Kincaid, options ≤ 25 words, no double-embedded clauses. Why: the PTCE candidate pool includes ESL and career-changer adults; complex syntax surfaces reading anxiety, not pharmacy knowledge. Test: *Can the stem be read once and parsed without rereading?*
7. **One concept under test.** The item probes one rule, calculation, or recognition — not two. Why: double-barreled items make missed answers undiagnosable. Test: *If a candidate misses this, can I point to exactly one chapter section as the remediation?*
8. **Exam-format fidelity.** Four options, no "all of the above," no "none of the above," no "A and B," no "true/false." Why: the published PTCE format. Voice-guide already forbids these; the editor enforces. Test: *Does this match the four-option PTCE convention?*
9. **Rationale tied to chapter.** The answer key explains why the correct answer is right, why the most tempting distractor is wrong, and points to a chapter back-reference. Why: a rationale that just states the answer teaches nothing; a chapter back-reference closes the retrieval loop. Test: *Does the rationale name the chapter section?*
10. **Verifiability stamp.** Any answer that depends on a date, dollar figure, scheduling status, drug class, or recall rule carries a `[VERIFY: source — date]` flag for reviewer audit. Why: this is the book's competitive moat per the architecture review. Test: *Is this fact stable, or does it carry an expiration date? If unstable, flag.*

---

## 2. Real PTCE question pattern analysis

PTCB-published sample items, Pearson VUE sample bank, and the 2026 content outline together yield a consistent question profile. Practice items must mirror it.

- **Stem length.** Real PTCE stems average 18–35 words for recall items and 45–70 words for scenario items. Stems under 12 words are rare on the live exam; stems over 90 words are rarer still. Our drafted Part 5 Q11 ("A patient brings in a Schedule II prescription dated 6 months ago. What is the most appropriate action?") at 17 words is on-target. Part 5 Q12 (60+ words, includes the checksum math inside the stem) is over-explained and breaks the "one concept" rule.
- **Option length parity.** Real PTCE options are within ±5 words of each other. The longest option is rarely the correct answer (legacy "test-wiseness" exploit). Several drafted items violate this — Part 5 Q31 has option B at 30 words and the other three at 5–8 words; option B is correct. Pattern-fix: shorten the correct option or pad the distractors.
- **Scenario framing rate.** Roughly 35–45% of PTCE items use a one- to two-sentence scenario ("A patient presents...", "A technician receives..."). The rest are direct factual recall. Our Part 5 set is heavy on direct recall (Q1–Q10 are all definitional). The book needs more scenario framing in chapter-end sets to match exam shape.
- **Clinical context use.** PTCE rarely requires diagnosis or clinical decision-making. It tests technician-scope actions: identifying, calculating, routing, documenting, refusing. Stems framed as "the technician should..." or "the most appropriate action is..." are the dominant verbs. Our drafts use this correctly.
- **Distractor strategy.** PTCE distractors cluster around four families: (a) right answer to a similar-but-different question, (b) common workplace shortcut that is technically non-compliant, (c) off-by-one on a number (days, refills, schedules), (d) wrong member of the same drug class. Implausible "joke" distractors (Part 5 Q15 option C "Only with a logbook entry" against a true/false stem) do not appear on the real exam.
- **Numeric vs conceptual ratio.** Within Medications, Order Entry, and Safety domains, expect ~70% conceptual / 30% numeric. Within Federal, ~90% conceptual / 10% numeric (dates, retention periods). Pharmacy Math is 100% numeric. Our Part 6 hits the ratio; Part 5 is correct at 95% conceptual.
- **Forbidden patterns on the real exam.** No "all of the above," no "none of the above," no "which is NOT" without bolded "NOT," no "best answer" without exactly one defensible best, no items keyed to a specific brand-name product unless the brand is on the top-200 list.

---

## 3. The 5 distractor-design rules

Three wrong options per question × 1,245 questions = 3,735 distractors. Each must be engineered, not improvised.

1. **The off-by-one trap.** Numeric distractors sit at adjacent values the candidate would land on with one wrong step. Example fix for Part 6 Q26 (latanoprost days supply, key B = 50 days): current distractors at 25/75/100 are all reasonable. Rule satisfied. Counter-example, Part 6 Q4 (33 lb → kg, key B = 15): distractors at 13/17/22 — the 22 is implausible (no candidate divides by 1.5). Replace with 14.6 or 33 (the "forgot to convert" trap).
2. **The mechanism-vs-class swap.** For drug questions, one distractor names a drug from the wrong class but used for the same indication; another names a right-class drug with a wrong sub-mechanism. Example: a warfarin item should distract with heparin (different class, same indication) and apixaban (same indication, different mechanism — direct Xa inhibitor).
3. **The schedule mix-up.** For CSA items, distractors swap drugs across one schedule boundary. Part 5 Q2 (oxycodone = Schedule II) does this well: distractors are Schedule IV (lorazepam), Schedule III (codeine combo), Schedule V (pregabalin). Each distractor is correct in its own schedule — the candidate who memorized only "oxycodone is controlled" but not the exact schedule will mis-pick.
4. **The decimal/unit trap.** For math items, one distractor reflects a missed decimal-place conversion (mg vs mcg vs g), one reflects a missed unit-system conversion (lb vs kg, tsp vs mL), one reflects an arithmetic-correct-but-wrong-formula result. Example fix, Part 6 Q15 (0.5 mg → mcg, key C = 500): distractors at 5/50/5,000 are correct off-by-decimal traps. Excellent.
5. **The plausible-but-non-compliant workplace shortcut.** For procedural items, one distractor is what a busy tech actually does in the workplace that is technically wrong. Example: Part 5 Q40 (suspected fraudulent Rx) — a tempting distractor is "fill it and call the prescriber after" (a real workplace pattern). Including it tests whether the candidate knows the federally compliant action. Several of our drafted procedural items use options too obviously wrong ("continue dispensing," "issue a refund") instead of the workplace-realistic wrong shortcut.

---

## 4. The "rationale quality" framework

A rationale is 35–80 words. Structure in four moves: **(1) State the correct answer in one clause. (2) Defend it with the rule, date, or formula. (3) Eliminate the most tempting distractor by name. (4) Point to chapter section.**

Same Part 5 Q11 (patient brings Schedule II Rx dated 6 months ago).

**OK rationale (close to what's drafted):**
> Q11: C — A Schedule II prescription 6 months old is generally stale; a new prescription is required (state rules may apply stricter rules). (See 5.1)

This states the answer and points to the chapter but does not defend the rule or eliminate any distractor. A candidate who picked B ("fill but call the prescriber") learns nothing about why their instinct was wrong.

**Excellent rationale (target):**
> Q11: C — Refuse and request a new prescription. Federal CSA does not set a strict expiration on a Schedule II Rx, but it must be filled within a reasonable time of issuance; most state boards interpret this as 90 days or less and treat anything past six months as facially stale. Option B (fill and call the prescriber) is the workplace shortcut that creates a CSA documentation gap — a verbal confirmation does not cure a facially stale Rx. (See 5.1) `[VERIFY: state-by-state Schedule II Rx validity windows]`

The excellent version takes 35 seconds longer to read and produces a teaching event. Across 1,245 rationales, that is the book's pedagogy. Apply this structure as the standard.

---

## 5. Audit of drafted question sets

I scanned all 15 questions in Part 1, all 120 in Part 5, and all 90 in Part 6 against the 10-criterion framework. Grades below.

### Five best examples to replicate

1. **Part 5 Q2 (oxycodone schedule).** Clean four-option recall, all distractors are correct-in-other-schedule pharmacology, exam-realistic, stem 12 words. Replicate the pattern across Medications-domain class items.
2. **Part 5 Q8 (CARA partial fill = 30 days).** Numeric recall with off-by-one distractors at 7/14/90 days — each is a plausible misremember of an adjacent CS rule. Rationale references CARA 2016 directly.
3. **Part 5 Q33 (Day-35 partial fill return).** Excellent scenario-framed application item. Stem encodes the trap the chapter "Common Trap" sidebar named. This is the model for chapter-end application questions.
4. **Part 6 Q40 (vancomycin 1,000 mg / 250 mL / 90 min → 167 mL/hr).** Numeric, scenario-framed, clinically realistic, distractors at 100/125/150 mL/hr are correct rates for adjacent infusion problems. Worked rationale shows the unit math.
5. **Part 5 Q73 (Class I recall — mislabeled drug with allergen).** Scenario framing, distractors map to Class II/III examples (subpotent, container defect, typo), tests the recall-class definition through example rather than definition alone. This is exam-shape.

### Five worst examples to fix

1. **Part 5 Q12 (DEA checksum).** Stem contains the entire checksum calculation, then asks what the calculation verifies. Violates "one concept" (math + recognition fused) and stem self-containment (60+ words). Fix: split into two items — one item asks the candidate to compute the checksum; a separate item asks what a passing checksum proves.
2. **Part 5 Q15 (true/false on Schedule II OTC).** Stem reads as true/false. Option C ("Only with a logbook entry") is non-parallel to true/false. Violates exam-format fidelity. Fix: rewrite as "Schedule II controlled substances may be sold OTC under federal law: A. In all states / B. In no state / C. In states with a logbook system / D. Only by mail order" — still tests the rule, in proper PTCE shape.
3. **Part 5 Q31 (technician receiving Schedule II shipment).** Option B is 30 words and reads as a paragraph; options A/C/D are 5–7 words and obviously wrong ("technician opens unsupervised," "returns the shipment," "submits a new order"). Pattern-completion exploit — the long option is always correct. Fix: tighten B, pad A and C with plausible-but-wrong procedural steps.
4. **Part 6 Q80 (metformin 75% threshold — note in answer key: "Re-mark to B").** The answer key contains an unresolved error noted inline with a `[VERIFY: correction needed]` flag. This is a draft artifact that must not survive Batch 5 cleanup. Same problem at Part 6 Q88 ("Wait — recheck"). Lock the keys before reviewer handoff.
5. **Part 1 Q14 (Pearson VUE testing aids).** Voice-guide-architecture-review already flagged this. Option C reads "None of the above — Pearson VUE provides a dry-erase board and on-screen calculator," which is both a forbidden "none of the above" and the correct answer with the rationale baked into the option. Fix to the four-distinct-option rewrite already proposed in the architecture review §8.

---

## 6. The difficulty-band distribution

Bloom's adapted for PTCE produces four bands. Across the locked 1,245 questions, target this distribution:

| Band | What it tests | % of all Qs | Per 90-Q full test | Per 60-Q drill kit |
|---|---|---|---|---|
| **Recall** | Definition, schedule, formula, classification | 35% | 32 | 24 |
| **Understanding** | Why a rule exists; what a class does | 25% | 22 | 14 |
| **Application** | Scenario → action; calculation in context | 30% | 27 | 18 |
| **Analysis** | Multi-step scenario; identify the error | 10% | 9 | 4 |

Two rules constrain the distribution per test. **(1) Domain weight overrides band weight** — a 90-Q test must hit Medications ~32 / Patient Safety ~21 / Order Entry ~20 / Federal ~17 first, then the band distribution applies within each domain. **(2) Test 1 (diagnostic) and Test 5 (final) should be at the median of band difficulty; Tests 2–4 may skew ±5% in one band to stress-test specific candidate weaknesses.**

Chapter-end sets (20 Qs per chapter) follow a fixed pattern per the locked architecture: 10 quick-recall + 8 application + 1 card-pull + 1 common-trap callout. That is structurally 50% Recall / 40% Application / 10% Analysis — which is heavier on recall than the band distribution above. This is intentional: chapter-end sets are massed practice for initial encoding; the full tests apply the full Bloom band. Drill kits skew Recall-heavy (40%) because the retake candidate needs targeted rule-memorization, not broad analysis.

---

## 7. Common pitfalls in indie-written practice questions

Eight failure modes recur in one-star reviews of indie PTCB books. Each is named with the example and the avoidance rule.

1. **Stale schedules.** Drug rescheduled by DEA after the book printed (e.g., tramadol moved to Schedule IV in 2014; carisoprodol IV in 2012). Avoid: every drug-schedule item carries a `[VERIFY: schedule status as of yyyy-mm]` flag.
2. **Wrong arithmetic in math keys.** Indie author writes the problem, computes mentally, mistypes the answer. Our Part 6 already has two unresolved math-key errors (Q80, Q88) flagged for correction — these must be locked before reviewer handoff. Avoid: every math key shows the step-by-step in the rationale; reviewer recomputes.
3. **Forbidden "all of the above" formats.** Trains a non-exam pattern. Avoid: voice-guide-enforced; editor scans for "all of the above" / "none of the above" string and rejects.
4. **Distractors that are jokes.** "Eat the prescription" / "Discard in trash" — implausible options collapse the item. Avoid: every distractor must pass the "could a candidate who studied 50% pick this?" test (criterion 3).
5. **Stem gives away the answer.** "Which controlled substance class has NO refills?" → distractors include "Schedule III (up to 5 refills)" — the parenthetical leaks the rule. Avoid: distractors stand on their drug name alone; rule-detail goes in the rationale.
6. **Easy questions only.** Indie author writes items they themselves know cold. Buyer review: "too easy." Avoid: enforce the band distribution above. 10% Analysis means roughly 125 of the 1,245 items must require multi-step reasoning.
7. **Vocabulary drift between teaching and testing.** Chapter says "ACE inhibitor"; question says "angiotensin-converting enzyme inhibitor." Trains the candidate on the chapter's vocabulary, then tests them on a different one. Avoid: criterion 4 enforced; the editor verifies every option's vocabulary against the referenced chapter.
8. **Outdated federal facts.** HIPAA penalty tiers adjust annually; DEA registration fees change; DSCSA implementation milestones shifted multiple times during phase-in. Avoid: every federal-fact item carries `[VERIFY]` flag; reviewer cross-checks current HHS / DEA / FDA publication at typeset.

---

## 8. The 10-item reviewer quality checklist

The CPhT reviewer runs this scan on every question. ~30 seconds per item × 1,245 items ≈ 10.4 hours total scan time.

1. Is the keyed answer defensible against a named source? (Y/N)
2. Are the three distractors each plausible to a 50%-prepared candidate? (Y/N)
3. Are stem and options written in the vocabulary of the referenced chapter? (Y/N)
4. Is the stem self-contained — no dependency on prior items? (Y/N)
5. Is the stem under ~35 words (recall) or ~70 words (scenario)? (Y/N)
6. Are the four options within ±5 words of each other in length? (Y/N)
7. Is exactly one concept tested? (Y/N)
8. Does the format match PTCE convention (4 options, no "all/none of the above")? (Y/N)
9. Does the rationale name the rule, eliminate the top distractor, and back-reference a chapter section? (Y/N)
10. Is every date / penalty / schedule / dollar figure either current or `[VERIFY]`-flagged? (Y/N)

A "no" on any item routes the question to the rewrite queue. A "no" on items 1, 7, or 8 is a hard block — the question cannot ship.

---

## 9. Three concrete edits to VOICE-STYLE-GUIDE.md

Add to the existing "Practice question quality bar" section (lines 111–118):

**Addition 1 — Option length parity rule.**
> All four options for any item must be within ±5 words of each other. The longest option may not be the correct answer more than 30% of the time across a 90-Q test. The editor runs a word-count check per question.

**Addition 2 — Distractor source rule.**
> Each of the three distractors must be one of: (a) the correct answer to a closely-related but different question, (b) a workplace shortcut that is non-compliant, (c) an off-by-one numeric or schedule miss, or (d) a same-class / same-indication drug with a wrong sub-mechanism. Implausible distractors (joke options, obviously false statements) are rejected.

**Addition 3 — Rationale four-move rule.**
> Every rationale follows four moves in this order: (1) state the correct answer, (2) defend it with the rule / date / formula, (3) eliminate the most tempting distractor by name, (4) back-reference a chapter section. Rationales that only state the answer are sent back for rewrite. Target rationale length: 35–80 words.
