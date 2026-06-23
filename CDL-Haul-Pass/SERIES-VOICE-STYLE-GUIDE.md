# Voice & Style Guide — Haul Pass CDL Series

**Purpose:** Lock voice, reading level, formatting, and forbidden vocabulary before drafting any book, so all six read as one consistent shelf.

---

## Voice (one paragraph)

Plain, direct, and respectful of a working person's time. The reader is often a career changer, a current driver adding an endorsement, or someone for whom English is a second language — frequently studying tired, after a shift or between hauls. Short sentences. Concrete words. Move from "what the rule is" to "why it matters on the road" to "how it shows up on the test," without ceremony. Where the test wants memorization (hazard classes, placard colors), say so plainly and give a memory hook. Where it wants judgment (what to do at a scene), walk the reasoning. No hype, no "you've got this" filler. Earned encouragement appears only inside a worked answer, after the thinking is shown.

## Reading level

- **Target:** Grade 6–8 (Flesch-Kincaid ~7). This is LOWER than the PTCB book by design.
- **Why:** The CDL audience skews ESL (~18% of truckers foreign-born, rising) and includes many who haven't taken a written test in years. Higher reading level = lower pass rate = bad reviews. English-proficiency rules are now strictly enforced, but the *study aid* must be maximally accessible.
- **Tools:** Run drafts through a readability checker; flag every sentence over 20 words. Prefer one idea per sentence.

## Tense & POV

- **POV:** Second person ("you") to the reader; third person for describing rules/procedures ("the driver must…").
- **Tense:** Present tense throughout.
- **No first-person plural** ("we/our") in instruction — sounds club-like.

## Forbidden vocabulary (KDP / AIMM heritage)

Cannot appear in title, subtitle, description, keywords, or cover:

| Banned | Why |
|---|---|
| best, bestseller, #1, top (promotional), ultimate, complete, most, secrets | Promotional superlatives — KDP bot-flag |
| free, bonus, gift | Promotional incentives — KDP bot-flag |
| guaranteed, guarantee, proven, pass guaranteed, 100% | Outcome claims — KDP bot-flag |
| $, dollar, salary, income, earn, "make money" | Income claims — AIMM heritage |
| official, approved, endorsed, certified by | False-affiliation — trademark risk |

**Allowed in body only (never metadata):** "passing score", "pass the test" (factual), "study smarter" (non-promotional context).

## Forbidden voice patterns

| Avoid | Reason |
|---|---|
| "You've got this!" / "Believe in yourself!" | Motivational filler; off-tone |
| "Don't worry, it's tricky!" | Patronizing |
| "As we discussed earlier…" | Just say "see Chapter X" |
| "Now let's dive into…" | Speaker filler |
| "It's important to note that…" | Padding; cut |
| "Studies show…" (no source) | Name the source or drop it |
| Rhetorical questions in body | Ask real practice questions instead |

## Forbidden content patterns

| Avoid | Reason |
|---|---|
| Copying AAMVA/state-manual text, tables, or diagrams | Copyright (see SERIES-COMPLIANCE §C) |
| "The test won't change" / "pass guaranteed" | Outcome/accuracy claim |
| Comparing to named competitor guides | Trademark + libel risk |
| Real shipping-paper / company data | Use composite, illustrative examples |
| Specific legal advice for a real haul | The book teaches the rules; it's not a compliance consultancy |

## Required content patterns

| Pattern | Where |
|---|---|
| **`[VERIFY]` flag** | Every regulatory fact, placard/hazard-class detail, fee, and answer key. Format: `[VERIFY: source — date]`. Reviewer scans for these. |
| **Source attribution** | Claims about federal rules cite the source. Format: `(per 49 CFR §172.504)` or `(per the current state CDL manual)`. |
| **Chapter back-references in rationales** | Every practice-test rationale ends with `(See Chapter X.Y)`. |
| **Memory hook per memorizable list** | Hazard classes, placard colors, etc. get one mnemonic or pattern the reader can hold. |
| **"On the road" connection** | Each rule ties to a concrete driving/loading situation — this is what beats a dry manual reword. |

## Formatting conventions

| Element | Style |
|---|---|
| **Chapter titles** | "Chapter 3 · Hazard Classes" (em-dash separator) |
| **Section headings** | Numbered: "3.2 The Nine Hazard Classes" |
| **Sub-headings** | Bold lowercase: "**what the rule is**", "**why it matters**", "**on the test**", "**memory hook**" |
| **Regulation citations** | First mention spell out + cite: "Hazardous Materials Table (49 CFR §172.101)". Subsequent: the Table. |
| **Hazard classes** | "Class 3 (Flammable Liquids)" — number + name |
| **Practice questions** | Numbered Q1, Q2…; four options A, B, C, D |
| **Answer keys** | "**Q7: C** — Placards go on all four sides of the vehicle. (See 4.3)" |
| **Tables** | Used liberally (hazard classes, placard table, study plans) — compile cleanly in weasyprint |

## Practice question quality bar

Every question must pass all of these before publishing:

1. **Source-traceable** — the correct answer verifies against 49 CFR / the current state CDL manual; source goes in the rationale or `[VERIFY]` tag.
2. **Single defensible answer** — exactly one correct under any reasonable reading.
3. **Plausible distractors only** — each wrong option is what a half-prepared candidate might pick. No joke options. No "all/none of the above."
4. **Vocabulary parity** — uses only terms the chapter has introduced.
5. **Stem self-contained** — no "see Q5 above."
6. **Reading level** — same Grade 6–8 bar; sentences ≤20 words.
7. **One concept per question** — no double-barreled stems.
8. **Format fidelity** — 4-option MCQ, matching the real endorsement test style.
9. **Rationale = why right + why the top distractor is wrong + back-reference.**
10. **Option-length parity** — options within ~±5 words of each other (length asymmetry telegraphs the answer).

### Difficulty distribution (per practice test)
| Band | Example | Target % |
|---|---|---|
| Recall | "What color is a Class 3 placard?" | 40% |
| Understanding | "Why must placards be on all four sides?" | 25% |
| Application | "You're loading a Class 8 next to a Class 1.4 — what does the Segregation Table require?" | 30% |
| Analysis | "Two rules seem to conflict at the dock; which governs?" | 5% |

The endorsement tests are simpler than PTCE — recall-heavier — so the curve is flatter than the PTCB book, but keep real Application items so the reader isn't blindsided by scenario questions.

## Anti-AI-tells checklist (scrub before commit)

- [ ] "Furthermore / Moreover / Additionally" stacking → paragraph breaks
- [ ] "It is important to note that…" → cut
- [ ] "In conclusion / To summarize" → cut
- [ ] "Delve into / Navigate / Robust / Comprehensive / Realm / Landscape / Tapestry" → cut
- [ ] "Not only X but also Y" → cut
- [ ] Repeated three-item parallel lists → vary length
- [ ] Closing every chapter with "Remember:" / "Key takeaway:" → vary or drop
- [ ] Em-dash once per paragraph → use sparingly

## Voice samples (target)

**Good — opener:**
> The Hazmat test has 30 questions. You need 24 right to pass — that's 80%. Most of those questions come from a handful of topics: hazard classes, the Hazardous Materials Table, shipping papers, and placards. Learn those four cold and you've covered most of the test.

**Good — rule explanation:**
> **what the rule is.** Placards go on all four sides of the vehicle — front, back, and both sides.
> **why it matters.** A firefighter arriving at a crash needs to read the hazard from any direction before getting close.
> **on the test.** Expect a question that asks how many placards a load needs, or where they go.

**Bad — too padded / AI-tell:**
> It is important to note that placarding is a fundamentally critical aspect of hazardous materials transportation that drivers must comprehensively understand in order to navigate the complex regulatory landscape.

**Bad — too motivational:**
> Don't stress about placards — you've totally got this! Let's dive in together and unlock the secrets.
