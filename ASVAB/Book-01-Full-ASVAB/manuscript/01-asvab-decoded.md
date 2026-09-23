<!-- drafting-notes
Part 1 / Chapter 1 for ASVAB Book 1. Prose only — NO practice items (qa/measure.py must
report stems=0 for this file). Facts drawn verbatim in substance from
.superpowers/sdd/ASVAB-FACTS.txt: ten subtests/four domains (s.1), AFQT = AR+MK+PC+WK only
(s.2), Standard Scores ~50/~60 and the 1997 norming reference group (s.3), CAT adaptivity
and no-review rule (s.4), AI+SI merging into AS on paper while AO IS administered on paper
(s.5 + s.7 correction — the task-4 brief's "AO is not administered" line is superseded by
AUTHORING-CONTEXT.md section 5), the resolved per-subtest counts/time limits (s.6), the
tryout-item caveat (s.6), and PiCAT + Verification Test (s.6).

Timing: the 197-minute CAT figure is presented explicitly as the SUM OF PER-SUBTEST LIMITS,
never as an expected sitting time. Per the coordinator's 2026-09-03 resolution, the duration
is given as a RANGE ("about one and a half to two hours") because the Fact Sheet PDF says
~1 1/2 hours and the applicants page says ~2 hours and both are current official sources;
the range is true under either (supersedes the earlier single-figure-plus-caveat wording).

Section 1.8 ("The test adapts. Your strategy should too.") is the book's differentiating
section per the task brief. No [VERIFY] tags: all facts here are resolved in ASVAB-FACTS.txt
and [VERIFY] is reserved for keyed option lines inside items. Comment stripped at build.
-->

# Part 1 — The ASVAB Decoded

## 1.1 What you are actually walking into

The ASVAB — the Armed Services Vocational Aptitude Battery — is not one test. It is ten separate short tests given back to back, each with its own question count, its own clock, and its own score. Some of those ten decide whether you can enlist. The rest decide what you can do once you're in. Almost nobody explains that difference clearly before test day, and it is the difference that determines how you should study.

You will take it in one of two forms: on a computer at a Military Entrance Processing Station or a satellite testing site, or on paper at a Mobile Examining Team site. The computer version adapts to you as you go. The paper version does not. They measure the same things and produce the same kinds of scores, but they behave so differently under the clock that a strategy that works on one can actively cost you points on the other. Section 1.8 is about that.

This chapter covers, in order: the ten subtests and the four broad areas they fall into; how the AFQT differs from your line scores; how the scores are reported and what the numbers mean; the 1997 reference group your percentile is measured against; how the computer, paper, and at-home versions differ; and finally, how to attack an adaptive test.

\newpage

## 1.2 The ten subtests and the four domains

Here are the ten subtests, in the order they are administered, with what each one measures and the broad domain it belongs to.

| Subtest | Abbr. | What it measures | Domain |
|---|---|---|---|
| General Science | GS | Physical and biological sciences | Science/Technical |
| Arithmetic Reasoning | AR | Arithmetic word problems | Math |
| Word Knowledge | WK | The correct meaning of words in context; the best synonym for a given word | Verbal |
| Paragraph Comprehension | PC | Getting information out of written passages | Verbal |
| Mathematics Knowledge | MK | High-school mathematics principles | Math |
| Electronics Information | EI | Electricity and electronics | Science/Technical |
| Auto Information | AI | Automobile technology | Science/Technical |
| Shop Information | SI | Tools, shop terminology, and shop practices | Science/Technical |
| Mechanical Comprehension | MC | Mechanical and physical principles | Science/Technical |
| Assembling Objects | AO | How an object looks when its parts are put together | Spatial |

Grouped by domain, that is:

- **Verbal** — Word Knowledge, Paragraph Comprehension
- **Math** — Arithmetic Reasoning, Mathematics Knowledge
- **Science/Technical** — General Science, Electronics Information, Auto Information, Shop Information, Mechanical Comprehension
- **Spatial** — Assembling Objects

Two things follow from that table that people miss. First, the technical block is five of the ten subtests — half the test — and none of it counts toward your eligibility to enlist. Second, the two math subtests are not duplicates. Arithmetic Reasoning is word problems, where the hard part is turning a paragraph into an equation. Mathematics Knowledge is straight mathematics — algebra, geometry, number properties — where the equation is handed to you. Different skill, different preparation, different chapter in this book.

\newpage

## 1.3 AFQT versus line scores — the most important paragraph in this book

**Four subtests decide whether you can enlist at all: Arithmetic Reasoning, Mathematics Knowledge, Paragraph Comprehension, and Word Knowledge.** AR, MK, PC, WK. Those four, and only those four, are combined into the **Armed Forces Qualification Test** score — the AFQT. Nothing else feeds it. General Science does not. Electronics Information does not. Mechanical Comprehension does not. Assembling Objects does not.

The AFQT is the gate. Each service sets a minimum AFQT score for enlistment, and if you are under it, the rest of your performance does not matter yet — you are not eligible, no matter how well you did on the technical subtests.

**The other six subtests — GS, EI, AI, SI, MC, and AO — affect job placement.** Each service combines subtest scores into composites, usually called **line scores** or **aptitude area scores**, and those composites determine which military occupations you qualify for. The four AFQT subtests feed into those composites too — math and verbal ability matter to nearly every job — but the six non-AFQT subtests exist *only* for job qualification. They open doors. They do not open the front door.

So the practical version:

- **Weak AFQT, strong technical scores** → you may not be able to enlist at all. Fix the AFQT first, and treat everything else as secondary until it is fixed.
- **Solid AFQT, weak technical scores** → you can enlist, but your list of available jobs may be short and may not contain the one you want.
- **Both strong** → you get eligibility and choice, which is the entire point of preparing.

This is why Part 3 of this book — the four AFQT subtests — is the longest part, and why the diagnostic in Part 2 reports your AFQT-subtest results separately from everything else. If you only have time to prepare for four subtests, you already know which four.

One warning, because this error is everywhere in free online advice: **do not believe any source that tells you General Science, Mechanical Comprehension, Electronics Information, or Assembling Objects counts toward your AFQT.** It is the single most common factual mistake made about this test. Four subtests. AR, MK, PC, WK.

\newpage

## 1.4 How your scores are reported

You will see two kinds of numbers on your score sheet, and they are on completely different scales. Confusing them is how people walk out of MEPS thinking they failed when they didn't, or thinking they aced it when they didn't.

### Standard Scores — the individual subtests

Each of the ten subtests is reported as a **Standard Score**. It is not a percentage and it is not the number of questions you got right. It is a score placed on a fixed scale built so that the average sits at 50.

What that means in practice:

- **About half the population scores at or above 50.** A Standard Score of 50 is an ordinary, middle-of-the-pack result — not a failure, not a distinction.
- **About 16% of the population scores at or above 60.** A 60 puts you in roughly the top sixth. That is a genuinely strong subtest score.

So if you see a 55 on Mechanical Comprehension, you are somewhat above average on that subtest. If you see a 65, you are well up in the distribution. A 45 is somewhat below average. Nobody "passes" or "fails" an individual subtest; each score is a position on a scale, and each service decides what positions its jobs require.

### The AFQT — a percentile from 1 to 99

Your AFQT score is reported differently: as a **percentile between 1 and 99**. A percentile of 65 means you scored as well as or better than about 65% of the reference group. It is not a percentage of questions answered correctly, and there is no such thing as an AFQT of 100.

Because it is a percentile, the gaps are not evenly spaced in effort. Moving from 30 to 40 is a smaller lift than moving from 70 to 80, because scores bunch up in the middle of the distribution — most people are near the middle, so a few more correct answers moves you past a lot of people there, and far fewer people out at the top. If your AFQT is currently in the middle, focused study can move it more than you expect. If it is already high, each additional point costs more.

\newpage

## 1.5 The 1997 reference group — who you are actually being compared to

Here is the part almost no study guide mentions, and it changes how you should read your own score.

An AFQT percentile is meaningless without a reference group — "better than 65% of *whom*?" The answer is fixed and specific: **a sample of 18-to-23-year-olds who took the ASVAB as part of a national norming study conducted in 1997.**

Read that again. You are **not** being ranked against the other applicants who tested this week, or this year. You are not competing with the person sitting next to you at MEPS. Your percentile is your position against a nationally representative sample of young Americans measured in 1997 — a fixed yardstick that does not move.

Three consequences worth understanding:

1. **Your score doesn't depend on who else showed up.** A strong or weak testing cohort on your test date cannot push your percentile around. The comparison group was locked in decades ago. This is a feature, not a quirk: it means an AFQT of 62 means the same thing this year that it meant last year, and that services can set stable enlistment standards over time.
2. **It is a general-population yardstick, not an applicant yardstick.** The 1997 sample was drawn from American youth broadly — not just from people who wanted to enlist. That matters, because military applicants as a group are not a random slice of the population. So your percentile tells you where you stand among young Americans generally, which is a different and usually more flattering comparison than where you stand among people competing for the same job.
3. **It is a stable target you can prepare against.** Since the yardstick is fixed, the score you need is a fixed target, not a moving one. Practice moves you along a scale that isn't shifting underneath you.

None of this changes what you have to do — study the four AFQT subtests — but it should change how you read the number. It is a measurement against a standard, not a race against the room.

\newpage

## 1.6 Three ways to take it: computer, paper, and at home

### The CAT-ASVAB (computer adaptive)

Most enlistment applicants take the computer version, the **CAT-ASVAB**, at a Military Entrance Processing Station or a satellite site. It is *adaptive*: the items come from a pool that runs from very easy to very hard, and after each answer the computer selects the next item to match its current estimate of your ability. Answer correctly and the next item tends to be harder. Miss, and the next item tends to be easier. Because each item is chosen to be maximally informative about *you*, the test reaches a precise score in far fewer questions than a fixed paper form needs.

That efficiency is why the CAT is shorter. It is also why it takes away the ability to skip, review, or change an answer — more on that in a moment.

Here are the scored question counts and per-subtest time limits:

| Subtest | Questions | Time limit |
|---|---|---|
| General Science (GS) | 15 | 12 minutes |
| Arithmetic Reasoning (AR) | 15 | 55 minutes |
| Word Knowledge (WK) | 15 | 9 minutes |
| Paragraph Comprehension (PC) | 10 | 27 minutes |
| Mathematics Knowledge (MK) | 15 | 31 minutes |
| Electronics Information (EI) | 15 | 10 minutes |
| Auto Information (AI) | 10 | 7 minutes |
| Shop Information (SI) | 10 | 6 minutes |
| Mechanical Comprehension (MC) | 15 | 22 minutes |
| Assembling Objects (AO) | 15 | 18 minutes |
| **Total** | **135** | **197 minutes** |

**Now the part you must not misread.** That 197-minute total is the **sum of the individual time limits** — the maximum you could theoretically use if you ran every single subtest down to its last second. It is not how long the test takes. The official program states that almost all examinees finish each subtest before its time expires: **most examinees finish in about one and a half to two hours.** Plan on roughly that long in the chair, not three and a quarter hours.

One caveat on timing: the computer version may also insert unscored **tryout items** — questions being evaluated for future use — with extra time allotted for them. Tryout items do not count toward your score, you cannot reliably identify them, and whether you get any varies by examinee. All they mean for you is that your actual sitting time can run longer than the table above. Treat the numbers in that table as the scored baseline, and don't read anything into a subtest that feels longer than expected.

### The P&P-ASVAB (paper and pencil)

The paper version gives every examinee the **identical, fixed set of questions** at the same pace. It is longer, because a fixed form needs more questions to measure you as precisely as an adaptive one does with fewer.

There are **nine scored subtests on paper**, and one structural difference from the computer version: **Auto Information and Shop Information are administered as a single combined subtest, labelled AS.** They are separate subtests on the computer version but combined on paper — and either way, a combined AS score is what gets reported. **Assembling Objects is still administered on paper as its own subtest.** It is not merged with anything and it is not dropped, whatever you may have read elsewhere.

| Subtest | Questions | Time limit |
|---|---|---|
| General Science (GS) | 25 | 11 minutes |
| Arithmetic Reasoning (AR) | 30 | 36 minutes |
| Word Knowledge (WK) | 35 | 11 minutes |
| Paragraph Comprehension (PC) | 15 | 13 minutes |
| Mathematics Knowledge (MK) | 25 | 24 minutes |
| Electronics Information (EI) | 20 | 9 minutes |
| Auto and Shop Information (AS) | 25 | 11 minutes |
| Mechanical Comprehension (MC) | 25 | 19 minutes |
| Assembling Objects (AO) | 25 | 15 minutes |
| **Total** | **225** | **149 minutes** |

Add the administrative time — check-in, instructions, answer-sheet paperwork between subtests — and the paper session realistically runs **about three to four hours**.

Notice the pacing difference. On paper you get 35 Word Knowledge questions in 11 minutes: under 19 seconds each. On the computer you get 15 in 9 minutes: 36 seconds each. The paper version is a faster, shallower race per question; the computer version gives you more thinking time per item but fewer chances to recover from a bad one.

The other paper difference matters strategically: **within a subtest you may review and change your answers.** You may not go back to a subtest you have already finished, and you may not work ahead into the next one before you are told to. So the familiar high-school approach — pass through, mark the hard ones, come back — is available on paper, within one subtest's block of time. It is not available on the computer at all.

### The PiCAT (unproctored, at home)

The **PiCAT** is an unproctored version of the computer test that you take at home, on your own device, using an access code issued by a recruiter.

What is different about it:

- **No per-subtest time limits.** You are not racing a clock on each block.
- **Expect roughly two to three hours overall**, and it must be completed within 48 hours of starting. The access code expires 30 days after it is issued.
- **One shot.** It is a one-time-use test, available only to first-time test-takers. There is no retaking the PiCAT to improve a PiCAT score.
- **It is validated afterwards.** Because nobody proctored it, a PiCAT score is not final until you sit a short, proctored **Verification Test** — often called the Vtest — of roughly 25 to 30 minutes. The Verification Test is not scored itself; it confirms that your PiCAT results genuinely reflect your own ability.

If the Verification Test confirms your PiCAT, your PiCAT scores stand and you are done testing. If it doesn't confirm them, you take the full ASVAB in a proctored setting. That is the whole bargain: the PiCAT trades a proctor for a verification step. Take it seriously and take it honestly — a PiCAT score you can't verify buys you nothing but a longer road.

\newpage

## 1.7 The test adapts. Your strategy should too.

Everything you were ever taught about taking a multiple-choice test assumes you can move around inside it. Skim the section first. Answer the easy ones. Flag the hard ones and come back. Save the last five minutes to review. If you have taken a college-entrance test or a classroom final, that advice is burned into you.

**On the CAT-ASVAB, all of it is wrong. Not merely useless — actively harmful.**

Here is why. On the computer version you **cannot skip an item, cannot return to an earlier item, and cannot change an answer once it is submitted.** There is no flag-and-revisit. There is no final review pass. The item on your screen is the only item you will ever be able to answer, and when you commit, it is closed forever.

That single constraint invalidates the entire skip-and-return method. Worse, it punishes the habits underneath it. A test-taker trained to skim and skip will sit on the first hard item waiting for permission to move on, and there is no such permission — the clock just runs. Another will fire off a fast, low-effort answer on a hard early item, planning to "come back to it," and no such chance ever comes.

And there is a second effect stacked on top. The adaptive engine is **estimating your ability as you go**, and it uses that running estimate to choose your next item. Early answers carry disproportionate weight in that estimate, simply because they arrive when the estimate is least settled and there is the least other evidence about you. Later answers adjust an estimate that is already largely formed. That means **the front of each subtest is where careless answers do the most damage.** Skimming and skipping does its damage precisely where the test can least afford it.

So here is what to do instead. Six rules.

**Rule 1 — Commit to every item, one at a time.** Treat each screen as the whole test, because for your purposes it is. Read it, work it, choose, and submit. Then let it go completely — you cannot revisit it, so thinking about it while the next item is in front of you costs you the next item too. This is the single hardest habit to build and the one that pays the most.

**Rule 2 — Budget time per item, not per section.** With no ability to redistribute time by skipping ahead, the section clock is not a resource you manage — it is just the sum of your item decisions. So know your per-item budget going in, from the CAT table above:

| Subtest | Time budget per item |
|---|---|
| Arithmetic Reasoning | about 3 minutes 40 seconds |
| Mathematics Knowledge | about 2 minutes |
| Paragraph Comprehension | about 2 minutes 40 seconds |
| Mechanical Comprehension | about 1 minute 30 seconds |
| Assembling Objects | about 1 minute 10 seconds |
| General Science | about 48 seconds |
| Auto Information | about 42 seconds |
| Word Knowledge, Shop Information | about 36 seconds |
| Electronics Information | about 40 seconds |

Those are averages, not allowances — the point is calibration. Notice how generous Arithmetic Reasoning is: nearly four minutes per word problem. Applicants routinely rush AR out of habit and lose points on questions they had ample time to get right. Notice too how tight Word Knowledge is: about half a minute per word. If a word's meaning isn't coming to you in 30 seconds, it is not going to arrive in 90 — eliminate what you can and commit.

**Rule 3 — Spend your extra care at the front of each subtest.** Since the early items shape the ability estimate that drives everything after them, deliberately slow down for roughly the first third of each subtest, and pick that time back up later. On Arithmetic Reasoning, that might mean four and a half minutes on the first five items and three on the last five. Careful early, brisk late — not the other way around, which is what nerves push you toward.

**Rule 4 — Never let the clock run out with items unanswered.** You cannot come back, so an item you never reach is simply gone. Keep a rough sense of position — items remaining versus time remaining — at the midpoint of each subtest, and if you are behind, tighten immediately rather than in the last two minutes. When time is short, elimination gets you to a decision faster than solving does. A reasoned choice from two remaining options is a real outcome. An item you never saw is not.

**Rule 5 — Set a hard stop per item and honor it.** Decide in advance what your ceiling is — say, double your per-item budget — and when you hit it, eliminate what you can and submit. On an adaptive test, a long stall does double damage: you lose the item *and* the items at the end you no longer have time to reach. The most expensive thing on this test is not a wrong answer. It is a five-minute wrong answer.

**Rule 6 — Stop reading the difficulty.** This is the trap unique to adaptive tests. Because the software raises difficulty after a correct answer, applicants try to reverse-engineer their performance from how hard the questions feel — "that one was easy, I must be tanking." Do not do this. You cannot judge item difficulty reliably from the inside; difficulty is a property of the item pool, not of your impression; the estimate moves in both directions all the way through; and if the algorithm is working, the test should feel *challenging throughout* — that is what a well-targeted adaptive test feels like for everyone, at every ability level. Every second spent auditing your own performance is a second stolen from the item on screen. A test that feels hard is a test that is doing its job.

### If you are taking the paper version

Everything above about pacing still applies, but two rules change.

**Skip-and-return comes back — inside a single subtest only.** On paper you may review and change answers within the subtest you are currently working. So the classic method is available: work straight through, mark anything that stalls you, and return to the marked items with whatever time is left in that block. What you cannot do is revisit a subtest that is finished, or start the next one early. Time does not carry over. Leftover minutes in Word Knowledge do not help you in Paragraph Comprehension.

**Pace changes completely.** Paper gives you more questions in less time: 35 Word Knowledge items in 11 minutes, 25 General Science items in 11 minutes. That is a sprint. Your first pass through a paper subtest should be fast and decisive, banking the questions you know so that the marked ones get the remaining time. And because paper answer sheets are bubbled by hand, add one habit the computer makes unnecessary: **check every few items that your answer number matches the question number.** A one-row slip on a bubble sheet can wreck a subtest you actually knew.

\newpage

## 1.8 What this means for how you use the rest of this book

Three things follow directly from this chapter.

**First, study in priority order.** AR, MK, PC, and WK decide eligibility. They get the most pages in this book and they should get the most hours of your time. The technical subtests decide job options — real stakes, but second in line unless a specific job you want depends on one of them.

**Second, practice the way you will test.** When you work the practice sets in Parts 3 and 4, use the per-item budgets from Rule 2, and — this is the part people skip — **answer each item and move on without changing it.** Do not flip back. Do not revise. Training yourself to commit under a clock is a skill in its own right, and it is one you cannot rehearse on test day. If you are taking the paper version, practice the opposite pattern deliberately: a fast first pass, then a marked-item sweep.

**Third, use the diagnostic honestly.** The sixty-item diagnostic in Part 2 exists to tell you where you actually stand, subtest by subtest, and it only works if you take it timed, once, without checking answers as you go. A diagnostic you cheat is a study plan built on a lie about yourself.

Next up: the diagnostic. Take it before you read anything else.
