<!-- drafting-notes
Ch 20: WeldPass Sample Specification, Rev. A — the book's ORIGINAL, fictitious acceptance-criteria
reference. This is a REFERENCE section: no drill, no MCQs, no answer key.

COPYRIGHT: every number on this page is invented for this book. Nothing here is copied or
paraphrased from AWS D1.1, A2.4, A3.0, ASME, API 1104, or the AWS Book of Specifications (BOS).
The two load classes ("Class 1" and "Class 2") are invented names created for this book — they do
not correspond to any real code's structural categories. The disclaimer required by the task brief
appears in the opening section (1.0) in-text, not just in this comment.

[VERIFY] tags in this chapter mark ONLY pedagogical-plausibility checks — i.e., "is this a sensible
number to teach with," not "does this match a real code" (it must not match a real code). No
[VERIFY] tag in this file refers to an unconfirmed real-world fact.

This file is the SOURCE OF TRUTH for every acceptance value cited in Ch 4, Ch 5, Ch 7 (scenarios),
and Ch 21-23 (simulated exams). Downstream chapters must cite the VALUES-INDEX at the end of this
file verbatim. Where Ch 4/5 worked examples already used illustrative numbers under [VERIFY], this
chapter's Class 1 column supplies the canonical value those chapters were gesturing toward; later
revisions of Ch 4/5 should reconcile to this table if inconsistencies are found during SME review.

Comment stripped at build.
-->

\newpage

# Chapter 20 · WeldPass Sample Specification, Rev. A

## 20.0 What This Chapter Is — and Is Not

The WeldPass Sample Specification (Rev. A) is a teaching document created for this book. It is
**not a real welding code**, not AWS D1.1, not API 1104, not ASME, and not the specification you
will be handed at the actual CWI Part B exam (the AWS Book of Specifications, or "BOS"). No text,
clause, table, or acceptance value on this page is copied or paraphrased from any real standard.
Every number below was invented for WeldPass and rounded to values that are easy to teach and easy
to remember.

Use this chapter the way you would use the real BOS at the exam: as a lookup document. Chapter 5
taught you the *method* — scope, definitions, acceptance table, figures, and the five-step lookup
routine. This chapter is the *specimen* you practice that method on. Every worked example in
Chapter 4, every specimen scenario in Chapter 7, and every simulated exam in Chapters 21-23 pulls
its accept/reject numbers from this chapter and only this chapter.

**The rule for the real exam:** practice the method here, then apply that same method to whatever
specification is actually supplied on exam day. Do not memorize these numbers as if they were
universal welding limits — they are not. They exist only to give you a consistent, original
document to drill against.

---

## 20.1 Scope

The WeldPass Sample Specification (Rev. A) covers acceptance criteria for complete-joint-
penetration groove welds and fillet welds in carbon-steel plate, for the two invented load
classes defined in Section 20.2. It applies to the visual and dimensional inspection methods
taught in this book (Chapters 2-4): gauges, straight edges, and direct measurement. It does not
address radiographic or ultrasonic acceptance criteria — those are outside this book's scope.

## 20.2 Load Classes (Invented Categories — Read This Before Any Table)

This sample specification sorts every acceptance limit into one of two invented load classes.
These names and their limits exist only in this book — they are not a real code's structural
categories, and you will not see the terms "Class 1" or "Class 2" used this way on the actual
exam.

| Class | Definition (as used in this book only) |
|-------|------------------------------------------|
| **Class 1** | The stricter class. Used for welds this sample specification treats as carrying repeated or cyclic loading, or as primary load path members. |
| **Class 2** | The more permissive class. Used for welds this sample specification treats as carrying steady (static) loading only, or as secondary/non-primary members. |

**How to pick a column:** a scenario or exam question will state the load class directly (for
example, "this joint is Class 1"). If a question does not state the class, default to Class 1
(the stricter column) and note that assumption on the report, mirroring the general column-
selection caution taught in Chapter 5.3.

**memory hook.** **Class 1 = tighter. Class 2 = looser. When in doubt, tighten.**

---

## 20.3 Groove Weld Reinforcement (Face and Root)

**Face reinforcement** is the height the weld face rises above the adjacent base metal surface
(Chapter 4.2). **Root reinforcement** is the height the root bead rises above the base metal
surface on the root side of a full-penetration groove weld.

| Discontinuity | Class 1 limit | Class 2 limit |
|----------------|---------------|----------------|
| Face reinforcement — maximum | 3/16 in (0.188 in) | 1/4 in (0.250 in) |
| Face reinforcement — minimum | 0 in (flush or higher) | 0 in (flush or higher) |
| Root reinforcement — maximum | 1/8 in (0.125 in) | 3/16 in (0.188 in) |
| Root reinforcement — minimum | 0 in (flush or higher) | 0 in (flush or higher) |

[VERIFY pedagogical plausibility: face limit tighter than root limit is intentional in this
invented spec, to give scenario writers a clear "read the right row" trap between the two.]

**how to read this table.** Face and root reinforcement are measured with the bridge cam gauge
(Chapter 4, Section 4.2) and compared independently — a specimen can pass face reinforcement and
fail root reinforcement, or the reverse. Always confirm which surface you measured before reading
the row.

---

## 20.4 Fillet Weld Size, Convexity, and Undersize Tolerance

**Fillet leg size** is the sizing dimension called out on the drawing (Chapter 4.1). **Convexity**
is how far the weld face rises above the straight line drawn toe-to-toe. This sample specification
also defines an **undersize tolerance**: a fillet may read slightly under the specified leg size
over a limited length of the weld without being rejected outright, provided the shortfall and its
length both stay within the stated limits.

| Discontinuity | Class 1 limit | Class 2 limit |
|----------------|---------------|----------------|
| Fillet leg size — minimum | Not less than specified leg size | Not less than specified leg size |
| Undersize tolerance — max shortfall below specified leg | 1/16 in (0.063 in) | 3/32 in (0.094 in) |
| Undersize tolerance — max allowed length of undersize, per 12 in of weld | 2 in | 3 in |
| Fillet convexity — maximum | 3/16 in (0.188 in) | 1/4 in (0.250 in) |
| Fillet concavity — maximum depth below toe-to-toe line | 1/16 in (0.063 in) | 3/32 in (0.094 in) |

**how to read this table.** An undersized fillet is not an automatic reject in this sample
specification. Two conditions both have to be met to accept an undersized reading: the shortfall
itself must not exceed the tolerance, AND the total length of undersized weld in any 12 in stretch
must not exceed the stated length limit. If either condition is exceeded, reject.

**worked check (invented numbers):** A Class 1 fillet specified at 5/16 in reads 1/4 in over a
1-1/2 in stretch. Shortfall = 5/16 - 1/4 = 1/16 in (at the 1/16 in Class 1 tolerance limit, so
still acceptable on shortfall). Length = 1-1/2 in (under the 2 in Class 1 length limit). **Both
conditions are met: accept.**

---

## 20.5 Undercut

Undercut is the groove melted into the base metal at the weld toe (Chapter 4). This sample
specification distinguishes a **visual threshold** (any undercut an inspector can see should be
gauged to confirm) from the **measured limit** that actually governs the accept/reject call —
visible undercut is not automatically a reject; it must be measured and compared to the table
below.

| Discontinuity | Class 1 limit | Class 2 limit |
|----------------|---------------|----------------|
| Undercut depth — visual screening threshold (gauge if visible at or beyond this) | 1/64 in (0.016 in) | 1/32 in (0.031 in) |
| Undercut depth — measured maximum (governs accept/reject) | 1/32 in (0.031 in) | 1/16 in (0.063 in) |
| Undercut — single run length, maximum | 1 in | 1-1/2 in |
| Undercut — accumulated length, maximum per 12 in of weld | 2 in | 3 in |

**how to read this table.** The visual screening threshold is a practical trigger, not a limit —
if an inspector can see a groove at the toe, gauge it. Compare the gauged depth against the
measured-maximum row to decide accept/reject. Depth and length are two independent criteria: a
shallow-but-long undercut can still be rejected on accumulated length even if it passes on depth,
and a deep-but-short undercut can be rejected on depth even if it passes on length.

[VERIFY pedagogical plausibility: visual screening threshold set at half the measured maximum, to
keep the visual/measured distinction easy to teach without making it a trivial ratio.]

---

## 20.6 Porosity

Porosity is measured two ways in this sample specification: the size of any single pore, and the
combined (accumulated) extent of all porosity indications within a defined length of weld.

| Discontinuity | Class 1 limit | Class 2 limit |
|----------------|---------------|----------------|
| Surface porosity — max individual pore diameter | 1/8 in (0.125 in) | 3/16 in (0.188 in) |
| Surface porosity — max number of pores in any single 1 in length | 3 | 4 |
| Surface porosity — max accumulated extent per 12 in of weld | 1 in | 1-1/2 in |

**how to read this table.** Three separate checks apply to porosity, and a specimen must pass all
three: (1) no single pore may exceed the individual-diameter limit; (2) no 1 in stretch of weld
may contain more than the stated pore count; (3) the sum of all porosity cluster extents in any
12 in zone may not exceed the accumulated-extent limit. Failing any one of the three is a reject.

**worked check (invented numbers):** A Class 1 groove weld has three pore clusters in the same
12 in zone measuring 1/2 in, 3/8 in, and 7/16 in (largest single pore within each cluster stays
under 1/8 in). Accumulated extent = 1/2 + 3/8 + 7/16 = 8/16 + 6/16 + 7/16 = 21/16 in = 1-5/16 in.
Class 1 accumulated limit = 1 in. 1-5/16 in > 1 in. **Reject — accumulated extent exceeds the
Class 1 limit even though no single pore or single 1 in stretch failed its own check.**

---

## 20.7 Misalignment (Hi-Lo)

Hi-lo is the step between the inner (root-side) surfaces of two members joined at a butt joint
(Chapter 4).

| Discontinuity | Class 1 limit | Class 2 limit |
|----------------|---------------|----------------|
| Hi-lo — maximum, plate under 3/4 in thick | 1/16 in (0.063 in) | 3/32 in (0.094 in) |
| Hi-lo — maximum, plate 3/4 in thick and over | 3/32 in (0.094 in) | 1/8 in (0.125 in) |

**how to read this table.** This sample specification splits the hi-lo limit by base-metal
thickness as well as by load class — confirm both the thickness row and the load-class column
before reading the limit, exactly as Chapter 5.3 teaches for multi-column tables.

---

## 20.8 Cracks

| Discontinuity | Class 1 limit | Class 2 limit |
|----------------|---------------|----------------|
| Cracks — any location, any size, any orientation | Not permitted. Any crack is reject. | Not permitted. Any crack is reject. |

**how to read this table.** This is the one row in this sample specification with no load-class
distinction and no measured tolerance. Any confirmed crack, regardless of length, depth, or
location on the specimen, is an automatic reject under both classes. There is no undersize
tolerance, no accumulated-length allowance, and no visual-vs-measured distinction for cracks —
detection alone governs the call.

**memory hook.** **Every other discontinuity in this chapter has a number. Cracks do not need
one — any crack, reject.**

---

## 20.9 Incomplete Fusion, Incomplete Joint Penetration, Overlap, and Underfill

This sample specification treats these four discontinuities the same way it treats cracks: as
reject-on-detection conditions, with one stated exception for shallow underfill.

| Discontinuity | Class 1 rule | Class 2 rule |
|----------------|--------------|----------------|
| Incomplete fusion — any location | Not permitted. Any confirmed indication is reject. | Not permitted. Any confirmed indication is reject. |
| Incomplete joint penetration (on joints designated complete-joint-penetration) | Not permitted. Any confirmed indication is reject. | Not permitted. Any confirmed indication is reject. |
| Overlap — any location | Not permitted. Any confirmed indication is reject. | Not permitted. Any confirmed indication is reject. |
| Underfill — maximum depth below adjacent base metal surface | 1/32 in (0.031 in) | 1/16 in (0.063 in) |
| Underfill — maximum allowed length of underfill, per 12 in of weld | 1 in | 2 in |

**how to read this table.** Incomplete fusion, incomplete joint penetration, and overlap are
treated as reject-on-detection in this sample specification — there is no depth or length
tolerance to weigh, unlike undercut or porosity. Underfill is the one exception in this section:
this sample specification allows a shallow, short underfill condition to pass, using the same
two-part depth-and-length test structure as the undersize fillet tolerance in Section 20.4. Both
the depth limit and the length limit must be met to accept an underfill reading; exceeding either
one is a reject.

[VERIFY pedagogical plausibility: underfill given a tolerance while incomplete fusion/overlap are
not, to teach the contrast between "cosmetic-adjacent" shortfall conditions and true fusion
defects — confirm this contrast reads clearly to a student on first pass.]

---

## 20.10 Quick-Reference Summary Table (Class 1 vs. Class 2, All Rows)

| Discontinuity | Class 1 | Class 2 |
|----------------|---------|---------|
| Face reinforcement, max | 3/16 in | 1/4 in |
| Root reinforcement, max | 1/8 in | 3/16 in |
| Fillet undersize shortfall, max | 1/16 in | 3/32 in |
| Fillet undersize length, max per 12 in | 2 in | 3 in |
| Fillet convexity, max | 3/16 in | 1/4 in |
| Fillet concavity, max | 1/16 in | 3/32 in |
| Undercut visual screening threshold | 1/64 in | 1/32 in |
| Undercut depth, max (governs) | 1/32 in | 1/16 in |
| Undercut single run length, max | 1 in | 1-1/2 in |
| Undercut accumulated length, max per 12 in | 2 in | 3 in |
| Porosity individual pore diameter, max | 1/8 in | 3/16 in |
| Porosity count per 1 in length, max | 3 | 4 |
| Porosity accumulated extent, max per 12 in | 1 in | 1-1/2 in |
| Hi-lo, plate under 3/4 in, max | 1/16 in | 3/32 in |
| Hi-lo, plate 3/4 in and over, max | 3/32 in | 1/8 in |
| Cracks | Reject any | Reject any |
| Incomplete fusion | Reject any | Reject any |
| Incomplete joint penetration | Reject any | Reject any |
| Overlap | Reject any | Reject any |
| Underfill depth, max | 1/32 in | 1/16 in |
| Underfill length, max per 12 in | 1 in | 2 in |

This summary table exists purely as a fast-lookup convenience for readers of this book. On the
actual exam, the supplied BOS will be organized differently — practice locating rows in the
detailed section tables above (20.3-20.9), not just this summary, so the *method* transfers.

\newpage

<!-- VALUES-INDEX
WeldPass Sample Specification, Rev. A — canonical acceptance values for downstream citation
(Ch 7 scenarios, Ch 21-23 exams). Cite these exact numbers; do not invent new ones elsewhere.

face_reinforcement_max_class1: 3/16 in (0.188 in)
face_reinforcement_max_class2: 1/4 in (0.250 in)
face_reinforcement_min_class1: 0 in (flush or higher)
face_reinforcement_min_class2: 0 in (flush or higher)
root_reinforcement_max_class1: 1/8 in (0.125 in)
root_reinforcement_max_class2: 3/16 in (0.188 in)
root_reinforcement_min_class1: 0 in (flush or higher)
root_reinforcement_min_class2: 0 in (flush or higher)
fillet_undersize_shortfall_max_class1: 1/16 in (0.063 in)
fillet_undersize_shortfall_max_class2: 3/32 in (0.094 in)
fillet_undersize_length_max_per_12in_class1: 2 in
fillet_undersize_length_max_per_12in_class2: 3 in
fillet_convexity_max_class1: 3/16 in (0.188 in)
fillet_convexity_max_class2: 1/4 in (0.250 in)
fillet_concavity_max_class1: 1/16 in (0.063 in)
fillet_concavity_max_class2: 3/32 in (0.094 in)
undercut_visual_threshold_class1: 1/64 in (0.016 in)
undercut_visual_threshold_class2: 1/32 in (0.031 in)
undercut_depth_max_class1: 1/32 in (0.031 in)
undercut_depth_max_class2: 1/16 in (0.063 in)
undercut_single_run_length_max_class1: 1 in
undercut_single_run_length_max_class2: 1-1/2 in
undercut_accumulated_length_max_per_12in_class1: 2 in
undercut_accumulated_length_max_per_12in_class2: 3 in
porosity_individual_pore_max_class1: 1/8 in (0.125 in)
porosity_individual_pore_max_class2: 3/16 in (0.188 in)
porosity_count_max_per_1in_class1: 3
porosity_count_max_per_1in_class2: 4
porosity_accumulated_extent_max_per_12in_class1: 1 in
porosity_accumulated_extent_max_per_12in_class2: 1-1/2 in
hilo_max_under_3_4in_plate_class1: 1/16 in (0.063 in)
hilo_max_under_3_4in_plate_class2: 3/32 in (0.094 in)
hilo_max_3_4in_and_over_plate_class1: 3/32 in (0.094 in)
hilo_max_3_4in_and_over_plate_class2: 1/8 in (0.125 in)
cracks_rule: any confirmed crack = reject, both classes, no tolerance
incomplete_fusion_rule: any confirmed indication = reject, both classes, no tolerance
incomplete_joint_penetration_rule: any confirmed indication = reject, both classes, no tolerance
overlap_rule: any confirmed indication = reject, both classes, no tolerance
underfill_depth_max_class1: 1/32 in (0.031 in)
underfill_depth_max_class2: 1/16 in (0.063 in)
underfill_length_max_per_12in_class1: 1 in
underfill_length_max_per_12in_class2: 2 in
load_class_default_when_unstated: Class 1 (stricter column)
-->
