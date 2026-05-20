# Infographic Prompts — 4 B&W Diagrams

Four functional diagrams used in the body text to make mechanisms visible.
B&W only. Labels must be legible at print size (~4.5 inches wide × varies tall).

Style: clean, technical-but-warm — think a Pollan/Greger book chart, not a textbook.

Save to `illustrations/infographic-NAME.png` (300 DPI).

---

## 1. `illustrations/infographic-alcohol-effects.png` — Alcohol's effects on the body

**Where it appears:** Chapter 3 ("The Science Without the Lecture"), after the two-phase brain section.

**Format:** Full-page width portrait (~4.5 × 6.5 in at 300 DPI).

**Content:** A simple human-figure silhouette (head + torso outline, no detail) with labeled lines pointing to:
- **Brain** — "1st drink: calms alarm system / 2nd drink: dims decision center"
- **Sleep** — "Reduces REM by 30-40% (Ebrahim 2013)"
- **Stomach** — "Irritation, inflammation"
- **Liver** — "Processes ~1 drink/hour"
- **Heart** — "Raises resting heart rate by 5-10 bpm"
- **Anxiety baseline** — "Rises with regular use (Anker & Kushner 2019)"

**Prompt to use (DALL-E 3 / Midjourney):**

```
Minimalist B&W infographic diagram showing a simple human silhouette
(head and torso only, no facial detail, no body detail — just outline)
in the center, with thin clean labeled callout lines pointing outward
to six labeled effects. Labels in a clean sans-serif font (Inter style):
Brain, Sleep, Stomach, Liver, Heart, Anxiety baseline. Each label has
a short one-line caption below it. Style: technical but warm,
educational, like a Michael Pollan book diagram or a Bret Victor
infographic. Fine line weight, no shading, transparent background.
Vertical portrait orientation, ~4.5×6.5 aspect. No color, no
photographic elements.
```

**Manual edit needed after generation:** The AI will likely produce close-but-not-quite-right labels. Open the result in Affinity Designer / Figma / Canva and edit the text to match exactly:

- Brain: "1st drink calms alarm system. 2nd drink dims decision center."
- Sleep: "REM reduced 30–40%"
- Stomach: "Irritation, inflammation"
- Liver: "Processes ~1 drink/hour"
- Heart: "Resting heart rate +5–10 bpm"
- Anxiety: "Baseline rises with regular use"

---

## 2. `illustrations/infographic-urge-curve.png` — The urge curve over 30 minutes

**Where it appears:** Chapter 6 ("Riding the Urge"), at the start of the urge-surfing section.

**Format:** Wide landscape (~6 × 3 in).

**Content:** A simple line graph showing urge intensity (Y-axis) vs. time (X-axis, 0 to 30 minutes). The line rises sharply from time 0, peaks around minute 8–10, then gradually descends to near-zero by minute 25–30. Annotated with:
- X-axis: "Time (minutes)" with labels at 0, 10, 20, 30
- Y-axis: "Urge intensity (1–10)"
- Peak callout: "Peak intensity — do NOT decide here"
- Right-side callout: "Most urges have passed by minute 25 if you don't act"

**Prompt to use:**

```
Minimalist B&W line graph infographic, landscape orientation
(~6×3 aspect). Single curved line rising sharply from origin (0,0),
peaking around the 10-minute mark at intensity 9, then gradually
descending to near zero at 30 minutes. Clean sans-serif labels:
X-axis "Time (minutes)" with tick marks at 0, 10, 20, 30. Y-axis
"Urge intensity (1-10)". A small annotation near the peak reading
"Peak intensity — do not decide here." A small annotation on the
right tail reading "Most urges pass by minute 25." Style: clean,
educational, like a Bret Victor diagram. Fine line weight,
no shading, transparent background. No color.
```

**Manual edit needed:** Verify labels are legible at print size. Adjust in Figma if needed.

---

## 3. `illustrations/infographic-halt.png` — The HALT diagnostic

**Where it appears:** Chapter 6, in the HALT (Hungry / Angry / Lonely / Tired) section.

**Format:** Square (~4.5 × 4.5 in).

**Content:** A 2×2 grid (square divided into 4 equal quadrants). Each quadrant labeled with one of the four HALT states + a short question:
- **HUNGRY** — "When did I last eat?"
- **ANGRY / ANXIOUS** — "What's stirred up?"
- **LONELY** — "Who haven't I talked to?"
- **TIRED** — "When did I last rest?"

**Prompt to use:**

```
Minimalist B&W infographic showing a 2×2 grid layout, perfectly square
aspect. Each of the four quadrants contains a single bold sans-serif
word: HUNGRY (top-left), ANGRY/ANXIOUS (top-right), LONELY (bottom-left),
TIRED (bottom-right). Below each word, a short italic sans-serif question
in smaller type. Quadrant separator lines are thin and clean. Style:
clean, educational, like a Pomodoro Technique diagram. Fine line weight,
no shading, transparent background. No color.
```

**Manual edit needed:** Confirm the four questions read exactly:
- "When did I last eat?"
- "What's stirred up?"
- "Who haven't I talked to?"
- "When did I last rest?"

---

## 4. `illustrations/infographic-habit-loop.png` — The alcohol habit loop

**Where it appears:** Chapter 6, in the urge-mechanism section. Also referenced in Chapter 9.

**Format:** Square (~4.5 × 4.5 in).

**Content:** A circular flowchart showing three labeled nodes connected by arrows in a clockwise loop:
- **CUE** (top) — "5 PM, kitchen, end of work day"
- **ROUTINE** (right) — "Pour and drink"
- **REWARD** (bottom-left) — "Relief, transition, taste"
- Back to CUE

Plus a small annotation in the center: "Most drinking is habit loop, not decision."

**Prompt to use:**

```
Minimalist B&W infographic showing three labeled circles connected by
arrows forming a clockwise loop, in a square layout. The three circles
contain (in clean sans-serif): CUE (top circle), ROUTINE (right circle),
REWARD (bottom-left circle). Curved arrows connect each circle to the
next, completing the loop. Below each circle, a short italic example
caption. In the center of the loop, a small italic note in smaller type
reading "Most drinking is habit loop, not decision." Style: clean,
educational, like a Charles Duhigg book diagram. Fine line weight, no
shading, transparent background. No color.
```

**Manual edit needed:** Confirm captions:
- CUE: "5 PM, kitchen, end of work day"
- ROUTINE: "Pour and drink"
- REWARD: "Relief, transition, taste"
- Center: "Most drinking is habit loop, not decision."

---

## Why these 4 specifically

| Diagram | Purpose | Without it, what's lost |
|---|---|---|
| Alcohol effects | Makes Chapter 3 science visual; one image = 1000 words of mechanism | Readers tune out the prose; key claims become invisible |
| Urge curve | Visual proof that urges fade if untreated; reader can SEE the "ride it out" rationale | Urge-surfing reads as abstract advice; the 20–30 minute peak is invisible |
| HALT | Quick-reference card; readers will photograph it and put it on their fridge | The acronym lives only in prose; loses share-ability |
| Habit loop | Makes the cue→routine→reward mechanism visible; Chapter 9's "default" concept builds on this | Reader can't internalize habit-structure thinking; future-default chapter loses its scaffolding |

## Generation workflow

1. Generate each prompt 4 times in your AI tool of choice
2. Pick best version
3. Open in Figma / Affinity Designer / Canva
4. **Edit labels manually** — AI typography is unreliable; type the labels yourself
5. Export as PNG at 300 DPI to the exact filename specified
6. Rebuild: `python3 generate_book.py --pdf` to see them in context

If AI typography keeps failing: use the AI for the shape/silhouette only, no text, then add all labels in your vector editor afterward.
