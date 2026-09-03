<!-- drafting-notes
Ch 2 "The Evaluation Mindset" for CodePass Book 2 (ICC Fire Inspector II, 2024 edition).
No practice questions — this chapter teaches the reasoning habit itself before any
domain/MCQ content begins (that starts at Chapter 3 per the book's architecture). No
IFC/IBC/IFSTA text reproduced anywhere; the worked walkthrough discusses HOW to reason
about a discrepancy, never states a real code coverage-area or spacing limit as fact, and
teaches the outline of what to verify, not the verified number itself.

Worked walkthrough draws its building and its plan-vs-installed discrepancy directly from
manuscript/19-practice-building-file.md's VALUES-INDEX, per the task-5 brief and
AUTHORING-CONTEXT.md instruction ("draw the walkthrough's building from the practice
building file"): B-01 Halloway Auditorium and Civic Theatre (Index A: A-1, Type II-B, 2
storeys, 46 ft, 24,600 sq ft, occupant load 1,477) and its first Index D discrepancy row
("14 stage heads at 9 ft on centre planned; 11 heads at 11 ft 6 in found" — Count and
spacing). All figures used below (head counts, spacing, occupant totals) are quoted
exactly from that file's own tables — none invented here, none altered. No [VERIFY] tag on
any Practice Building File value, per CONVENTIONS.md's [VERIFY] discipline (tags apply
only to real exam/code claims, never to invented dataset values). The one real-code-location
claim in this chapter (2024 IFC Chapter 9 covering fire protection systems) carries
[VERIFY] per that same discipline.

Sub-topic anchor: this walkthrough exercises 0213 Installation (plan-vs-installed
comparison, the flagship Level-II skill) and touches 0203 Equipment and System Readiness.
No stems, no answer key — this chapter is pure prose per the task-5 brief ("These chapters
contain NO practice items"). Comment stripped at build.
-->

\newpage

# Chapter 2 · The Evaluation Mindset

Fire Inspector I trained you to find things. Given a described building or a stated question, you learned to name the occupancy, locate the governing section, and cite it correctly. That skill does not disappear here — you still need it on every single question in this book — but by itself it no longer finishes the job. Fire Inspector II hands you a requirement you can already find and asks a harder question about it: **does what's actually standing in this building satisfy it?** This chapter builds that second habit before Chapter 3 asks you to apply it to a single domain topic.

## 2.1 Two different questions that sound like one question

"What does the code require here?" and "does this installation meet it?" feel like a single question when you read them quickly, and treating them as one is exactly the shortcut this exam is built to catch. They are separable, and separating them on purpose is the whole discipline.

The first question has one answer, and that answer sits in a document — the 2024 IFC, the 2024 IBC, or IFSTA's manual, depending on what you're asking about. You resolve it by navigation: pick the right document, find the right chapter, read the requirement. Nothing about the specific building in front of you changes what the requirement says.

The second question has no answer until you go look at the building. It is not a lookup at all — it is a comparison between two things you have to gather separately: the requirement itself, and the condition as it actually exists, whether that's a field observation, a witnessed test result, or an as-built drawing set. A candidate who answers the second question by re-reading the first one more carefully is going to miss every scenario this exam is built around, because rereading the requirement never tells you what got installed.

Train yourself to ask both questions explicitly, in order, every time a scenario hands you a described condition:

1. What does the applicable provision actually call for, independent of this specific building?
2. What does the described condition actually show, independent of what was supposed to happen?

Only once you have honest answers to both do you have anything to compare.

## 2.2 Reading a scenario for the defect

A Fire Inspector II scenario almost always contains more information than the question needs, and it almost always contains the defect somewhere other than where the scenario draws your eye first. Four habits keep you from missing it.

**Separate the two data sets before you compare them.** A scenario describing an inspection typically hands you a planned or required condition and a found condition in the same paragraph, sometimes even the same sentence. Pull them apart deliberately — write down or mentally flag "required: X" and "found: Y" as two separate lines — before you decide whether they match. Reading them together, in the order the scenario presents them, is exactly how a small but real gap slides past unnoticed.

**Distinguish a real defect from an irrelevant detail.** Not every number in a scenario matters to the question being asked. A scenario might describe a device count, a spacing figure, a rating, and a witnessed test result all in the same paragraph, when only one of them is the actual defect the question is testing. Ask what the question is actually asking you to conclude, then work backward to which described detail bears on that conclusion.

**Notice when "close" isn't "compliant."** A found condition that's near the required condition — slightly wider spacing, a few seconds slower than a witnessed benchmark, one device short of the planned count — reads as fine to an eye moving fast. Evaluation-level questions are built specifically to test whether you'll wave through a small gap instead of naming it. Treat every described difference between required and found as a defect worth stating, and let your conclusion — not your first impression — decide whether it's material.

**Watch for a defect the scenario never states directly.** Some of the harder items describe a found condition without stating the requirement at all, expecting you to know or locate it, or describe a requirement without stating whether it was met, expecting you to recognize that the scenario is deliberately silent on the one fact you'd need to answer the identification version of the question — and that the silence itself is the tell that you're being asked to evaluate what evidence would resolve it, not to guess.

## 2.3 A full walkthrough: Halloway Auditorium's stage-tower sprinklers

This section works one scenario start to finish, the way you'd want to reason through it on exam day. The building is the Halloway Auditorium and Civic Theatre from this book's Practice Building File — an assembly occupancy (A-1), Type II-B construction, two storeys above grade, 46 feet to the roof deck, 24,600 square feet gross, with a total calculated occupant load of 1,477.

**The field observation.** During a routine fire-protection inspection, you're in the stage tower counting sprinkler heads and checking their layout against the approved fire-protection submittal on file for the building. The approved plan calls for 14 heads across the stage tower, laid out on 9-foot centers. Walking the space, you count 11 heads, and a tape measurement puts the actual spacing at 11 feet 6 inches on center.

**Step one — state the requirement, separate from the building.** Before touching the discrepancy, be clear about what you're actually holding: an *approved submittal* — a plan that was reviewed and accepted for this specific building — not a bare code requirement pulled from a table. The approved plan is your baseline here, not a general spacing rule you're recalling from memory. That distinction matters, because the next step is a documentary comparison, not a code lookup.

**Step two — state the found condition, separate from what was supposed to happen.** Set the plan aside for a moment and write down only what the tape and the head count actually show: 11 heads, 11 feet 6 inches on center. Resist the pull to describe this as "roughly what was planned" — describe it exactly, in its own terms, before you let the comparison begin.

**Step three — compare, and name every gap precisely.** Laid side by side: three fewer heads than approved (11 against a planned 14), and spacing that's 2 feet 6 inches wider than approved (11 feet 6 inches against a planned 9 feet). Both are real, specific, measurable gaps — not one soft impression of "close to the plan."

**Step four — decide what the gap actually means.** This is the step Fire Inspector I never asked of you, and it's the one this whole chapter exists to build. Fewer heads at wider spacing means less overlapping coverage across the same stage-tower area — whether that's an acceptable trade-off or an active deficiency turns on whether the as-installed spacing still falls inside whatever maximum coverage area applies to that space's hazard classification under the installation standard the approved plan was designed to. You do not need to already have that maximum memorized to reason correctly here — the applicable standard for fire-protection-system design and installation is addressed within 2024 IFC Chapter 9 [VERIFY], and part of the inspector's job is knowing that a spacing change of this size is exactly the kind of deviation that has to be checked against that limit before anyone signs off, not assuming three fewer heads spread wider is a minor field adjustment.

**Step five — reach a defensible conclusion.** Given a real, measured deviation from an approved fire-protection layout — one that changes both device count and spacing rather than either alone — the correct inspection conclusion is that the installation cannot be accepted as built without verification: either the reduced head count and wider spacing are confirmed to still satisfy the coverage requirement for the space's classification, supported by documentation from the design professional of record, or the sprinkler contractor corrects the installation to match the approved layout. What the conclusion is *not* is a judgment call the inspector makes alone by eyeballing whether 11 feet 6 inches "seems close enough" to 9 feet — that's the identification-level shortcut this chapter opened by warning against, and it's exactly the wrong move on a scenario built to test whether you'll take it.

Notice what carried the walkthrough from observation to conclusion: not a memorized number, but the discipline of separating required from found, naming every gap precisely instead of softening it, and routing the open question — does this specific spacing still satisfy the applicable coverage limit — to the evidence that actually resolves it, rather than resolving it by feel. That is the evaluation mindset in full, and it is the lens every chapter from here forward asks you to bring to a described building.

## 2.4 Before you move on

Three questions to run against any scenario in this book, and against any scenario you meet in the field:

- Have I stated the required condition and the found condition as two separate, specific facts — not one blended impression?
- Have I named every real gap between them precisely, instead of rounding a small deviation down to "close enough"?
- Have I identified what evidence — a standard's coverage limit, a design professional's confirmation, a corrected installation — would actually resolve the open question, rather than resolving it by judgment alone?

Carry those three questions into Chapter 3. Every domain chapter that follows assumes you're already running them.

\newpage
