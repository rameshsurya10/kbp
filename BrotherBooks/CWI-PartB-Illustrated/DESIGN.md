# CWI Part B Practical, Illustrated — Design (Brother account, Book 2 of "CWI Illustrated")

Date: 2026-12-21 · Status: DESIGN — awaiting user OK on "Open decisions" before writing starts.

## Decisions already made (user, 2026-12-21)
- Book 2 for the brother's account. Pen name **Wade Kessler**. Series **"CWI Illustrated"** (Book 1 = Part A).
- Same rules as Book 1: **all-new text** (never open WeldPass Book-02-Practical or CWI-Complete), US spelling,
  no reproduced AWS/ASME/API code text, similarity gate vs our 4 live CWI books, 0 [VERIFY] at build.

## What Part B is (researched 2026-12-21)
- Hands-on, open-book: **46 questions** answered by working with AWS-provided equipment: plastic weld
  replicas (fillet/T-joint, groove plate, pipe, bend specimens) and a tool kit (fillet gauges, bridge cam /
  V-WAC gauge, Hi-Lo gauge, calipers, steel rule, magnifier, flashlight/mirror).
- Reference = AWS **Book of Specifications** + **Book of Exhibits** (WPS, PQR, welder qualification records),
  given at the test. Candidates must apply a spec to what they measure and accept/reject.
- Sources: aws.org/certification/cwi · aws.org/.../certified-welding-inspector-part-b

## Positioning — "the hands-on Part B book you can practice without a replica kit"
1. **To-scale code-drawn replicas** with measurable features (leg, throat, convexity, undercut, reinforcement,
   misalignment, bend-specimen openings). Because they are drawn from known numbers, every answer is exact.
2. **Gauge-reading drills**: fillet gauge, bridge cam, Hi-Lo, vernier, micrometer — read the drawn tool.
3. **An original practice specification ("Practice Spec PS-1")** + **original practice WPS/PQR/WPQR forms**
   with fictional data, used by the chapter questions and both exams. Written fresh — NOT a copy of the
   AWS Book of Specifications or AWS forms. Clearly labeled "for practice only".
4. Accept/reject decisions worked step by step: measure → compare to the spec → decide.

## Content structure
| # | Chapter | Images (approx) | Questions |
|---|---|---|---|
| 0 | How Part B works, the tool kit, a 3-week plan | 3 | — |
| 1 | Reading a specification (scope, definitions, acceptance criteria, using PS-1) | 3 | 35 |
| 2 | WPS, PQR and welder qualification records — checking forms and ranges | 6 forms | 50 |
| 3 | Base metal, filler metal and consumable checks (classifications, MTRs, storage) | 4 | 35 |
| 4 | Joint preparation and fit-up (bevel, root opening, root face, alignment) | 10 | 45 |
| 5 | The tool kit hands-on (how each gauge is read) — mostly picture Qs | 20 | 60 |
| 6 | Fillet weld replicas: size, throat, convexity, concavity, undercut, overlap | 18 | 60 |
| 7 | Groove and pipe replicas: reinforcement, underfill, root, Hi-Lo | 16 | 50 |
| 8 | Discontinuities vs. the spec: measuring, adding up, accept/reject | 12 | 50 |
| 9 | Bend specimens and mechanical test results | 10 | 40 |
| 10 | In-process monitoring: preheat/interpass, amps/volts, travel speed, heat input | 5 | 35 |
| 11 | Reports and nonconformances | 3 | 30 |
| 12–13 | Two full practical exams (46 Q each, Part B style, using PS-1 + exhibits) | reused | 92 |
| App. | Practice Spec PS-1 + Practice Exhibits (WPS/PQR/WPQR) | forms | — |
**Totals ≈ 110–130 images, ≈ 580 questions, ≈ 320–380 pages.**

## Reuse from Book 1
tools/build_book.py, book.css, similarity.py, book_meta.py; cover/build_cover.py (same layout, new color
accent + photo + "BOOK 2"); img/style.py + tools.py gauge drawings (extended for bridge cam / Hi-Lo).

## Open decisions (need user OK)
1. **Title** (proposal): *CWI Part B Practical, Illustrated: 580 Practice Questions with Gauge-Reading Drills,
   To-Scale Weld Replicas & 2 Full-Length Practical Exams* (number set to the exact final count).
2. **Price** (proposal): paperback $39.99 / Kindle $12.99 (same as Book 1).
3. **Cover**: Book 1 layout with a different accent color (blue instead of orange) + a "BOOK 2" tag,
   so the two read as a series.
