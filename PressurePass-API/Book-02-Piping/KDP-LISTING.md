# KDP LISTING — API 570 Exam Study Guide 2026-2027

**PressurePass Series · Book 2 of 3** · Pen name: **Cole Brandt**

> Paste-ready metadata for KDP. **Scaffold only (Task 2 of the implementation plan) — no
> manuscript exists yet.** Item count is based on `CONTENT-OUTLINE.md`'s question-budget table
> (745 items: 685 MCQs + 60 flashcards). Confirm exact count against the finished interior
> before upload. Keep the API/ASME non-affiliation language — the account is under elevated
> scrutiny; one more strike = termination. Every paragraph/table/article **location** cited
> anywhere in the interior is `[VERIFY]`-gated in `SME-PUNCHLIST.md` and must clear, along with
> **Gate 0** (effectivity-sheet re-check), before this listing goes live.
>
> **Note the deliberate title split:** the internal PDF/EPUB metadata constant in
> `generate_book.py` is `TITLE = "API 570 Exam Prep 2026-2027"`. The **marketing title** below
> is the longer, KDP-facing form, `"API 570 Exam Study Guide 2026-2027"`. These are
> intentionally different strings — exactly the same pattern Book 1 uses — do not make them
> match.

---

## Title & subtitle (KDP fields)

**Title:**
```
API 570 Exam Study Guide 2026-2027
```

**Subtitle:**
```
Piping Inspector Certification Prep — 685 Practice Questions, Calculation Workshop,
Closed-Book & Open-Book Practice Exams
```
*(Seeded verbatim from the implementation plan. Revisit character count and keyword mix once
the interior is finalized — Book 1's subtitle went through a 2026-07-13 repositioning pass
after a competitive re-check; run the same market re-check for Book 2 before final upload.)*

---

## Author

```
Cole Brandt
```
*(Same pen name as Book 1 and the WeldPass CWI series — deliberate; heavy CWI ↔ API
510/570 audience overlap enables cross-sell in every direction. Keep identical across all
PressurePass books.)*

---

## The hook (lead every description/ad with this)

Most candidates who fail the API 570 exam don't fail on theory — they fail on the clock. The
exam is structured as a 7.5-hour, 170-question test split into a closed-book half and an
open-book half where the reference standards are handed to you on-screen at Prometric — you
can't bring tabbed hard copies. It rewards three skills: **navigate** the reference stack fast,
**calculate** correctly under the clock, and only then can you **pass**. This guide is built
around exactly that model — nothing else on the shelf leads with it.

*(Do NOT assert a specific pass-rate figure anywhere in this listing or the book — API does not
publish official pass rates, and Book 1 was corrected 2026-07-13 after asserting an unverified
range. `SME-PUNCHLIST.md` row 4 tracks this explicitly as Cleared = No; keep any pass-rate
framing non-numeric, e.g. "a meaningful share of candidates do not pass on a given sitting," if
mentioned at all.)*

---

## 7 Keywords (KDP keyword slots — refined crowd-beating set; live-autocomplete check pending)

**Strategy (mirrors WeldPass Book 3's finalized approach):** KDP already indexes every word in
the title/subtitle ("API 570", "exam", "study guide", "piping inspector", "certification",
"practice questions", "calculation", "closed-book", "open-book"), so a keyword slot that repeats
those words is wasted. The seed set repeated three of them (`api 570 study guide`, `api 570 exam
prep`, `piping inspector certification`) — replaced below with complementary long-tail phrases
that (a) use words NOT already in the title, (b) capture buyer intent the clone-mill listings
ignore, and (c) own this book's differentiators (the open-book code-navigation + calculation
angle, the ASME B31.3 design-code tie, and the sister-cert audience).

1. `api 570 practice test questions and answers` — "practice test"/"answers" are the buyer's
   search words and are NOT in the title (title says "practice questions")
2. `asme b31.3 process piping exam` — the in-scope design code; high-intent, 570-specific, and
   almost never targeted by clone listings
3. `in-service piping inspection rating repair` — API 570's actual subject line, verbatim buyer
   intent, zero title overlap
4. `fixed equipment inspector certification prep` — the occupational category that spans the
   whole API series; captures cross-cert searchers
5. `api 510 653 inspector study` — series-adjacency capture (both sister certs share this
   audience; candidates researching one API fixed-equipment cert commonly research the others)
6. `pipe corrosion rate remaining life calculation` — owns the calculation-bench differentiator
   with a long-tail no competitor targets
7. `api icp authorized piping inspector` — API's own program vocabulary ("ICP", "authorized
   piping inspector"); precise-intent, low competition

**Before locking (user, at upload — live-data steps I cannot do here):** type each phrase into the
live KDP keyword box and keep the strongest autocomplete variant; drop any slot KDP flags or that
shows near-zero volume; run a competitive re-check of the live API 570 shelf (mirroring Book 1's
`pp-competitive-recheck.md`) — if it is saturated with raw question-count claims like Book 1's
shelf was, keep this set's intent-based angle. Never imply API/ASME/ASM endorsement in any slot.

---

## Categories — seeded, both `[VERIFY]`

1. **Technology & Engineering › Industrial Technology** `[VERIFY]`
2. **Study Aids › Professional & Career Exams** `[VERIFY]`

*Seeded verbatim from the implementation plan. Confirm both are live, correctly-named Amazon
browse nodes at upload time (Book 1's category picks required a live-node confirmation pass
before finalizing — see `PressurePass-API/Book-01-Vessels/KDP-LISTING.md` Categories section
for the confirmation method) and check whether a third backup slot is available, matching
Book 1's pattern of requesting up to 3 categories.*

---

## Description (book description field — KDP accepts light HTML)

```html
<h2>Most candidates don't fail on theory. They fail on the clock.</h2>

<p>The API 570 Piping Inspector exam is a 7.5-hour, 170-question test split into a
110-question closed-book half and a 60-question open-book half — and for the open-book half,
the reference standards are handed to you on-screen at Prometric. You can't bring tabbed hard
copies. That means the exam isn't really testing what you've memorized; it's testing whether
you can find the right paragraph or table fast, apply it correctly, and get the calculation
right the first time. Most study guides hand you a question bank and hope you absorb the math
along the way. This one teaches you to <b>navigate</b> the reference stack, <b>calculate</b>
correctly under the clock, and only then <b>pass</b> — nothing else on the shelf is built
around that model.</p>

<p><b>Inside this 2026-2027 edition:</b></p>
<ul>
<li><b>A full calculation workshop</b> — nine worked "stations" covering corrosion rate and
remaining life, weld-joint and casting quality factors, pipe minimum-thickness and corroded
MAWP, pressure-test calculations, impact-exemption logic, preheat/PWHT determination, thermal
expansion, flange working-pressure and hydrotest-pressure selection, and permanent-blank
thickness — every problem fully self-contained, worked step-by-step in <b>both US customary
and SI units</b>. No competitor walks through calculations station by station; most just list
calculation topics as bullet points.</li>
<li><b>Navigation maps for all eleven reference documents</b> (API 570, API RP
571/574/576/577/578, ASME Section V, ASME Section IX, ASME B16.5, ASME B31.3, ASME PCC-2) plus
timed find-the-paragraph drills — because the open-book half is a timed lookup test on
documents supplied to you on-screen, not a memory test, and no competing title trains that
skill at all.</li>
<li><b>2 full-length timed simulated exams that mirror exam day exactly</b> — a 110-question
closed-book sim (2.75 h) and a 60-question open-book sim (3.75 h), matching the real
170-question / 7.5-hour split. Competitors offer generic "practice tests"; none replicate the
actual closed-book/open-book structure.</li>
<li><b>An original "PressurePass Practice Piping Circuit File"</b> — an invented plant with its
own piping-circuit data sheets, thickness-survey history, injection points, deadlegs, and
soil-to-air interfaces — plus a wholly original <b>"PressurePass Practice Flange Table"</b> for
flange-rating drills, so you can rehearse every calculation on realistic numbers before you
touch a real piping record.</li>
<li><b>745 practice items</b> — 685 multiple-choice questions plus 60 flashcards — spanning the
closed-book code core, all 15 tested piping damage mechanisms, pressure-relief devices, welding
for inspectors, the WPS/PQR/WPQ review workshop, NDE methods, material verification, and
repair/alteration/rerating authority, each with a clear, one-line answer explanation.</li>
<li><b>A rapid-fire last-night recall drill</b>, a glossary, and a formula/unit-conversion
quick-reference card.</li>
</ul>

<p>Written in clear, no-nonsense language for working inspectors, NDE technicians, and
engineers preparing for the API 570 certification exam — and anyone who learns better from a
repeatable navigate-and-calculate method than from dense reference text.</p>

<p><b>Why a focused, single-cert guide instead of an all-in-one reference?</b> The standard
industry handbook covering API 510, 570, and 653 together runs 800+ pages and a $170+ list
price — comprehensive, but built for the shelf, not the clock. This guide covers exactly one
exam, in exam-day order, so every page is something you'll actually be tested on next — built
to be drilled cover to cover in the weeks before your test date, not referenced for years
after.</p>

<p><b>Book 2 of the PressurePass series.</b> Book 1 (API 510 — Pressure Vessel Inspector) is
available now; Book 3 (API 653 — Aboveground Storage Tank Inspector) is coming next in the same
format. Pairs naturally with the WeldPass CWI Study Series for readers who hold or are pursuing
both certifications.</p>

<p><i>This book is an independent study aid. It is not affiliated with, authorized by,
endorsed by, or sponsored by the American Petroleum Institute (API), ASME, or ASM
International. "API 570" is used nominatively only to identify the certification exam this
guide prepares readers for. This book does not reproduce any text from API 570, API RP
571/574/576/577/578, ASME Section V, ASME Section IX, ASME B16.5, ASME B31.3, or ASME PCC-2 —
every drill teaches by paragraph, table, and article location and topic only. Always consult
the current official publications and API for current exam requirements.</i></p>
```

---

## A+ Content / Author Central bio / series fields (brief)

- **Author Central bio (Cole Brandt):** Same posture as Book 1 and WeldPass — Cole Brandt is an
  **exam-prep author and researcher**, not a certified inspector. Do not invent credentials (no
  "API 570 certified," no claimed field experience). Safe framing: *"Cole Brandt writes
  exam-prep guides for technical certification exams, including the PressurePass series (API
  inspector certifications) and the WeldPass series (AWS/CWI welding inspector certification).
  His guides are built around the actual exam-day structure — closed-book and open-book, timed
  — rather than generic review material."*
- **KDP "Series" field:** Set Series = `PressurePass`, this book = **Book 2**. Keeps Book 1
  (API 510) and Book 3 (API 653) auto-linked on the product page, matching Book 1's
  series-field precedent.
- **Cross-sell hook to Book 1 (back-sell) and WeldPass (A+ Content module or end-of-book
  back-matter, not paid ad copy):** *"Already hold or working toward API 510? PressurePass Book
  1 (Pressure Vessel Inspector) uses the same navigate-and-calculate method. Also preparing for
  your CWI? PressurePass pairs with the WeldPass CWI Study Series — heavy audience overlap
  between welding inspectors and API fixed-equipment inspectors."* Do not duplicate the full
  pitch in both the A+ module and the description.

---

## Pricing

| Format | List price | Notes |
|--------|-----------|-------|
| Paperback | **$41.99** | Premium-flagship posture; anchored against the ASME combo incumbent ($179 list) and matches Book 1's $41.99; revisit if final page count shifts materially |
| Kindle eBook | **$9.99** | 70% royalty band; enroll in **KDP Select** for KU page reads |

*Print cost depends on final page count — recompute before launch.*

---

## Trademark & non-affiliation disclaimer (repeat in front matter, description, and back cover)

> This book is an independent study aid. It is not affiliated with, authorized by, endorsed
> by, or sponsored by the American Petroleum Institute (API), ASME, or ASM International.
> "API 570" and any other API/ASME mark referenced in this book are used **nominatively only**
> — to identify the certification exam and the standards this guide helps readers prepare
> for — and imply no endorsement or affiliation. This book contains **no text** reproduced
> from API 570, API RP 571, API RP 574, API RP 576, API RP 577, API RP 578, ASME BPVC Section
> V, ASME BPVC Section IX, ASME B16.5, ASME B31.3, or ASME PCC-2. Readers must consult the
> current official editions of these publications, per the applicable API Publications
> Effectivity Sheet, when preparing for the actual exam.

---

## Pre-upload checklist (do NOT skip — fragile account)

- [ ] **Gate 0 cleared** — manuscript reconciled against the current API 570 Publications
      Effectivity Sheet (no newer sheet has superseded the Feb/Jun/Oct 2026 one) — see
      `SME-PUNCHLIST.md` row 0
- [ ] **All `[VERIFY]` tags resolved** in manuscript (`SME-PUNCHLIST.md` fully cleared) —
      paragraph/table/article **locations** in Ch 13 and both sim exams are the make-or-break
      accuracy items; do not skip these
- [ ] **Keywords/categories finalized** — re-verify all 7 keywords against live KDP autocomplete
      and confirm both category leaf names (plus a possible 3rd backup slot) in the live KDP
      picker at upload time; run a competitive re-check before locking (see keyword section
      note above)
- [ ] **Never assert a specific pass-rate figure as fact** anywhere in this listing — see the
      hook section note and `SME-PUNCHLIST.md` row 4
- [ ] **Cover:** composited (text-free refinery/piping photo + code-generated text), pen name
      Cole Brandt, series identity consistent with Book 1 (safety-orange + charcoal/steel) but
      a **piping/refinery pipe-rack photo** distinct from Book 1's vessel image, series footer
      reads "BOOK 2" — no baked AI text, crisp at KDP-required resolution; barcode corner clear
- [ ] Interior final: PDF + EPUB + DOCX built; cover spine recomputed to final page count
- [ ] EPUB built with cover image embedded (renamed to SLUG before EPUB build)
- [ ] API, ASME, and ASM International non-affiliation disclaimers present in front matter,
      description, and (if space) back cover
- [ ] No API 570 / API RP 571/574/576/577/578 / ASME V/IX / ASME B16.5 / ASME B31.3 / ASME
      PCC-2 text reproduced anywhere — whole-manuscript copyright scan clean, including zero
      real B16.5 rating values or B31.3 stress values
- [ ] Pen name consistent: Cole Brandt (matches Book 1 + WeldPass namespace)
- [ ] Description, keywords, and categories entered exactly as finalized (this scaffold is a
      Task 2 starting point, not the final upload copy)
- [ ] Page count and item count in subtitle/description verified against the built interior
- [ ] Confirm marketing title (`API 570 Exam Study Guide 2026-2027`) is used for the KDP
      listing, NOT the internal `generate_book.py` TITLE constant (`API 570 Exam Prep
      2026-2027`) — the two are deliberately different strings
