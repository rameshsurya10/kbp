# Diagram brief — CWI Part B Practical, Illustrated

All technical figures are drawn in **code** (matplotlib) so every dimension and gauge reading is exact.
Measurement drills are NEVER redrawn by AI image tools.

## Setup
- Book folder: `/home/development1/Desktop/kbp/BrotherBooks/CWI-PartB-Illustrated/`
- Shared style: `img/style.py` (import from it: `metal`, `weld`, `callout`, `dim`, `save`, `LINE`, `WELD_FILL`).
  `img/tools.py` is Book 1's gauge code (fillet gauge, weld gauge, vernier, micrometer) — reuse/extend its
  helpers in your own module; do not edit tools.py itself.
- One script per family: `img/<family>.py`, runnable as `python3 img/<family>.py` from the book folder,
  writing `images/diagrams/chNN-<name>.png` via `save()` (300 DPI).
- Read `manuscript/app-a-ps1.md` (Practice Specification PS-1) and `manuscript/app-b-exhibits.md`.
  Drills that test acceptance must land on BOTH sides of PS-1 limits (some accept, some reject, some exactly
  at the limit), and the answers file must state the PS-1 verdict.
- Do NOT open anything under `/home/development1/Desktop/kbp/` outside this book folder, except
  `BrotherBooks/CWI-Fundamentals-Illustrated/img/` (Book 1 drawing code, for style reference only).

## Print size rules (the book is 8.5 x 11 in, black and white)
- Teaching figures: figsize width 6.5–7 in, height ≤ 4.8 in.
- **Drill / picture-question figures print at most 2.7 in tall** — make them wide and short
  (figsize about 6.5 × 2.6 in, or 6.5 × 2.7 max). Text must be ≥ 9 pt at that final size. Check by
  opening the PNG with the Read tool.
- B&W only: black lines, white, grays (weld metal = WELD_FILL gray, base metal = hatched). No color.
- **Never rely on the reader measuring the printed page with a ruler** (print scaling is not exact).
  Instead draw the measuring tool or a graduated scale in the picture, positioned on the feature, so the reading
  is taken from the drawn graduations. Graduations: 1/16 in. on rules, 1/32 in. where the tool really has them.
- Drill images must NOT print the answer (no "Drill 3: 3/16 undercut" titles). A small neutral tag in a corner
  like "D5-07" is fine for traceability.
- Give each drill a fixed geometry from constants at the top of the script, and compute what is drawn from
  them, so the answer is true by construction.

## Answers file (required for every family with drills)
`images/diagrams/chNN-<family>-answers.json`:
```json
{
  "ch05-fillet-gauge-03.png": {
    "shows": "fillet gauge, 5/16 in. blade, on a convex fillet",
    "reading": "leg = 5/16 in.",
    "ps1": "n/a",
    "notes": "anything a question writer must know; [VERIFY: ...] if unsure"
  }
}
```

## Quality check before you finish
1. Run your script; confirm every PNG was written.
2. Build a contact sheet (PIL, ~4 per row) in `/tmp/claude-1000/s/998362802214/scratchpad/` and LOOK at it.
3. Open at least 5 individual drills at full size and confirm the drawn reading matches the JSON.
4. `ruff check img/<family>.py` clean.

## Return
Script path, list of images (name → one-line description), the answers JSON path, any `[VERIFY]` items,
and the contact sheet path.
