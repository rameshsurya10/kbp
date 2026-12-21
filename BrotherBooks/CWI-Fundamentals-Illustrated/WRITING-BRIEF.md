# Writing brief — CWI Part A Fundamentals, Illustrated

Every chapter writer follows this brief. Read it fully before writing.

## The book
- Study guide for the AWS Certified Welding Inspector exam, **Part A (Fundamentals)** only.
- Reader: a working welder, fitter or QC tech preparing for the exam. Smart, practical, not an academic.
- Positioning: "the visual Part A book" — every key idea is shown with a figure, and many questions are
  **picture questions** (look at the drawing, answer the question).
- 8.5 × 11 in, black-and-white print + Kindle.

## Hard rules (a chapter that breaks one is rejected)
1. **All-new text, from your own knowledge.** Do NOT open, read, search or quote anything under
   `/home/development1/Desktop/kbp/` except `/home/development1/Desktop/kbp/BrotherBooks/CWI-Fundamentals-Illustrated/`.
   In particular never open `WeldPass-CWI/`, `CWI-Complete/` or any other book folder. The finished text is
   checked word-by-word against those books and must not match them.
2. **No code text.** Do not quote or closely paraphrase AWS D1.1, AWS A2.4, AWS A3.0, ASME, API or any other
   standard. Do not cite clause, table or figure numbers. You MAY name a standard ("AWS A2.4 covers welding
   and NDE symbols") and use its standard terms. For acceptance limits say "the governing code sets the limit"
   rather than giving numbers.
3. **Accuracy over everything.** If you are not certain a fact is right, keep it but tag it inline:
   `[VERIFY: what to check]`. Never guess silently. The build refuses to ship with tags, so tags are safe.
4. **US spelling** (color, center, gray, meter, license, behavior, labor, fiber). Use "gray" in text.
5. Use the standard AWS terms: *incomplete fusion* (not "lack of fusion"), *incomplete joint penetration*,
   *weld face*, *weld root*, *weld toe*, *effective throat*, *groove angle*, *root opening*, *bevel angle*.
   You may mention common shop names once ("sometimes called lack of fusion").

## Style
- Plain English, short paragraphs, 8th–10th grade reading level. Explain WHY, not only WHAT.
- Second person is fine ("you will see…").
- Each main section ends with a box:
  `> **What the exam asks:** one to three sentences on how this topic shows up on the test.`
- Optional memory aids as `> **Memory aid:** …` (original ones only).
- No filler, no "In this chapter we will…" padding, no emoji.

## File format (Markdown)
- Chapter file: `manuscript/chNN-slug.md` (e.g. `manuscript/ch04-symbols.md`).
- Answer file: `manuscript/answers/chNN-answers.md`.
- Chapter starts `# Chapter N — Title`, then a 2–3 sentence intro, then `## ` sections, `### ` subsections.
- **Figures:** use ONLY images that exist in `images/diagrams/` (list them with `ls`; open any PNG with the
  Read tool to SEE it before you describe it — never describe a figure you have not looked at).
  Reference as:
  ```
  ![Short alt text](../images/diagrams/ch06-porosity.png)

  *Figure 6-3. Caption that says what to notice.*
  ```
  Number figures per chapter in order (6-1, 6-2 …). Refer to them in the text ("see Figure 6-3").
- **Questions** go at the end of the chapter under `## Practice Questions`:
  ```
  **4-12.** Question stem?

  A. option
  B. option
  C. option
  D. option
  ```
  Picture question: put the image (with no caption that gives away the answer — caption it
  `*Figure for Question 4-12.*`) directly above the stem.
- **Answers** in the answer file, same numbers:
  `**4-12. C** — One to three sentences explaining why C is right and, where useful, why a tempting wrong
  option is wrong.`
- Exactly four options, one correct. Spread the correct letter evenly (each of A–D about 25%, no letter more
  than 3 times in a row). Wrong options must be plausible (real terms, common mistakes), never jokes.
  Avoid "all of the above" (max 2 per chapter) and never use "none of the above".
- Mix: about 40% recall, 40% understanding/application, 20% "which is NOT / best / first" judgment.
- Questions must be answerable from the chapter's own text and figures.

## Images
- `images/diagrams/` holds all code-drawn figures (the build later swaps in the polished versions from
  `images/diagrams-gpt/` where they exist — always reference the `images/diagrams/` path).
- Answer keys for picture images: `images/diagrams/*-answers.json`. A picture question must agree with its key.
- Any image flagged `[VERIFY]` in an answer key: do not build a question that depends on the flagged detail.

## What to return when done
- Paths written, word count of the chapter text (excluding questions), number of questions,
  number of picture questions, answer-letter counts (A/B/C/D), and the full list of `[VERIFY]` tags.
