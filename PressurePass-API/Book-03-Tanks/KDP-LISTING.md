# KDP LISTING — API 653 Exam Prep 2026-2027

**PressurePass Series · Book 3 of 3 (FINAL)** · Pen name: **Cole Brandt**

> Paste-ready metadata for KDP. **Scaffold only (Task 2 of the implementation plan) — no
> manuscript exists yet.** Item count is based on `CONTENT-OUTLINE.md`'s question-budget table
> (745 items: 685 MCQs + 60 flashcards). Confirm exact count against the finished interior
> before upload. Keep the API/ASME non-affiliation language — the account is under elevated
> scrutiny; one more strike = termination. Every paragraph/table/annex/article **location**
> cited anywhere in the interior is `[VERIFY]`-gated in `SME-PUNCHLIST.md` and must clear,
> along with **Gate 0** (effectivity-sheet re-check), before this listing goes live.
>
> **Deliberate title parity (NOT Book 2's split):** the internal PDF/EPUB metadata constant in
> `generate_book.py` is `TITLE = "API 653 Exam Prep 2026-2027"`. The **KDP listing title below
> is the identical string.** Book 2 used a longer, different marketing title ("API 570 Exam
> Study Guide 2026-2027") than its internal constant — KDP rejected that mismatch on a prior
> submission and required the listing title to match the cover exactly. Book 3 applies that
> lesson directly: **do not** create a second, longer marketing title, and **do not** use the
> word "Study Guide" anywhere the title is asserted as the book's title.

---

## Title & subtitle (KDP fields)

**Title (must match the cover exactly):**
```
API 653 Exam Prep 2026-2027
```

**Subtitle:**
```
Aboveground Storage Tank Inspector — 685 Practice Questions, Calculation Workshop & 2 Simulated Exams
```
*(Seeded verbatim from the implementation plan and design doc §7. Revisit character count and
keyword mix once the interior is finalized — run the same competitive re-check both Books 1
and 2 went through before final upload.)*

---

## Author

```
Cole Brandt
```
*(Same pen name as Books 1–2 and the WeldPass CWI series — deliberate; heavy CWI ↔ API
510/570/653 audience overlap enables cross-sell in every direction. Keep identical across all
PressurePass books.)*

---

## The hook (lead every description/ad with this)

Most candidates who fail the API 653 exam don't fail on theory — they fail on the clock. The
exam is structured as a 7.5-hour, 170-question test split into a closed-book half and an
open-book half where the reference standards are handed to you on-screen at Prometric — you
can't bring tabbed hard copies. It rewards three skills: **navigate** the reference stack fast,
**calculate** correctly under the clock, and only then can you **pass**. This guide is built
around exactly that model — nothing else on the shelf leads with it.

*(Do NOT assert a specific pass-rate figure anywhere in this listing or the book — API does not
publish official pass rates, a posture Books 1 and 2 both settled on after correction.
`SME-PUNCHLIST.md` row 4 tracks this explicitly as Cleared = No; keep any pass-rate framing
non-numeric, e.g. "a meaningful share of candidates do not pass on a given sitting," if
mentioned at all.)*

---

## 7 Keywords (KDP keyword slots — all `[VERIFY market]`; live-autocomplete check pending)

**Strategy (mirrors Books 1–2's finalized approach):** KDP already indexes every word in the
title/subtitle ("API 653", "exam prep", "aboveground storage tank inspector", "practice
questions", "calculation workshop", "simulated exams"), so a keyword slot that repeats those
words is wasted. The set below uses complementary long-tail phrases that (a) use words NOT
already in the title/subtitle, (b) capture buyer intent, and (c) own this book's
differentiators (the settlement/fill-height calculation angle, the API 650 design-code tie, and
the sister-cert audience).

1. `api 653 practice test questions and answers` `[VERIFY market]` — "practice test"/"answers"
   are the buyer's search words and are NOT in the title (title says "practice questions")
2. `aboveground storage tank inspection` `[VERIFY market]` — API 653's actual subject line,
   verbatim buyer intent, zero title-phrase overlap
3. `api 650 welded steel tanks exam` `[VERIFY market]` — the in-scope tank design/construction
   code; high-intent, 653-specific, and rarely targeted by clone listings
4. `tank settlement evaluation` `[VERIFY market]` — owns the book's signature tank-unique
   calculation-bench differentiator (cosine-curve/edge settlement) with a long-tail no
   competitor targets
5. `api 510 570 inspector study` `[VERIFY market]` — series-adjacency capture (candidates
   researching one API fixed-equipment cert commonly research the sister certs)
6. `tank shell corrosion remaining life` `[VERIFY market]` — owns the metal-loss/remaining-life
   calculation-bench differentiator with a long-tail no competitor targets
7. `api icp authorized tank inspector` `[VERIFY market]` — API's own program vocabulary
   ("ICP", "authorized tank inspector"); precise-intent, low competition

**Before locking (user, at upload — live-data steps I cannot do here):** type each phrase into the
live KDP keyword box and keep the strongest autocomplete variant; drop any slot KDP flags or that
shows near-zero volume; run a competitive re-check of the live API 653 shelf (mirroring Books
1–2's competitive-recheck method) — if it is saturated with raw question-count claims the way
the API 510/570 shelves were, keep this set's intent-based angle. Never imply API/ASME/ASM
endorsement in any slot.

---

## Categories — seeded, both `[VERIFY]`

1. **Test Preparation** `[VERIFY]`
2. **Engineering › Industrial/Petrochemical** `[VERIFY]`

*Seeded verbatim from the implementation plan and design doc §7. Confirm both are live,
correctly-named Amazon browse nodes at upload time (Books 1–2's category picks each required a
live-node confirmation pass before finalizing — see `Book-01-Vessels/KDP-LISTING.md` and
`Book-02-Piping/KDP-LISTING.md` Categories sections for the confirmation method) and check
whether a third backup slot is available, matching the sister books' pattern of requesting up
to 3 categories.*

---

## Description (book description field — KDP accepts light HTML; keep ≤4000 characters)

```html
<h2>Most candidates don't fail on theory. They fail on the clock.</h2>

<p>The API 653 Aboveground Storage Tank Inspector exam is a 7.5-hour, 170-question test split
into a 110-question closed-book half and a 60-question open-book half — and for the open-book
half, the reference standards are handed to you on-screen at Prometric. You can't bring tabbed
hard copies. The exam isn't really testing what you've memorized; it's testing whether you can
find the right paragraph, table, or annex fast, apply it correctly, and get the calculation
right the first time. This guide teaches you to <b>navigate</b> the reference stack,
<b>calculate</b> correctly under the clock, and only then <b>pass</b> — nothing else on the
shelf is built around that model.</p>

<p><b>Inside this 2026-2027 edition:</b></p>
<ul>
<li><b>A full calculation workshop</b> — nine worked "stations": metal loss and remaining life,
joint efficiency, the signature maximum-fill-height calculation, weld sizing, hot tapping,
settlement evaluation, settlement measurement points, impact-test exemption, and existing shell
minimum thickness — every problem self-contained and worked step-by-step in <b>both US
customary and SI units</b>. No competitor walks through calculations station by station.</li>
<li><b>Navigation maps for all ten reference documents</b> (API 653, API 650, API RP
571/575/576/577/651/652, ASME Section V, ASME Section IX) plus timed find-the-paragraph drills
— because the open-book half is a timed lookup test, not a memory test, and no competing title
trains that skill.</li>
<li><b>2 full-length timed simulated exams that mirror exam day exactly</b> — a 110-question
closed-book sim (2.75 h) and a 60-question open-book sim (3.75 h), matching the real
170-question / 7.5-hour split.</li>
<li><b>An original "PressurePass Practice Tank File"</b> — an invented aboveground storage tank
with its own shell-course data, thickness readings, and settlement survey, so you rehearse
every calculation on realistic numbers before touching a real tank record.</li>
<li><b>745 practice items</b> — 685 MCQs plus 60 flashcards — spanning the closed-book code
core, repair/alteration/reconstruction authority, all 10 tested tank damage mechanisms, AST
inspection practice, cathodic protection, tank-bottom linings, welding, the WPS/PQR/WPQ review
workshop, and NDE methods, each with a one-line answer explanation.</li>
<li><b>A rapid-fire recall drill</b>, a glossary, and a formula/unit-conversion card.</li>
</ul>

<p>Written in clear, no-nonsense language for working tank inspectors, NDE technicians, and
engineers preparing for the API 653 exam — and anyone who learns better from a repeatable
navigate-and-calculate method than dense reference text.</p>

<p><b>Why a focused, single-cert guide instead of an all-in-one reference?</b> The standard
industry handbook covering API 510, 570, and 653 together runs 800+ pages and a $170+ list
price — comprehensive, but built for the shelf, not the clock. This guide covers exactly one
exam, in exam-day order, built to be drilled cover to cover before your test date.</p>

<p><b>Book 3 of the PressurePass series — the final book.</b> Book 1 (API 510 — Pressure Vessel
Inspector) and Book 2 (API 570 — Piping Inspector) are both available now; together the three
books cover the complete API fixed-equipment inspector set. Pairs with the WeldPass CWI
Study Series.</p>

<p><i>This book is an independent study aid. It is not affiliated with, authorized by,
endorsed by, or sponsored by the American Petroleum Institute (API), ASME, or ASM
International. "API 653" is used nominatively only to identify the certification exam this
guide prepares readers for. This book does not reproduce any text from API 653, API 650, API RP
571/575/576/577/651/652, ASME Section V, or ASME Section IX — every drill teaches by paragraph,
table, and annex location and topic only. Always consult the current official publications and
API for current exam requirements.</i></p>
```

*(Description length check: draft body above is trimmed to well under 4000 characters — Book
2's earlier draft ran over that limit and had to be trimmed; keep this one at its current length
rather than adding further bullets or a longer disclaimer.)*

---

## A+ Content / Author Central bio / series fields (brief)

- **Author Central bio (Cole Brandt):** Same posture as Books 1–2 and WeldPass — Cole Brandt is
  an **exam-prep author and researcher**, not a certified inspector. Do not invent credentials
  (no "API 653 certified," no claimed field experience). Safe framing: *"Cole Brandt writes
  exam-prep guides for technical certification exams, including the PressurePass series (API
  inspector certifications) and the WeldPass series (AWS/CWI welding inspector certification).
  His guides are built around the actual exam-day structure — closed-book and open-book, timed
  — rather than generic review material."*
- **KDP "Series" field:** Set Series = `PressurePass`, this book = **Book 3**. Keeps Book 1
  (API 510) and Book 2 (API 570) auto-linked on the product page, matching the sister books'
  series-field precedent. This completes the three-book series.
- **Cross-sell hook to Books 1–2 (back-sell) and WeldPass (A+ Content module or end-of-book
  back-matter, not paid ad copy):** *"Already hold or working toward API 510 or API 570?
  PressurePass Books 1 and 2 use the same navigate-and-calculate method. Also preparing for your
  CWI? PressurePass pairs with the WeldPass CWI Study Series — heavy audience overlap between
  welding inspectors and API fixed-equipment inspectors."* Do not duplicate the full pitch in
  both the A+ module and the description.

---

## Pricing

| Format | List price | Notes |
|--------|-----------|-------|
| Paperback | **$41.99** | Premium-flagship posture; matches Books 1–2's $41.99; revisit if final page count shifts materially |
| Kindle eBook | **$9.99** | 70% royalty band; enroll in **KDP Select** for KU page reads |

*Print cost depends on final page count — recompute before launch.*

---

## Trademark & non-affiliation disclaimer (repeat in front matter, description, and back cover)

> This book is an independent study aid. It is not affiliated with, authorized by, endorsed
> by, or sponsored by the American Petroleum Institute (API), ASME, or ASM International.
> "API 653" and any other API/ASME mark referenced in this book are used **nominatively only**
> — to identify the certification exam and the standards this guide helps readers prepare
> for — and imply no endorsement or affiliation. This book contains **no text** reproduced
> from API 653, API Standard 650, API RP 571, API RP 575, API RP 576, API RP 577, API RP 651,
> API RP 652, ASME BPVC Section V, or ASME BPVC Section IX. Readers must consult the current
> official editions of these publications, per the applicable API Publications Effectivity
> Sheet, when preparing for the actual exam.

---

## Pre-upload checklist (do NOT skip — fragile account)

- [ ] **Gate 0 cleared** — manuscript reconciled against the current API 653 Publications
      Effectivity Sheet (no newer sheet has superseded the March/July/November 2026 one) — see
      `SME-PUNCHLIST.md` row 0
- [ ] **All `[VERIFY]` tags resolved** in manuscript (`SME-PUNCHLIST.md` fully cleared) —
      paragraph/table/annex/article **locations** in Ch 13 and both sim exams are the
      make-or-break accuracy items; do not skip these
- [ ] **Keywords/categories finalized** — re-verify all 7 keywords against live KDP autocomplete
      and confirm both category leaf names (plus a possible 3rd backup slot) in the live KDP
      picker at upload time; run a competitive re-check before locking (see keyword section
      note above)
- [ ] **Never assert a specific pass-rate figure as fact** anywhere in this listing — see the
      hook section note and `SME-PUNCHLIST.md` row 4
- [ ] **Cover:** composited (text-free tank-farm/storage-tank photo + code-generated text), pen
      name Cole Brandt, series identity consistent with Books 1–2 (cinematic trade-cover style,
      Montserrat type) but a **storage-tank photo** distinct from the sister books' vessel/pipe
      images, series footer reads "BOOK 3" — no baked AI text, crisp at KDP-required resolution;
      barcode corner clear; spine reads "API 653 STORAGE TANK INSPECTOR"
- [ ] Interior final: PDF + EPUB + DOCX built; cover spine recomputed to final page count
- [ ] EPUB built with cover image embedded (renamed to SLUG before EPUB build)
- [ ] API, ASME, and ASM International non-affiliation disclaimers present in front matter,
      description, and (if space) back cover
- [ ] No API 653 / API 650 / API RP 571/575/576/577/651/652 / ASME V/IX text reproduced
      anywhere — whole-manuscript copyright scan clean, including zero real joint-efficiency,
      allowable-stress, or settlement-acceptance table values
- [ ] Pen name consistent: Cole Brandt (matches Books 1–2 + WeldPass namespace)
- [ ] Description, keywords, and categories entered exactly as finalized (this scaffold is a
      Task 2 starting point, not the final upload copy)
- [ ] Page count and item count in subtitle/description verified against the built interior
- [ ] Confirm the KDP listing title (`API 653 Exam Prep 2026-2027`) is IDENTICAL to the cover
      title and to the internal `generate_book.py` TITLE constant — unlike Book 2, there is
      deliberately **no second, longer marketing title** for this book, and the word "Study
      Guide" must not appear anywhere the title is asserted
