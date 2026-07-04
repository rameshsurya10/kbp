<!-- drafting-notes
Ch 7: Specimen Judgment Scenarios — 80-item measure-then-judge bank, the core Part B skill.
All specimens, measured readings, and MCQ stems are ORIGINAL inventions for this book. Every
acceptance value cited traces to the WeldPass Sample Specification, Chapter 20 (VALUES-INDEX),
never to AWS D1.1 or the real Book of Specifications. No standard clause, table number, or
figure number from any real code is named or paraphrased anywhere in this chapter.
Structure: 8 Scenario Blocks of 10 items each (Q1-Q80 continuous), each block followed by its
own Answer key with worked measured-value-vs-limit reasoning and the accept/reject or
governing-limit call. Coverage spans reinforcement, fillet size/convexity/concavity, undercut,
porosity, hi-lo, cracks/IF/IJP/overlap (auto-reject), and underfill, across both load classes,
including borderline items at or just over the limit. No [VERIFY] tags expected in this chapter
since acceptance numbers are our own invented sample-spec values, not real-exam facts; the
short intro paragraphs about how Part B is scored carry the usual [VERIFY] tag inherited from
earlier chapters where applicable.
Answer-letter distribution across Q1-Q80, verified programmatically against the final answer
keys below: A=17 (21.25%), B=21 (26.25%), C=22 (27.5%), D=20 (25%). No letter exceeds ~40% of
the chapter (well under it); longest consecutive run of any single letter is 3, so there is no
clustering. All four letters are used as the correct answer across the full 80-item range.
Comment stripped at build.
-->

\newpage

# Chapter 7 · Specimen Judgment Scenarios

## 7.0 How to Use This Chapter

This chapter is the drill that matters most for your Part B score. Every item gives you a short
specimen description and one or more measured readings — numbers an inspector already gauged and
recorded. Your job is the same job the real exam asks of you: find the applicable limit in the
WeldPass Sample Specification (Chapter 20), compare the measured value to that limit, and make
the call. Some items ask for a straight accept/reject. Others ask which discontinuity or which
limit governs when more than one condition is in play.

Work each item cold before reading the answer key. When you check your answer, do not just read
the letter — read the worked reasoning. The reasoning line always follows the same shape:
**measured value, cited limit, comparison, call.** That shape is what you are training here, not
memorization of any one number.

Unless a stem states otherwise, assume **Class 1** (the stricter column) — this matches the
default rule taught in Chapter 5 and restated in Chapter 20.2. Every stem below either states its
load class explicitly or is written to be judged under the Class 1 default; the answer key names
which applies.

\newpage

## Scenario Block 1 — Reinforcement and Fillet Size

**Q1.** A Class 1 groove weld specimen is gauged for face reinforcement. The bridge cam gauge
reads 0.156 in (5/32 in) of buildup above the base metal surface. The WeldPass Sample
Specification caps Class 1 face reinforcement at 3/16 in (0.188 in). What is the call?
A. Reject — any measurable buildup above flush is disqualifying
B. Accept — 0.156 in is under the 0.188 in Class 1 maximum
C. Reject — the reading must be compared to the root reinforcement row, not the face row
D. Accept, but only if the weld is re-classified as Class 2 first

**Q2.** A Class 1 groove weld's root reinforcement gauges at exactly 0.125 in (1/8 in). What is
the correct call?
A. Reject — root reinforcement has no measured tolerance in this sample specification
B. Accept, with a note that the reading is unusually high for root reinforcement
C. Reject — 0.125 in is over an assumed 1/16 in root limit
D. Accept — 0.125 in equals the Class 1 root reinforcement maximum of 1/8 in exactly; a
   reading at the limit is within the limit, not over it

**Q3.** A Class 2 groove weld gauges face reinforcement at 0.240 in. The Class 2 face
reinforcement maximum is 1/4 in (0.250 in). What is the call?
A. Accept — 0.240 in is under the 0.250 in Class 2 maximum
B. Reject — 0.240 in exceeds the Class 1 maximum, and Class 1 always governs when in doubt
C. Reject — face reinforcement above 0.200 in is always disqualifying
D. Inconclusive — face reinforcement cannot be judged without also gauging root reinforcement

**Q4.** A groove weld specimen's face reinforcement gauges perfectly flush with the base metal —
0 in of buildup — and the stem does not state a load class. What is the call?
A. Reject — some positive reinforcement is always required for adequate weld strength
B. Reject — a flush face reading is invalid and must be re-gauged
C. Accept — the reinforcement minimum in this sample specification is 0 in (flush or higher)
   under both classes, so a flush reading meets the minimum
D. Accept, but only under Class 2, since Class 1 requires a visible crown

**Q5.** A fillet weld specified at 1/4 in leg size is checked with the multi-blade fillet gauge.
The 1/4 in blade seats flush at both toes with no gap and no rocking. What is the correct
measurement record?
A. "Leg = 1/4 in, undersize" — a flush blade fit always indicates marginal undersize
B. "Leg = 1/4 in" — the blade that seats flush without gapping or rocking defines the leg size
C. "Leg is indeterminate" — a flush fit requires confirmation with the next blade size up
D. "Leg = 1/4 in, oversize" — flush seating on the specified blade means the leg exceeds spec

**Q6.** A Class 1 fillet weld specified at 3/8 in leg reads 5/16 in over a 1-1/4 in stretch, and
that is the only undersize length recorded on the weld. Using the two-part undersize test from
Chapter 20.4, what is the call?
A. Reject on shortfall alone — 5/16 in is too far under 3/8 in to ever pass
B. Accept on length alone, without checking the shortfall amount
C. Reject — the shortfall exceeds the Class 1 tolerance, so the length figure does not matter
D. Shortfall = 3/8 - 5/16 = 1/16 in, at the Class 1 shortfall tolerance limit; length = 1-1/4 in,
   under the 2 in Class 1 length limit — both conditions met, **accept**

**Q7.** A Class 1 fillet weld specified at 5/16 in leg reads 3/16 in over a 1 in stretch. What is
the call?
A. Shortfall = 5/16 - 3/16 = 2/16 = 1/8 in, which exceeds the Class 1 shortfall tolerance of
   1/16 in — **reject on shortfall**, regardless of the length figure
B. Accept — the length of 1 in is well under the 2 in Class 1 length limit
C. Reject — the length of 1 in already exceeds the Class 1 length limit
D. Accept — any single undersize reading under 2 in is automatically acceptable

**Q8.** A Class 1 fillet weld's convexity gauges at 0.200 in. The Class 1 convexity maximum is
3/16 in (0.188 in). What is the call?
A. Accept — 0.200 in rounds down to approximately 3/16 in
B. Accept — convexity has no enforced maximum, only a minimum
C. Reject — 0.200 in exceeds the 0.188 in Class 1 convexity maximum
D. Reject — convexity readings above 0.150 in are always disqualifying

**Q9.** A Class 2 fillet weld's concavity gauges at a depth of 0.080 in below the toe-to-toe line.
The Class 2 concavity maximum depth is 3/32 in (0.094 in). What is the call?
A. Reject — 0.080 in is close enough to the limit to be treated as over
B. Accept, but only after re-measuring with a different gauge
C. Reject — concavity of any depth is a reject in both classes
D. Accept — 0.080 in is under the 0.094 in Class 2 concavity maximum

**Q10.** A groove weld's face reinforcement gauges at 0.190 in and the stem does not state a load
class. What is the correct call?
A. Accept, because 0.190 in would pass under Class 2
B. Reject outright with no class assumption needed
C. Accept under the Class 1 default without checking further
D. Default to Class 1 (the stricter column) per Chapter 20.2: the Class 1 face reinforcement
   maximum is 0.188 in, and 0.190 in exceeds it — **reject**

\newpage

### Answer key — Block 1

**Q1: B** — Measured 0.156 in vs. the Class 1 face reinforcement maximum of 3/16 in (0.188 in).
0.156 in < 0.188 in. Accept.

**Q2: D** — Measured 0.125 in vs. the Class 1 root reinforcement maximum of 1/8 in (0.125 in). A
reading exactly at a stated maximum meets that maximum; it is not "over." Accept.

**Q3: A** — Measured 0.240 in vs. the Class 2 face reinforcement maximum of 1/4 in (0.250 in).
0.240 in < 0.250 in. The stem states Class 2, so the Class 2 column governs, not Class 1. Accept.

**Q4: C** — The reinforcement minimum in Chapter 20.3 is 0 in (flush or higher) under both Class 1
and Class 2. A flush reading meets the stated minimum exactly. Accept.

**Q5: B** — Per the multi-blade fillet gauge method (Chapter 2/4), the blade that seats flush at
both toes without gapping or rocking is the recorded leg size. 1/4 in flush fit = leg is 1/4 in,
matching the specified size — no undersize condition exists here.

**Q6: D** — Shortfall = 3/8 - 5/16 = 6/16 - 5/16 = 1/16 in, exactly at the Class 1 shortfall
tolerance (1/16 in) — within tolerance. Length = 1-1/4 in, under the Class 1 length limit of 2 in.
Both parts of the two-part test pass. Accept.

**Q7: A** — Shortfall = 5/16 - 3/16 = 2/16 = 1/8 in. The Class 1 shortfall tolerance is 1/16 in.
1/8 in (2/16 in) exceeds 1/16 in, so the shortfall alone fails the test regardless of the 1 in
length reading (which itself would have passed against the 2 in length limit). Reject on
shortfall.

**Q8: C** — Measured 0.200 in vs. the Class 1 fillet convexity maximum of 3/16 in (0.188 in).
0.200 in > 0.188 in. Reject.

**Q9: D** — Measured 0.080 in vs. the Class 2 concavity maximum depth of 3/32 in (0.094 in).
0.080 in < 0.094 in. Accept.

**Q10: D** — No class is stated, so the Chapter 20.2 default rule applies: use Class 1, the
stricter column. Class 1 face reinforcement maximum = 3/16 in (0.188 in). Measured 0.190 in >
0.188 in. Reject.

\newpage

## Scenario Block 2 — Undercut

**Q11.** An inspector visually scans a Class 1 groove weld toe and sees a faint groove that looks
borderline. The Class 1 undercut visual screening threshold is 1/64 in (0.016 in). What is the
correct next step?
A. Reject immediately — anything visible at the toe is an automatic reject
B. Accept immediately — a faint, borderline-visible groove is below the threshold by definition
C. Gauge the depth and compare the gauged reading to the measured-maximum row — the visual
   threshold is a trigger to measure, not a limit to judge against
D. Ignore it — only volumetric indications require gauging

**Q12.** A Class 1 groove weld's undercut gauges at exactly 1/32 in (0.03125 in) deep over a
single run of 3/4 in. The Class 1 undercut depth maximum is 1/32 in and the Class 1 single-run
length maximum is 1 in. What is the call?
A. Depth 0.03125 in equals the 0.03125 in Class 1 depth maximum (within limit); length 3/4 in is
   under the 1 in Class 1 single-run maximum — both conditions met, **accept**
B. Reject — a depth reading exactly at the maximum is always treated as over
C. Reject — the length of 3/4 in already exceeds the single-run limit
D. Accept only if re-classified as Class 2

**Q13.** A Class 2 groove weld's undercut gauges at 1/16 in (0.0625 in) deep. The Class 2
undercut depth maximum is also 1/16 in. What is the call on depth alone?
A. Reject — 1/16 in is too deep for any class
B. Accept — the reading is well under the Class 2 maximum
C. Depth exactly equals the Class 2 maximum of 0.0625 in — within the stated limit — accept on
   depth (length must still be checked separately before a final call)
D. Reject — Class 2 depth limits do not apply to groove welds

**Q14.** A Class 1 weld shows three separate undercut runs in the same 12 in stretch, measuring
1/2 in, 3/4 in, and 1 in in length (each individually under the 1 in single-run limit and under
the depth maximum). The Class 1 accumulated-length maximum per 12 in is 2 in. What is the total
accumulated length, and what is the call?
A. Total = 1/2 + 3/4 + 1 = 2-1/4 in, which exceeds the 2 in Class 1 accumulated limit — reject
   on accumulated length even though every individual run passed its own single-run check
B. Total = 2 in exactly, which is within the accumulated limit — accept
C. Total is irrelevant because each run individually passed the single-run length check
D. Reject — three separate runs in one 12 in stretch is automatically disqualifying regardless
   of length

**Q15.** A Class 1 groove weld's undercut gauges at 1/16 in (0.0625 in) deep over a 1/2 in run.
The Class 1 undercut depth maximum is 1/32 in (0.03125 in). What is the call?
A. Accept — the run length of 1/2 in is well under the 1 in single-run limit
B. Reject on depth — 0.0625 in exceeds the Class 1 depth maximum of 0.03125 in; the short run
   length does not matter once depth alone fails
C. Reject, but only because the run length also fails
D. Accept, since undercut is only judged on accumulated length, not single-reading depth

**Q16.** A Class 2 groove weld shows undercut 1/32 in (0.03125 in) deep over a run of 1-1/2 in,
exactly at the Class 2 single-run length maximum of 1-1/2 in, with depth well under the Class 2
depth maximum of 1/16 in. What is the call?
A. Depth passes (0.03125 in < 0.0625 in) and length equals the limit exactly (1-1/2 in = 1-1/2 in,
   within the stated maximum) — accept
B. Reject — a length reading exactly at the maximum is treated as exceeding it
C. Reject on depth alone
D. Accept only if the accumulated-length figure is also provided

**Q17.** A Class 1 groove weld has undercut readings that individually pass depth and single-run
length, but sum to 2-1/8 in of accumulated length across a 12 in stretch. The Class 1 accumulated
maximum is 2 in. What governs the call?
A. The individual single-run passes override the accumulated total
B. The depth readings, since depth always governs over length
C. Accept, since 2-1/8 in rounds to approximately 2 in
D. The accumulated-length limit governs: 2-1/8 in > 2 in, so the specimen is rejected on
   accumulated length despite passing every individual single-run and depth check

**Q18.** An inspector measures undercut on a Class 2 weld at 1/32 in (0.03125 in) deep. The Class
2 visual screening threshold is 1/32 in and the Class 2 measured maximum is 1/16 in (0.0625 in).
Which limit governs the accept/reject call?
A. The visual screening threshold, because the reading exactly equals it
B. The measured maximum row — 0.03125 in < 0.0625 in, so the call is accept; the screening
   threshold is only a trigger to gauge, never the number compared for the final call
C. Both limits equally; the stricter of the two always governs
D. Neither — visual indications require a different gauge before any limit applies

**Q19.** A Class 1 groove weld shows undercut 1/64 in (0.015625 in) deep — right at the Class 1
visual screening threshold — over a run of 1/4 in. What is the correct call?
A. Reject — anything at or above the visual screening threshold is disqualifying by definition
B. Inconclusive until re-inspected by a second inspector
C. Accept — 0.015625 in is far under the Class 1 measured depth maximum of 0.03125 in; the
   screening threshold only tells the inspector to gauge, and the gauged depth passes
D. Reject, because the run length was not compared to the single-run limit first

**Q20.** A Class 1 groove weld shows two undercut runs in a 12 in stretch: 1 in and 7/8 in, each
individually within the 1 in single-run limit and within the depth maximum. What is the
accumulated length, and does it pass the Class 1 accumulated-length maximum of 2 in?
A. Total = 1 + 7/8 = 1-7/8 in, under the 2 in Class 1 accumulated limit — accept
B. Total = 1-7/8 in, which already exceeds the accumulated limit — reject
C. The two runs cannot be summed because they occur in different locations
D. Reject, because any weld with two separate undercut runs fails regardless of total length

\newpage

### Answer key — Block 2

**Q11: C** — The visual screening threshold (Chapter 20.5) is a trigger to gauge, not the number
judged against for accept/reject. Gauge the depth, then compare that gauged reading to the
measured-maximum row.

**Q12: A** — Depth 0.03125 in equals the Class 1 depth maximum (0.03125 in) — at the limit, within
it. Length 3/4 in < 1 in Class 1 single-run maximum. Both conditions pass. Accept.

**Q13: C** — Depth 0.0625 in equals the Class 2 depth maximum (0.0625 in) exactly — within the
stated limit. Depth alone accepts; length must still be checked as a separate, independent
condition before a final call.

**Q14: A** — Accumulated length = 1/2 + 3/4 + 1 = 2/4 + 3/4 + 4/4 = 9/4 in = 2-1/4 in. Class 1
accumulated maximum = 2 in. 2-1/4 in > 2 in. Reject on accumulated length, illustrating that
passing every individual single-run check does not guarantee passing the accumulated check.

**Q15: B** — Depth 0.0625 in vs. Class 1 depth maximum 0.03125 in. 0.0625 in > 0.03125 in — fails
on depth alone. Depth and length are independent checks; a short run length cannot rescue a
failed depth reading. Reject.

**Q16: A** — Depth 0.03125 in < Class 2 depth maximum 0.0625 in — passes. Length 1-1/2 in equals
the Class 2 single-run maximum of 1-1/2 in exactly — within the stated limit, not over it.
Accept.

**Q17: D** — Depth and single-run length are independent of the accumulated-length check.
Accumulated total 2-1/8 in exceeds the Class 1 accumulated maximum of 2 in. Reject on
accumulated length even though every other check passed.

**Q18: B** — The visual screening threshold only tells the inspector when to gauge; it is never
compared directly for the accept/reject call. The measured maximum (0.0625 in) is what governs:
0.03125 in < 0.0625 in. Accept.

**Q19: C** — 0.015625 in (1/64 in) sits at the visual screening threshold, which only prompts
gauging. The gauged depth of 0.015625 in is well under the Class 1 measured maximum of 0.03125 in.
Accept.

**Q20: A** — Accumulated length = 1 + 7/8 = 8/8 + 7/8 = 15/8 in = 1-7/8 in. Class 1 accumulated
maximum = 2 in. 1-7/8 in < 2 in. Accept.

\newpage

## Scenario Block 3 — Porosity

**Q21.** A Class 1 groove weld shows a single pore measuring 0.130 in in diameter. The Class 1
individual pore maximum is 1/8 in (0.125 in). What is the call on this pore alone?
A. Accept, since 0.130 in rounds to approximately 1/8 in
B. Accept — pore size is judged only against the accumulated-extent row, never individually
C. Reject, but only if two or more pores of this size are present
D. Reject — 0.130 in exceeds the 0.125 in Class 1 individual pore maximum

**Q22.** A Class 2 groove weld shows four pores within a single 1 in length of weld, each pore
individually under the size limit. The Class 2 maximum pore count per 1 in length is 4. What is
the call on count alone?
A. Reject — four pores in 1 in is always excessive regardless of the stated limit
B. Four pores equals the Class 2 maximum of 4 in a 1 in length exactly — within the stated
   limit — accept on count (accumulated extent must still be checked separately)
C. Accept only if the pores are evenly spaced
D. Reject, because Class 1 count limits should be applied for safety

**Q23.** A Class 1 groove weld shows a single 1 in length of weld containing 4 individually
compliant pores. The Class 1 maximum count per 1 in length is 3. What is the call?
A. 4 pores exceeds the Class 1 maximum of 3 pores per 1 in length — reject on count, regardless
   of individual pore size
B. Accept — each pore individually passed the size check
C. Accept, since 4 is close enough to 3
D. Inconclusive until the accumulated extent across 12 in is also measured

**Q24.** A Class 1 groove weld has two porosity clusters in the same 12 in zone measuring 3/8 in
and 1/2 in (all individual pores within each cluster comply with size and count limits). The
Class 1 accumulated extent maximum per 12 in is 1 in. What is the total, and what is the call?
A. Reject regardless of total, since any two clusters in one zone is disqualifying
B. Total = 7/8 in, which already exceeds the accumulated limit — reject
C. The two clusters cannot be added because they are in different locations
D. Total = 3/8 + 1/2 = 7/8 in, which is under the 1 in Class 1 accumulated maximum — accept

**Q25.** A Class 1 groove weld has three porosity clusters in a single 12 in zone measuring 1/2 in,
3/8 in, and 7/16 in. Individual pore sizes and per-1-in counts all comply. The Class 1 accumulated
extent maximum is 1 in. What is the total accumulated extent, and what is the call?
A. Total = 21/16 in ≈ 1.31 in, under the Class 2 1-1/2 in accumulated maximum — accept
B. Total = 21/16 in = 1-5/16 in, which exceeds the 1 in Class 1 accumulated maximum — reject on
   accumulated extent even though every individual pore and every 1 in count check passed
C. Total is not calculated; each cluster is judged independently
D. Accept, because none of the three individual clusters alone exceeds 1 in

**Q26.** A Class 2 groove weld shows a single pore at 0.180 in diameter. The Class 2 individual
pore maximum is 3/16 in (0.188 in). What is the call?
A. Reject — 0.180 in is close enough to 0.188 in to treat as over
B. Reject, because Class 1's 0.125 in limit should apply by default
C. Accept — 0.180 in is under the Class 2 individual pore maximum of 0.188 in
D. Accept only after a second confirming measurement

**Q27.** A Class 1 groove weld's porosity accumulated extent across a 12 in zone measures exactly
1 in, matching the Class 1 accumulated maximum precisely, with all individual pore sizes and
1 in-length counts within limits. What is the call?
A. 1 in equals the stated 1 in Class 1 accumulated maximum exactly — within the limit — accept
B. Reject — a reading exactly at an accumulated maximum is treated as exceeding it
C. Reject, because accumulated extent should always be rounded up
D. Inconclusive until a fourth check is performed

**Q28.** A Class 1 groove weld shows 3 pores within a single 1 in length, each individually
0.100 in in diameter. The Class 1 individual maximum is 0.125 in and the Class 1 count maximum
per 1 in is 3. What is the call on these two checks?
A. Reject — three pores of any size in one 1 in length is disqualifying
B. Reject on size only, since 0.100 in is close to the limit
C. Both checks pass: 0.100 in < 0.125 in individual maximum, and 3 pores equals (not exceeds)
   the count maximum of 3 — accept on both, pending the accumulated-extent check
D. Accept on count only; size must be judged under Class 2 rules

**Q29.** A Class 2 groove weld shows a porosity accumulated extent of 1-1/2 in across a 12 in
zone, exactly matching the Class 2 accumulated maximum of 1-1/2 in. What is the call?
A. Reject — the reading equals the maximum, which this sample specification treats as over
B. 1-1/2 in equals the Class 2 accumulated maximum exactly — within the stated limit — accept
C. Accept only if re-classified to Class 1
D. Inconclusive without knowing individual pore sizes

**Q30.** A Class 1 groove weld shows one pore at 0.125 in (at the individual maximum, passing),
a 1 in length containing 2 pores (under the count maximum of 3, passing), and a 12 in accumulated
extent of 1-1/16 in. The Class 1 accumulated maximum is 1 in. What governs the final call?
A. The individual pore size, since it is the strictest-looking number
B. The count check, since it passed with margin
C. Neither remaining check matters once the first two pass
D. The accumulated-extent check governs: 1-1/16 in > 1 in, so despite both other checks
   passing, the specimen is rejected on accumulated extent

\newpage

### Answer key — Block 3

**Q21: D** — 0.130 in vs. Class 1 individual pore maximum 0.125 in. 0.130 in > 0.125 in. Reject.

**Q22: B** — 4 pores equals the Class 2 maximum count of 4 per 1 in length exactly — within the
stated limit. Count check passes; the accumulated-extent check across 12 in remains a separate,
independent test.

**Q23: A** — 4 pores vs. Class 1 maximum count of 3 pores per 1 in length. 4 > 3. Reject on count,
independent of the fact that individual pore sizes complied.

**Q24: D** — Total = 3/8 + 1/2 = 3/8 + 4/8 = 7/8 in. Class 1 accumulated maximum = 1 in. 7/8 in <
1 in. Accept.

**Q25: B** — Total = 1/2 + 3/8 + 7/16 = 8/16 + 6/16 + 7/16 = 21/16 in = 1-5/16 in. Class 1
accumulated maximum = 1 in. 1-5/16 in > 1 in. Reject on accumulated extent, even though no single
pore or single 1 in count failed its own check (this mirrors the worked example in Chapter 20.6).

**Q26: C** — 0.180 in vs. Class 2 individual pore maximum 0.188 in (3/16 in). 0.180 in < 0.188 in.
Accept.

**Q27: A** — 1 in equals the Class 1 accumulated maximum of 1 in exactly. A reading at a stated
maximum is within the limit, not over it. Accept (pending the other two checks, which the stem
states already passed).

**Q28: C** — Size: 0.100 in < 0.125 in Class 1 individual maximum — passes. Count: 3 pores equals
(does not exceed) the Class 1 maximum of 3 per 1 in — passes. Both checks accept; accumulated
extent is a separate third check not evaluated in this stem.

**Q29: B** — 1-1/2 in equals the Class 2 accumulated maximum of 1-1/2 in exactly — within the
stated limit. Accept.

**Q30: D** — Individual size (0.125 in = limit, passes) and count (2 < 3, passes) both accept.
Accumulated extent 1-1/16 in vs. Class 1 accumulated maximum of 1 in: 1-1/16 in > 1 in. The
accumulated-extent check governs the final call. Reject.

\newpage

## Scenario Block 4 — Misalignment (Hi-Lo)

**Q31.** A butt joint in plate 5/8 in thick (under 3/4 in) is gauged for hi-lo under Class 1. The
reading is 0.055 in. The Class 1 hi-lo maximum for plate under 3/4 in thick is 1/16 in
(0.0625 in). What is the call?
A. 0.055 in < 0.0625 in Class 1 maximum for under-3/4-in plate — accept
B. Reject — the plate thickness makes this an automatic reject
C. Accept only if the plate is re-measured as 3/4 in or over
D. Reject, because 0.055 in should be compared to the 3/4-in-and-over row instead

**Q32.** A butt joint in plate 1 in thick (3/4 in and over) is gauged for hi-lo under Class 1. The
reading is 0.100 in. The Class 1 hi-lo maximum for plate 3/4 in and over is 3/32 in (0.09375 in).
What is the call?
A. Accept — 0.100 in rounds down to approximately 3/32 in
B. Reject — the correct row for 1 in plate is the under-3/4-in row, and this reading fails it
C. Reject — 0.100 in exceeds the 0.09375 in Class 1 maximum for plate 3/4 in and over
D. Accept, since 1 in plate has no hi-lo limit under Class 1

**Q33.** A candidate reads hi-lo on a 7/8 in plate (3/4 in and over) as 0.060 in, but mistakenly
compares it to the under-3/4-in Class 1 row (0.0625 in maximum) instead of the correct
3/4-in-and-over row (0.09375 in maximum). Both rows would call this reading accept, but which row
is actually correct, and why does the error matter?
A. The under-3/4-in row is correct because 0.060 in is closer to that limit
B. The 3/4-in-and-over row is correct because the plate is 7/8 in thick; picking the wrong row
   is a wrong-row error even when it happens not to change the call on this particular reading —
   on a different reading the same error would flip an accept to a reject
C. Neither row applies; hi-lo is only measured on fillet welds
D. The rows are interchangeable for any plate thickness under Class 1

**Q34.** A butt joint in plate under 3/4 in thick is gauged for hi-lo under Class 2. The reading
is exactly 0.09375 in (3/32 in), matching the Class 2 under-3/4-in maximum precisely. What is the
call?
A. Reject — a reading at the stated maximum is treated as exceeding it
B. Reject, because 3/32 in always fails regardless of class
C. Inconclusive without also knowing the plate's Class 1 status
D. 0.09375 in equals the Class 2 under-3/4-in maximum exactly — within the stated limit —
   accept

**Q35.** A butt joint in 3/4 in plate exactly (the boundary thickness) is gauged for hi-lo. The
stem does not state a load class. Which row and column apply, and what happens at the boundary
thickness?
A. "3/4 in and over" includes exactly 3/4 in by its own wording, and with no class stated the
   Class 1 default applies — use the Class 1 "3/4 in and over" maximum of 3/32 in (0.09375 in)
B. Exactly 3/4 in plate has no defined row and cannot be judged
C. Use the under-3/4-in row, since 3/4 in is the dividing line and belongs to the lower row
D. Default to Class 2 for boundary-thickness plate as a safety margin

**Q36.** A butt joint in 1-1/4 in plate is gauged for hi-lo at 0.130 in under Class 2. The Class 2
maximum for plate 3/4 in and over is 1/8 in (0.125 in). What is the call?
A. Accept — 0.130 in is close enough to 0.125 in
B. Reject, because 1-1/4 in plate requires the under-3/4-in row
C. Reject — 0.130 in exceeds the Class 2 maximum of 0.125 in for plate 3/4 in and over
D. Accept, since Class 2 hi-lo has no measured maximum for thick plate

**Q37.** A butt joint in 1/2 in plate is gauged for hi-lo at 0.0625 in (1/16 in) under Class 1.
The Class 1 maximum for plate under 3/4 in thick is 1/16 in. What is the call?
A. Inconclusive without a second gauge reading
B. Reject — a reading equal to the maximum always fails
C. Reject, because 1/2 in plate should use the thicker-plate row for a safety margin
D. 0.0625 in equals the Class 1 under-3/4-in maximum exactly — within the stated limit — accept

**Q38.** A candidate is handed a hi-lo reading of 0.085 in on a 5/8 in plate under Class 1, but
forgets to check plate thickness and instead applies the Class 1 "3/4 in and over" maximum of
0.09375 in, calling it an accept. Using the correct under-3/4-in Class 1 maximum of 0.0625 in,
what is the correct call, and what does this illustrate?
A. The candidate's accept call was correct; thickness does not affect hi-lo
B. 0.085 in > 0.0625 in (the correct under-3/4-in Class 1 maximum) — the correct call is reject;
   the candidate's wrong-row error flipped an actual reject into an incorrect accept
C. The correct call is still accept, just for a different reason
D. Both rows give the same result, so the error made no difference

**Q39.** A butt joint in plate 3/4 in and over is gauged for hi-lo at 0.090 in under Class 1. The
Class 1 maximum for this thickness row is 3/32 in (0.09375 in). What is the call?
A. 0.090 in < 0.09375 in — accept
B. Reject — 0.090 in exceeds 0.09375 in
C. Reject, because the reading is within 0.01 in of the limit
D. Inconclusive without knowing whether the joint is a butt or a tee joint

**Q40.** A butt joint under Class 2 in plate 3/4 in and over reads 0.140 in for hi-lo. The Class 2
maximum for this row is 1/8 in (0.125 in). What is the call?
A. Accept, since Class 2 is the more permissive column
B. Accept, because 0.140 in still passes under Class 1's stricter number if converted
C. Reject — 0.140 in exceeds the Class 2 maximum of 0.125 in for plate 3/4 in and over; being
   the looser class does not make the limit unlimited
D. Inconclusive without the plate's exact thickness beyond "3/4 in and over"

\newpage

### Answer key — Block 4

**Q31: A** — Plate is 5/8 in, under 3/4 in. Correct row: Class 1 under-3/4-in maximum = 0.0625 in.
0.055 in < 0.0625 in. Accept.

**Q32: C** — Plate is 1 in, in the 3/4-in-and-over row. Class 1 maximum for that row = 0.09375 in.
0.100 in > 0.09375 in. Reject.

**Q33: B** — The plate is 7/8 in, so the 3/4-in-and-over row (0.09375 in) is the correct row, even
though the under-3/4-in row (0.0625 in) happens to also call this specific reading (0.060 in) an
accept. Picking the wrong row is still an error in method — on a different reading the two rows
would disagree and the wrong-row choice would produce the wrong call.

**Q34: D** — 0.09375 in equals the Class 2 under-3/4-in maximum exactly. A reading at the stated
maximum is within the limit. Accept.

**Q35: A** — "3/4 in and over" by its own wording includes plate exactly 3/4 in thick. No class is
stated, so Chapter 20.2's default applies: Class 1. Class 1 "3/4 in and over" maximum = 0.09375 in.

**Q36: C** — Row: 3/4 in and over. Class 2 maximum for that row = 0.125 in (1/8 in). 0.130 in >
0.125 in. Reject.

**Q37: D** — Plate is 1/2 in, under 3/4 in. Class 1 under-3/4-in maximum = 0.0625 in (1/16 in).
0.0625 in equals the maximum exactly — within the limit. Accept.

**Q38: B** — Correct row for 5/8 in plate is under-3/4-in: Class 1 maximum = 0.0625 in. 0.085 in >
0.0625 in — reject. The candidate's wrong-row error (using 0.09375 in instead) incorrectly turned
a reject into an accept — exactly the trap Chapter 8 will name explicitly.

**Q39: A** — Row: 3/4 in and over. Class 1 maximum = 0.09375 in. 0.090 in < 0.09375 in. Accept.

**Q40: C** — Row: 3/4 in and over. Class 2 maximum = 0.125 in. 0.140 in > 0.125 in. The looser
class still has a finite limit; it is not automatically satisfied. Reject.

\newpage

## Scenario Block 5 — Cracks, Incomplete Fusion, IJP, Overlap, and Underfill

**Q41.** A specimen shows a confirmed crack 1/16 in long at the weld toe. There is no stated load
class. What is the call?
A. Accept, since 1/16 in is a very short crack length
B. Any confirmed crack is a reject under both Class 1 and Class 2, regardless of length,
   depth, or location — reject
C. Reject only if the crack is longer than the undercut single-run limit
D. Accept if the crack is on the root side rather than the face side

**Q42.** A Class 2 specimen shows a confirmed indication of incomplete fusion between weld passes,
very small in extent. What is the call?
A. Accept, since Class 2 is the more permissive column and the indication is small
B. Reject only if the indication also fails a depth measurement
C. Accept, provided the indication is under the porosity individual-pore size limit
D. Incomplete fusion is a reject-on-detection condition under both classes in this sample
   specification, with no size tolerance — reject regardless of extent

**Q43.** A groove weld designated complete-joint-penetration shows a confirmed indication of
incomplete joint penetration at the root. What is the call?
A. Accept if the root reinforcement reading otherwise passes
B. Reject only if the indication exceeds 1/16 in in length
C. Incomplete joint penetration on a joint designated complete-joint-penetration is a reject-
   on-detection condition under both classes, with no tolerance — reject
D. Accept under Class 2 only

**Q44.** A fillet weld shows a confirmed overlap (cold lap) condition where weld metal has rolled
over the base metal without fusing. What is the call?
A. Overlap is a reject-on-detection condition under both classes in this sample
   specification, with no measured tolerance — reject regardless of extent
B. Accept if the overlap is shorter than the undercut single-run limit
C. Reject only if it occurs on a Class 1 weld
D. Accept, since overlap is a cosmetic condition with no strength effect

**Q45.** A Class 1 weld shows underfill measuring 0.028 in deep over a 3/4 in length. The Class 1
underfill depth maximum is 1/32 in (0.03125 in) and the length maximum per 12 in is 1 in. What is
the call?
A. Reject — underfill has no tolerance, unlike cracks and overlap
B. Depth 0.028 in < 0.03125 in Class 1 maximum, and length 3/4 in < 1 in Class 1 maximum —
   both conditions met — accept
C. Reject on length alone, since 3/4 in is close to the 1 in limit
D. Accept on depth only; length does not apply to underfill

**Q46.** A Class 1 weld shows underfill measuring 0.040 in deep. The Class 1 underfill depth
maximum is 0.03125 in (1/32 in). What is the call, regardless of the recorded length?
A. Accept, since underfill length always governs over depth
B. Reject only if the length also exceeds 1 in
C. Accept, since 0.040 in is close to the limit
D. Depth alone fails: 0.040 in > 0.03125 in Class 1 maximum — reject, independent of the
   length reading

**Q47.** A candidate finds a shallow surface indication and is unsure whether to treat it as
underfill (which carries a depth-and-length tolerance) or incomplete fusion (which is reject-on-
detection with no tolerance). Why does this distinction matter for the accept/reject call?
A. It does not matter; both are judged the same way in this sample specification
B. Underfill and incomplete fusion always produce the same call regardless of classification
C. Misidentifying true incomplete fusion as underfill could incorrectly apply a tolerance test
   to a condition this sample specification treats as an automatic reject on detection — the
   identification, not just the measurement, drives the correct call
D. The distinction only matters for Class 2 welds, not Class 1

**Q48.** A Class 2 weld shows underfill measuring 0.060 in deep over a 1-3/4 in length. The Class
2 underfill depth maximum is 1/16 in (0.0625 in) and the length maximum per 12 in is 2 in. What
is the call?
A. Reject on depth, since 0.060 in is close to the limit
B. Reject on length, since 1-3/4 in is close to the limit
C. Depth 0.060 in < 0.0625 in Class 2 maximum, and length 1-3/4 in < 2 in Class 2 maximum —
   both conditions met — accept
D. Inconclusive without re-measuring both figures

**Q49.** A specimen shows a confirmed crack located entirely within the weld metal, away from any
toe or surface. Does the crack's location change the call?
A. Yes — cracks within the weld metal (not at the toe) are judged under the porosity rules
   instead
B. Yes — internal cracks get a length tolerance that toe cracks do not
C. No — Chapter 20.8 states any crack, any location, any size, any orientation is a reject
   under both classes; location does not create an exception
D. No, but only if the crack is shorter than 1/16 in

**Q50.** A Class 1 weld shows underfill at exactly 0.03125 in deep (1/32 in) over exactly 1 in of
length — both readings landing precisely at the Class 1 underfill limits. What is the call?
A. Reject — a reading at either limit is treated as exceeding it
B. Both readings equal their respective Class 1 maximums exactly — within the stated limits —
   accept
C. Reject on length only, since length limits are always exclusive
D. Inconclusive; a third reading is required to break the tie

\newpage

### Answer key — Block 5

**Q41: B** — Chapter 20.8: any confirmed crack, any size, any location, any orientation, is a
reject under both Class 1 and Class 2 — no tolerance exists. Reject.

**Q42: D** — Chapter 20.9: incomplete fusion is a reject-on-detection condition under both
classes, with no size or extent tolerance. Reject.

**Q43: C** — Chapter 20.9: incomplete joint penetration on a joint designated complete-joint-
penetration is reject-on-detection under both classes, with no tolerance. Reject.

**Q44: A** — Chapter 20.9: overlap is a reject-on-detection condition under both classes, with no
measured tolerance. Reject.

**Q45: B** — Depth 0.028 in < 0.03125 in (Class 1 underfill depth maximum). Length 3/4 in < 1 in
(Class 1 underfill length maximum per 12 in). Both parts of the two-part test pass. Accept.

**Q46: D** — Depth 0.040 in vs. Class 1 underfill depth maximum 0.03125 in. 0.040 in > 0.03125 in.
Depth alone fails the test; the length reading cannot rescue a failed depth check, since both
conditions must be met. Reject.

**Q47: C** — Underfill and incomplete fusion look similar on the surface but are governed by
different rules in Chapter 20.9: underfill gets a depth-and-length tolerance, while incomplete
fusion is reject-on-detection with none. Correct identification of the discontinuity, not just
the measurement, is required before the right rule can even be applied.

**Q48: C** — Depth 0.060 in < 0.0625 in (Class 2 underfill depth maximum). Length 1-3/4 in < 2 in
(Class 2 underfill length maximum per 12 in). Both parts pass. Accept.

**Q49: C** — Chapter 20.8 states the crack rule applies regardless of location, size, or
orientation. A crack within the weld metal is still a confirmed crack. Reject.

**Q50: B** — Depth 0.03125 in equals the Class 1 underfill depth maximum exactly; length 1 in
equals the Class 1 underfill length maximum exactly. Both readings are at their respective
limits, which is within each limit, not over it. Accept.

\newpage

## Scenario Block 6 — Fillet Undersize, Convexity, and Concavity (Mixed Classes)

**Q51.** A Class 2 fillet weld specified at 1/2 in leg reads 7/16 in over a 2-1/2 in stretch. The
Class 2 undersize shortfall tolerance is 3/32 in (0.09375 in) and the length tolerance is 3 in per
12 in. What is the call?
A. Reject on shortfall, since any undersize over 1/16 in always fails
B. Reject on length, since 2-1/2 in is close to the 3 in limit
C. Shortfall = 1/2 - 7/16 = 1/16 in (0.0625 in), under the 0.09375 in Class 2 tolerance; length
   2-1/2 in is under the 3 in Class 2 length tolerance — both conditions met — accept
D. Accept on shortfall only; length does not apply to fillet undersize

**Q52.** A Class 1 fillet weld specified at 3/8 in leg reads 1/4 in over a 1 in stretch. The Class
1 undersize shortfall tolerance is 1/16 in (0.0625 in). What is the call?
A. Shortfall = 3/8 - 1/4 = 1/8 in (0.125 in), which exceeds the Class 1 tolerance of 0.0625 in —
   reject on shortfall regardless of the 1 in length figure
B. Accept, since the length of 1 in is under the 2 in Class 1 length limit
C. Reject on length only
D. Accept, since 1/4 in is still a substantial leg size

**Q53.** A Class 1 fillet weld's convexity gauges at 3/16 in (0.1875 in) exactly, matching the
Class 1 convexity maximum precisely. What is the call?
A. Reject — a reading at the maximum is treated as exceeding it
B. 0.1875 in equals the Class 1 convexity maximum exactly — within the stated limit — accept
C. Reject, because convexity readings should always be rounded up for safety
D. Inconclusive without a second gauge reading

**Q54.** A Class 2 fillet weld's concavity gauges at 0.100 in below the toe-to-toe line. The Class
2 concavity maximum depth is 3/32 in (0.09375 in). What is the call?
A. Accept — 0.100 in is close enough to 0.09375 in
B. Accept, because concavity has no enforced maximum
C. Reject, because concavity is treated the same as a crack
D. Reject — 0.100 in exceeds the 0.09375 in Class 2 concavity maximum

**Q55.** A Class 1 fillet weld specified at 1/4 in leg reads 3/16 in over a 2-1/4 in stretch. The
Class 1 undersize length tolerance is 2 in per 12 in. Assume the shortfall itself (1/16 in) passes
the Class 1 shortfall tolerance. What is the call?
A. Shortfall passes, but length 2-1/4 in exceeds the Class 1 length tolerance of 2 in — reject
   on length even though the shortfall amount alone would have passed
B. Accept, since the shortfall passed
C. Reject on shortfall, not length
D. Accept, since 2-1/4 in rounds down to 2 in

**Q56.** A Class 1 fillet weld's convexity gauges at 0.170 in. The Class 1 convexity maximum is
0.1875 in (3/16 in). What is the call?
A. Inconclusive without also checking concavity
B. Reject — 0.170 in is too close to the limit to accept
C. Reject, because convexity above 0.150 in is always disqualifying
D. 0.170 in < 0.1875 in — accept

**Q57.** A Class 2 fillet weld specified at 5/8 in leg reads 9/16 in over a 3 in stretch, matching
the Class 2 length tolerance of 3 in exactly. The shortfall is 5/8 - 9/16 = 1/16 in, well under
the Class 2 shortfall tolerance of 3/32 in. What is the call?
A. Length reading at the 3 in maximum is treated as within the stated limit, and shortfall
   passes with margin — both conditions met — accept
B. Reject — a length reading at the maximum always fails
C. Reject on shortfall despite the stated margin
D. Inconclusive; the two figures cannot both be evaluated together

**Q58.** A Class 1 fillet weld's concavity gauges at 1/16 in (0.0625 in) exactly, matching the
Class 1 concavity maximum precisely. What is the call?
A. Reject — a reading at the concavity maximum is disqualifying
B. Accept, but only if convexity is also within limit
C. Inconclusive without a second reading
D. 0.0625 in equals the Class 1 concavity maximum exactly — within the stated limit — accept

**Q59.** A Class 1 fillet weld specified at 1/2 in leg reads 15/32 in over a 1/2 in stretch. The
shortfall is 1/2 - 15/32 = 1/32 in, well under the Class 1 shortfall tolerance of 1/16 in, and
1/2 in is well under the Class 1 length tolerance of 2 in. What is the call?
A. Reject — the shortfall is measured in 32nds, which is not a valid unit for this check
B. Reject on length despite the short stretch
C. Accept — both the shortfall and the length are comfortably within their Class 1 tolerances
D. Inconclusive without converting to decimal first

**Q60.** A Class 2 fillet weld's convexity gauges at 0.260 in. The Class 2 convexity maximum is
1/4 in (0.250 in). What is the call?
A. Accept, since Class 2 is the more permissive column
B. Reject — 0.260 in exceeds the 0.250 in Class 2 convexity maximum; being the looser class
   does not remove the limit entirely
C. Accept, since 0.260 in would only fail under Class 1
D. Inconclusive without a second gauge reading

\newpage

### Answer key — Block 6

**Q51: C** — Shortfall = 1/2 - 7/16 = 8/16 - 7/16 = 1/16 in (0.0625 in), under the Class 2
tolerance of 0.09375 in. Length 2-1/2 in < 3 in Class 2 length tolerance. Both pass. Accept.

**Q52: A** — Shortfall = 3/8 - 1/4 = 3/8 - 2/8... use sixteenths: 6/16 - 4/16 = 2/16 = 1/8 in
(0.125 in). Class 1 shortfall tolerance = 0.0625 in. 0.125 in > 0.0625 in. Reject on shortfall.

**Q53: B** — 0.1875 in equals the Class 1 convexity maximum exactly. A reading at a stated
maximum is within the limit. Accept.

**Q54: D** — 0.100 in vs. Class 2 concavity maximum 0.09375 in. 0.100 in > 0.09375 in. Reject.

**Q55: A** — Shortfall (given as passing) is not the deciding factor here — length 2-1/4 in vs.
Class 1 length tolerance of 2 in: 2-1/4 in > 2 in. Reject on length, independent of the shortfall
result.

**Q56: D** — 0.170 in vs. Class 1 convexity maximum 0.1875 in. 0.170 in < 0.1875 in. Accept.

**Q57: A** — Length 3 in equals the Class 2 length tolerance of 3 in exactly — within the stated
limit. Shortfall 1/16 in (0.0625 in) is under the Class 2 shortfall tolerance of 0.09375 in.
Both pass. Accept.

**Q58: D** — 0.0625 in equals the Class 1 concavity maximum exactly. Within the stated limit.
Accept.

**Q59: C** — Shortfall = 1/2 - 15/32 = 16/32 - 15/32 = 1/32 in, under the Class 1 tolerance of
1/16 in (2/32 in). Length 1/2 in is under the 2 in Class 1 length tolerance. Both pass
comfortably. Accept.

**Q60: B** — 0.260 in vs. Class 2 convexity maximum 0.250 in. 0.260 in > 0.250 in. The looser
class still enforces a finite maximum. Reject.

\newpage

## Scenario Block 7 — Which Discontinuity or Which Limit Governs

**Q61.** A specimen shows both a face reinforcement reading of 0.150 in (Class 1 maximum 0.188 in
— passes) and a confirmed crack at the same toe. What single fact determines the overall call?
A. The reinforcement reading, since it was measured first
B. Both findings must be averaged into a single score
C. The reinforcement passing offsets the crack, since only one discontinuity can govern the
   report
D. The crack governs: Chapter 20.8 makes any confirmed crack an automatic reject regardless of
   how any other dimension on the same specimen measures — reject

**Q62.** A Class 1 specimen shows undercut at 0.030 in deep (passes) and porosity with an
accumulated extent of 1-1/8 in (Class 1 accumulated maximum 1 in — fails). Which condition governs
the overall accept/reject call?
A. Undercut, since it was the first discontinuity checked
B. The porosity accumulated-extent failure governs — one failing check is enough to reject the
   whole specimen even when other checks pass
C. Neither; the two must be averaged
D. Undercut, because depth checks always outrank accumulated-extent checks

**Q63.** A Class 2 fillet weld passes its undersize shortfall-and-length test but shows convexity
at 0.270 in against a Class 2 convexity maximum of 0.250 in. Which check governs the call?
A. The convexity failure governs — passing the undersize test does not exempt the weld from
   the separate convexity check
B. The undersize test governs since it was checked first
C. Both checks must pass by a wide margin, or neither counts
D. Convexity is not a valid check on a fillet weld that already has an undersize reading

**Q64.** A stem gives a hi-lo reading of 0.070 in on a 1-1/8 in thick butt joint but does not
state a load class. Which limit governs, and what column applies?
A. The under-3/4-in row, because it is listed first in the table
B. The 3/4-in-and-over row applies (1-1/8 in is over 3/4 in); with no class stated, default to
   Class 1, giving a maximum of 0.09375 in — 0.070 in passes
C. No limit applies without a stated class
D. The Class 2 3/4-in-and-over row applies by default, since Class 2 is more common in the field

**Q65.** A specimen shows underfill that passes its depth-and-length test, and also shows a
confirmed incomplete-fusion indication elsewhere on the same weld. Which governs the overall
call?
A. The underfill result, since it was measured with a gauge and IF was only visually confirmed
B. Both conditions cancel out
C. Averaging applies since one passed and one failed
D. The incomplete-fusion finding governs: it is reject-on-detection with no tolerance, so its
   presence rejects the specimen regardless of the underfill result

**Q66.** A Class 1 groove weld shows root reinforcement at 0.115 in (passes the 0.125 in maximum)
and face reinforcement at 0.200 in (fails the 0.188 in maximum). Which reading governs the call,
and why?
A. Root reinforcement governs because it was measured first
B. The two readings must be averaged into one number before comparison
C. Face reinforcement governs the reject call — each surface is judged independently per
   Chapter 20.3, and a fail on either surface rejects the specimen even if the other surface
   passes
D. Neither governs; groove welds are only judged on undercut

**Q67.** A candidate finds a fillet weld's leg size passing and its convexity passing, but has not
yet checked concavity. Can the candidate finalize an accept call at this point?
A. Yes, since leg size and convexity are the only two required checks
B. Yes, if the weld is Class 2
C. No — concavity is an independent check under Chapter 20.4, and a weld cannot be finalized as
   accept until every applicable independent check has been evaluated
D. Yes, provided the weld passed its undersize length check too

**Q68.** A Class 1 specimen shows: face reinforcement accept, root reinforcement accept, undercut
accept, and porosity accumulated extent at 1-1/4 in against the 1 in Class 1 maximum (fail).
What is the overall call?
A. Accept, since three of the four checks passed
B. Accept, since porosity is the least severe discontinuity category
C. Overall reject — the most-restrictive-governs principle (Chapter 6) means a single failing
   check rejects the whole specimen regardless of how many other checks passed
D. Inconclusive; a tie-breaker is needed since only one check failed

**Q69.** A specimen shows hi-lo passing on a 1/2 in plate (Class 1 under-3/4-in row, 0.0625 in
maximum, reading 0.050 in) but a confirmed overlap indication elsewhere on the same weld. Which
governs?
A. Hi-lo governs since it is a numeric, gauged measurement
B. The overlap finding governs: reject-on-detection with no tolerance overrides any passing
   dimensional check elsewhere on the same specimen
C. Both must be reported separately with no overall call
D. Neither; overlap is only relevant on fillet welds

**Q70.** A Class 2 fillet weld shows undersize shortfall and length both passing, and concavity
at 0.085 in against the Class 2 concavity maximum of 0.09375 in. What is the overall call?
A. Reject, since three checks together are riskier than one
B. All three independent checks pass (shortfall, length, and concavity 0.085 in < 0.09375 in) —
   overall accept
C. Accept on shortfall and length only; concavity does not apply to fillet welds
D. Inconclusive without a convexity reading

\newpage

### Answer key — Block 7

**Q61: D** — Chapter 20.8: any confirmed crack is an automatic reject under both classes,
regardless of other passing dimensions on the same specimen. Reject.

**Q62: B** — Porosity accumulated extent 1-1/8 in > Class 1 maximum of 1 in — fails. Under the
most-restrictive-governs principle, this single failing check rejects the specimen even though
undercut passed. Reject.

**Q63: A** — Convexity 0.270 in > Class 2 maximum 0.250 in — fails, independent of the undersize
test result. Reject.

**Q64: B** — 1-1/8 in plate falls in the "3/4 in and over" row. No class stated, so Chapter 20.2's
default (Class 1) applies. Class 1 maximum for that row = 0.09375 in. 0.070 in < 0.09375 in.
Accept.

**Q65: D** — Incomplete fusion is reject-on-detection per Chapter 20.9, with no size tolerance.
Its presence rejects the specimen regardless of the underfill result. Reject.

**Q66: C** — Chapter 20.3: face and root reinforcement are measured and judged independently.
Face reinforcement 0.200 in > Class 1 maximum 0.188 in — fails, and that failure rejects the
specimen even though root reinforcement passed.

**Q67: C** — Fillet leg size, convexity, and concavity are three independent checks under Chapter
20.4. All applicable independent checks must be evaluated before a final accept call can be made.

**Q68: C** — The most-restrictive-governs principle (carried over from Chapter 6) means one
failing check — here, porosity accumulated extent — rejects the whole specimen regardless of how
many other checks passed. Reject.

**Q69: B** — Overlap is reject-on-detection per Chapter 20.9, with no tolerance, and overrides a
passing hi-lo reading elsewhere on the specimen. Reject.

**Q70: B** — Shortfall and length pass (given). Concavity: 0.085 in < 0.09375 in Class 2 maximum
— passes. All three independent checks pass. Accept.

\newpage

## Scenario Block 8 — Mixed Review, Borderline-Heavy

**Q71.** A Class 1 groove weld's face reinforcement reads 0.187 in, just 0.001 in under the Class
1 maximum of 0.188 in. What is the call?
A. Accept only if re-measured a second time and confirmed identical
B. Reject — a margin this small should be treated as a measurement error and rejected on
   caution
C. Reject, because any reading within 0.005 in of a limit is inconclusive
D. 0.187 in < 0.188 in — accept, even though the margin is very small

**Q72.** A Class 2 fillet weld's undersize length reads 3.01 in against the Class 2 length
tolerance of 3 in, with the shortfall itself passing comfortably. What is the call?
A. Accept, since 3.01 in is close enough to 3 in
B. Accept, since the shortfall passed
C. 3.01 in > 3 in Class 2 length tolerance — reject on length, even by a very small margin,
   despite the shortfall passing
D. Inconclusive; remeasure until the reading matches a round number

**Q73.** A Class 1 groove weld's undercut depth reads 0.0313 in against the Class 1 depth maximum
of 0.03125 in (1/32 in) — a difference of roughly five ten-thousandths of an inch. What is the
call?
A. Reject — a reading that is technically over the limit, however slightly, still exceeds it
   under the arithmetic (0.0313 in > 0.03125 in)
B. Accept, since the difference is smaller than any gauge can reliably resolve
C. Accept, because 0.0313 in rounds to 1/32 in
D. Inconclusive without knowing the gauge's stated resolution

**Q74.** A Class 1 groove weld's hi-lo on 3/4 in plate (the boundary thickness) reads 0.09375 in
exactly, matching the Class 1 "3/4 in and over" maximum precisely. What is the call?
A. Reject — a reading at a stated maximum is disqualifying
B. Reject, because 3/4 in plate is a special case with no defined limit
C. Reject, because boundary-thickness plate should always use the stricter row
D. 0.09375 in equals the Class 1 maximum exactly for the "3/4 in and over" row that includes
   3/4 in itself — within the stated limit — accept

**Q75.** A Class 2 groove weld's porosity accumulated extent reads 1.49 in against the Class 2
accumulated maximum of 1-1/2 in (1.5 in). What is the call?
A. Inconclusive without a repeat measurement
B. Reject — 1.49 in is too close to 1.5 in to be a safe accept
C. Reject, because accumulated extent should always be rounded up before comparison
D. 1.49 in < 1.5 in — accept, by a narrow margin

**Q76.** A Class 1 fillet weld's concavity reads 0.0626 in against the Class 1 concavity maximum
of 0.0625 in (1/16 in). What is the call?
A. Accept, since the difference is negligible
B. 0.0626 in > 0.0625 in — reject, by however small a margin the arithmetic still shows over
C. Accept, because concavity readings are rounded to the nearest 1/16 in
D. Inconclusive without a second gauge reading

**Q77.** A Class 2 groove weld's root reinforcement reads exactly 3/16 in (0.1875 in), matching
the Class 2 root reinforcement maximum precisely. What is the call?
A. Reject — a reading at the maximum always fails
B. Reject, because root reinforcement should be judged more strictly than face reinforcement
C. 0.1875 in equals the Class 2 root reinforcement maximum exactly — within the stated limit
   — accept
D. Inconclusive without checking face reinforcement first

**Q78.** A Class 1 groove weld's underfill reads 0.0313 in deep against the Class 1 underfill
depth maximum of 0.03125 in, and its length reads 1.01 in against the Class 1 length maximum of
1 in. What is the call?
A. Accept on both, since the margins are extremely small
B. Both readings exceed their respective Class 1 maximums by the arithmetic (0.0313 in >
   0.03125 in and 1.01 in > 1 in) — reject on both independent grounds
C. Accept on depth, reject on length only
D. Reject on depth only; length is within a rounding tolerance

**Q79.** A Class 1 groove weld's face reinforcement reads 0 in (perfectly flush) and the stem asks
whether this is acceptable under the reinforcement minimum. What is the call?
A. Reject — some positive reinforcement is always structurally necessary
B. 0 in equals the stated minimum of 0 in (flush or higher) under Class 1 — within the limit —
   accept
C. Reject, because a flush reading suggests under-filling, which should be treated as underfill
   instead
D. Inconclusive without also checking root reinforcement

**Q80.** A Class 2 fillet weld's undersize shortfall reads 0.0938 in against the Class 2 shortfall
tolerance of 0.09375 in (3/32 in) — a difference of about five hundred-thousandths of an inch.
What is the call on shortfall, and what does this illustrate about borderline arithmetic?
A. Accept, since the two numbers are visually almost identical
B. Reject, because any reading with more decimal places than the limit should be rounded down
C. 0.0938 in > 0.09375 in by the arithmetic, however small the difference — reject on
   shortfall; this is exactly the kind of borderline case where writing out the full decimal
   comparison (not eyeballing the fraction) prevents a wrong call
D. Inconclusive without converting both figures to millimeters first

\newpage

### Answer key — Block 8

**Q71: D** — 0.187 in vs. Class 1 face reinforcement maximum 0.188 in. 0.187 in < 0.188 in. A
small margin is still a margin — the arithmetic, not a "closeness" instinct, decides the call.
Accept.

**Q72: C** — 3.01 in vs. Class 2 undersize length tolerance of 3 in. 3.01 in > 3 in. Reject on
length, regardless of how small the overage or how well the shortfall passed.

**Q73: A** — 0.0313 in vs. Class 1 undercut depth maximum 0.03125 in. 0.0313 in > 0.03125 in by
the stated decimal reading. The measured value on the report governs the call as recorded; the
gauge reading is what is compared, not an assumption about rounding. Reject.

**Q74: D** — The "3/4 in and over" row's own wording includes plate exactly 3/4 in thick. Class 1
maximum for that row = 0.09375 in. The reading equals the maximum exactly — within the limit.
Accept.

**Q75: D** — 1.49 in vs. Class 2 accumulated maximum of 1.5 in (1-1/2 in). 1.49 in < 1.5 in.
Accept.

**Q76: B** — 0.0626 in vs. Class 1 concavity maximum 0.0625 in. 0.0626 in > 0.0625 in. Reject,
however small the overage.

**Q77: C** — 0.1875 in equals the Class 2 root reinforcement maximum of 0.1875 in (3/16 in)
exactly — within the stated limit. Accept.

**Q78: B** — Depth: 0.0313 in > 0.03125 in Class 1 underfill depth maximum — fails. Length:
1.01 in > 1 in Class 1 underfill length maximum — fails. Both readings independently exceed
their limits by the stated arithmetic. Reject on both grounds.

**Q79: B** — Chapter 20.3: the reinforcement minimum is 0 in (flush or higher) under both classes.
A reading of exactly 0 in meets that minimum. Accept.

**Q80: C** — 0.0938 in vs. Class 2 shortfall tolerance of 0.09375 in. 0.0938 in > 0.09375 in.
Writing the comparison out to the full decimal (rather than eyeballing the fraction) is what
catches this borderline overage. Reject on shortfall.

\newpage
