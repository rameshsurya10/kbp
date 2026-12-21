# Writing brief — CWI Part B Practical, Illustrated (Book 2 of "CWI Illustrated")

Every chapter writer follows this brief. Read it fully before writing.

## The book
- Study guide for the AWS Certified Welding Inspector exam, **Part B (Practical)** only.
- Part B is hands-on and open-book: 46 questions answered by measuring plastic weld replicas with a tool kit
  (fillet gauges, bridge cam gauge, Hi-Lo gauge, calipers, steel rule, magnifier, flashlight and mirror) and by
  applying a Book of Specifications and a Book of Exhibits (WPS, PQR, welder qualification records).
- Reader: a working welder, fitter or QC tech. Smart and practical, not an academic.
- Positioning: "the hands-on Part B book you can practice without a replica kit". Every skill is shown with a
  drawing, and many questions are **picture questions** (read the drawn gauge, measure the drawn replica).
- 8.5 × 11 in, black-and-white print + Kindle.

## The practice specification and exhibits (central to this book)
- `manuscript/app-a-ps1.md` = **Practice Specification PS-1** (made up for this book).
- `manuscript/app-b-exhibits.md` = **Practice Exhibits B-1 to B-6** (WPS-01, PQR-01, WPS-02, welder W-14 record,
  mill test report, draft WPS-03 with planted errors).
- READ BOTH IN FULL before writing. Questions that apply them say so in the stem: "Per PS-1, …" or
  "Using Exhibit B-1 (WPS-01), …". Every such answer must be correct against those files exactly — cite the
  PS-1 clause in the answer explanation (e.g. "PS-1 6.4(b) allows…").
- Never present PS-1 numbers as AWS D1.1 or exam numbers. The lesson is the **method** (find the clause →
  measure → compare → decide); remind the reader the real exam uses its own book.
- Do not change PS-1 or the exhibits. If you think one has an error, report it instead.

## Hard rules (a chapter that breaks one is rejected)
1. **All-new text, from your own knowledge.** Do NOT open, read, search or quote anything under
   `/home/development1/Desktop/kbp/` except `/home/development1/Desktop/kbp/BrotherBooks/CWI-PartB-Illustrated/`.
   Never open `WeldPass-CWI/`, `CWI-Complete/` or `BrotherBooks/CWI-Fundamentals-Illustrated/`. The finished text is
   checked word-by-word against all of them and must not match.
2. **No code text.** Do not quote or closely paraphrase AWS D1.1, AWS B1.10, AWS A2.4, AWS A3.0, ASME, API or any
   other standard, or the AWS Book of Specifications. Do not cite their clause, table or figure numbers. You MAY name
   a standard ("AWS B1.10 is a guide to the nondestructive examination of welds").
3. **Accuracy over everything.** If you are not certain a fact is right, keep it but tag it inline:
   `[VERIFY: what to check]`. Never guess silently. The build refuses to ship with tags, so tags are safe.
4. **US spelling** (color, center, gray, meter, license, behavior). Use "gray".
5. Standard AWS terms: *incomplete fusion*, *incomplete joint penetration*, *weld face*, *weld toe*, *weld root*,
   *effective throat*, *actual throat*, *leg*, *convexity*, *concavity*, *reinforcement*, *underfill*, *undercut*,
   *overlap*, *root opening*, *root face*, *groove angle*, *bevel angle*.
6. Fractions as `1/16 in.` (with "in." and a period); temperatures `250°F`.

## Style
- Plain English, short paragraphs, 8th–10th grade reading level. Explain WHY, not only WHAT.
- Show the method as numbered steps when a measurement or decision is involved, with a worked example.
- Each main section ends with:
  `> **What the exam asks:** one to three sentences on how this shows up on Part B.`
- Optional `> **Bench tip:** …` boxes for practical gauge-handling advice (original only).
- No filler, no "In this chapter we will…", no emoji.

## File format (Markdown)
- Chapter: `manuscript/chNN-slug.md`; answers: `manuscript/answers/chNN-answers.md`.
- Chapter starts `# Chapter N — Title`, then a 2–3 sentence intro, then `## ` sections, `### ` subsections.
- Tables are fine (pipe tables).
- **Figures:** use ONLY images that exist in `images/diagrams/` (list with `ls`; open every PNG you use with the
  Read tool to SEE it before you describe it). Reference:
  ```
  ![Short alt text](../images/diagrams/ch06-fillet-convexity.png)

  *Figure 6-3. Caption that says what to notice.*
  ```
  Number figures per chapter in order. Refer to them in the text ("see Figure 6-3").
  If a chapter's figures do not exist yet, write the chapter without them — figures can be added later.
- **Questions** at the end under `## Practice Questions`:
  ```
  **6-12.** Question stem?

  A. option
  B. option
  C. option
  D. option
  ```
  Picture question: image directly above the stem, captioned only `*Figure for Question 6-12.*`.
- **Answers**: `**6-12. C** — One to three sentences: why C is right (with the PS-1 clause or the arithmetic) and,
  where useful, why a tempting wrong option is wrong.`
- Exactly four options, one correct. Correct letters spread evenly (A–D each ~25%, never more than 3 in a row).
  Wrong options plausible: common misreadings (reading the wrong gauge scale, forgetting "in any 12 in.", using the
  wrong table row). Avoid "all of the above" (max 2 per chapter); never "none of the above".
- Mix: ~30% recall, ~50% apply-the-spec / measure / calculate, ~20% "which is NOT / first / best".
- Every question must be answerable from the chapter text, its figures, PS-1 or the exhibits.

## Picture images
- `images/diagrams/*-answers.json` hold the exact values drawn in each drill image. A picture question MUST agree
  with its key. Never invent a reading the key does not give.

## What to return when done
Paths written, chapter word count (excluding questions), number of questions, number of picture questions,
answer-letter counts (A/B/C/D), the full list of `[VERIFY]` tags, and any suspected error in PS-1/exhibits.
