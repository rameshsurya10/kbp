# GPT-styled diagrams (B&W)
Each file here is a ChatGPT redraw of the SAME-NAMED code diagram in ../diagrams/ (uploaded as the reference,
"keep geometry + labels exactly"). The code version is the accuracy master.
Rule: every redraw is checked against its master (shapes, symbol rules, every label) before use; if any
detail drifts, the book uses the code version instead.

| File | Checked vs master | Result |
|---|---|---|
| ch03-fillet-anatomy.png | 2026-12-19 | PASS — geometry + 7 labels identical |
| ch04-symbol-anatomy.png | 2026-12-19 | PASS — fillet legs left, flag→tail, all-around circle, 14 labels identical |
| ch03-basic-joints.png | 2026-12-19 | PASS |
| ch03-groove-anatomy.png | 2026-12-19 | PASS |
| ch03-groove-types.png | 2026-12-19 | PASS |
| ch04-arrow-vs-other-side.png | 2026-12-19 | PASS after patch — GPT doubled the caption's full stop; extra "." erased by pixel |
| ch04-basic-symbols-chart.png | 2026-12-19 | PASS |
| ch04-supplementary-symbols.png | 2026-12-19 | PASS |
| ch04-intermittent-fillets.png | 2026-12-19 | PASS |
| ch04-groove-dimensions.png | 2026-12-19 | PASS |
| ch04-arrow-break.png | 2026-12-19 | PASS after patch — stray glyph after "beveled" erased by pixel |
| ch04-drill-01 … ch04-drill-20.png | 2026-12-19 | PASS (all 20) — side, left-hand perpendicular leg, flags/circles, every number match the master; answer key ../diagrams/ch04-drills-answers.json applies unchanged |

Post-processing (all files): near-white pixels (>235) set to pure white to remove GPT's faint grey canvas.
Untouched GPT originals are kept in ../diagrams-gpt-raw/.
Drill 18 spot-weld "(5)" count: resolved 2026-12-21 (count in parentheses beside the circle is the standard convention).

## Chapter 6 — discontinuities (2026-12-19)
Prompts: prompts-ch06.json (adds a shading-code lock: hatch = base metal, grey = weld, white = void, black = slag/crack, dashed = HAZ).
| File | Result |
|---|---|
| ch06-<30 single images> (picture questions, no text) | PASS (all 30) — every defect in the same place/size/shape as the master; answer key ../diagrams/ch06-discontinuities-answers.json applies unchanged |
| ch06-chart-voids-inclusions.png | PASS — 9 captions + key word-for-word |
| ch06-chart-profile.png | PASS — 9 captions + key word-for-word; faint grey smudges inside some hatching (cosmetic) |
| ch06-chart-cracks-surface.png | PASS — 9 captions + key word-for-word |
| ch06-chart-other.png | PASS — 3 captions + key word-for-word; faint smudge in lamellar base plate (cosmetic) |
Run note: ChatGPT re-renders an old image under a new URL, which made the downloader re-save it and shifted
underfill…spatter by one file. Caught in QA, renamed, spatter regenerated. The downloader now only accepts an image
that appears after the latest upload AND has a byte size not seen before.

## Chapter 8 — NDT method figures (2026-12-19)
Prompts: prompts-ch08.json. Simulated radiographs (ch08-rt-*) are deliberately NOT redrawn — exact film tones are
the answer, and a restyle could add grain/marks a reader would mistake for a defect. The book uses the code versions.
| File | Result |
|---|---|
| ch08-pt-steps.png | PASS — 6 steps + labels word-for-word |
| ch08-mt-leakage.png | PASS on retry — v1 added a stray partial flux arc (rejected, kept in ../diagrams-gpt-raw/); v2 has the four continuous lines |
| ch08-mt-yoke.png | PASS |
| ch08-mt-magnetization.png | PASS |
| ch08-ut-straight-beam.png | PASS — A-scan echoes in the same positions |
| ch08-ut-angle-beam.png | PASS — 60°, legs, skip distance unchanged |
| ch08-rt-setup.png | PASS |
| ch08-rt-unsharpness.png | PASS — ray geometry and Ug = F × d / D unchanged |
| ch08-iqi-types.png | PASS — 1T/2T/4T and ID "20" unchanged |
| ch08-et-probe.png | PASS |

## Chapter 2 — welding & cutting processes (2026-12-19)
Prompts: prompts-ch02.json. Run stopped after 2 of 9: ChatGPT daily image limit reached ("try again tomorrow 11:04 AM").
| File | Result |
|---|---|
| ch02-smaw.png | PASS — geometry + 9 labels word-for-word (core wire now light grey instead of white; cosmetic) |
| ch02-gmaw.png | PASS — geometry + 8 labels word-for-word |
| ch02-fcaw, gtaw, saw, ofc, pac, welding-circuit, gmaw-transfer-modes | PENDING — resume from ch02-fcaw (FCAW prompt was sent but no image was made) |

### 2026-12-19 — ch06 chart spelling fix
The four ch06 chart redraws printed the key as "grey" (US book needs "gray"). They are moved to
../diagrams-gpt-raw/*-UK-SPELLING-grey.png; the book uses the code charts (key now "gray") until the four are
redrawn with the corrected prompts in prompts-ch06.json.

## 2026-12-21 — ch02 redraw finished + ch06 charts decision
- ch02: fcaw, gtaw, saw, ofc, pac, welding-circuit, gmaw-transfer-modes redrawn (same chat), QA PASS
  (transfer-modes: tiny white smudge in 4th plate hatch, negligible). All 9 ch02 now in diagrams-gpt/.
- ch06 charts: re-run with "gray" prompt REJECTED (voids chart drew a white root gap in the "sound weld"
  and 4 other panels = false defect; also only 1412 px wide). Decision: book uses the CODE charts
  (images/diagrams/ch06-chart-*.png, 3570 px, spelling fixed). Do not redraw charts with GPT.
