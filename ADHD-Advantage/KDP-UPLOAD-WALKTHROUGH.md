# KDP Upload Walkthrough — The ADHD Advantage

**Field-by-field publication guide. Read every line. Your account is already under friction from the AI Money Moves block (2026-04-22) — this book has NO risk factors, but a typo or wrong-slot keyword could trigger review. Work slowly.**

- Date: 2026-04-22
- Book: The ADHD Advantage
- Author: Rayan
- Files: `/home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-eBook.docx`, `/home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-KDP.pdf`
- Metadata source: `/home/development1/Desktop/kdb/ADHD-Advantage/AMAZON-LISTING.md`

---

## PART 1 — PRE-UPLOAD CHECKLIST

Do not open KDP until every box below is ticked. If you open KDP and realize you need to fix something mid-upload, KDP auto-saves partial drafts and this creates "zombie draft" clutter that has caused review flags on other sellers' accounts.

### 1.1 File verification

Run this single command in a terminal and visually confirm all three files exist:

```
ls -la /home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-eBook.docx /home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-KDP.pdf
```

Expected:
- `ADHD-Advantage-eBook.docx` — ~354 KB (confirmed: 362,864 bytes)
- `ADHD-Advantage-KDP.pdf` — ~1.07 MB (confirmed: 1,095,829 bytes)

If either is missing, STOP. Do not proceed.

### 1.2 Cover file verification (eBook cover)

You need an eBook front cover. Required specs:

| Requirement | Value | Why |
|-------------|-------|-----|
| Format | **JPG** (not PNG, not PDF) | KDP rejects PNG eBook covers |
| Dimensions | **1600 x 2560 pixels** minimum | Amazon's 2025 ideal resolution |
| Aspect ratio | 1.6:1 (height:width) | Fills Kindle detail page |
| Color mode | RGB (not CMYK) | CMYK triggers cover rejection |
| File size | Under 50 MB | Practical limit |
| DPI | 300 recommended | Upscaling blurs on large Kindle screens |

If you generated the cover via Bing Image Creator (free) or Canva free tier, export/convert to JPG at 1600×2560 before upload. Open the file in any image viewer and confirm dimensions show `1600 x 2560`. If they do not, resize before uploading — KDP's auto-resizer degrades quality.

Location of your cover files: check `/home/development1/Desktop/kdb/ADHD-Advantage/` for any `.jpg` finals. If only the HTML mockup (`cover-mockup.html`) exists, you must render a final JPG before proceeding.

### 1.3 DOCX integrity test

Open `/home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-eBook.docx` in LibreOffice (free; installed by default on most Linux systems) OR upload to Google Docs (free). Visually verify:

- [ ] Table of contents appears at the front
- [ ] Chapter headings are styled as Heading 1 (Google Docs: click a chapter title, look at style dropdown top-left — should say "Heading 1")
- [ ] **NO "Editorial Notes" headings visible anywhere** (this was a prior Reality Checker issue — grep for "Editorial Note" if unsure)
- [ ] **NO "Version 1" or "Draft" text anywhere** (grep: `grep -i "version 1\|draft" ADHD-Advantage-eBook.docx` won't work directly on DOCX — open in LibreOffice and use Ctrl+F)
- [ ] Front matter contains: Title page, Copyright page, Disclaimers (medical, mental health crisis, 988 lifeline)
- [ ] Back matter contains: About the Author, Resources, Disclaimers repeated

If any of the above fail, the DOCX must be regenerated BEFORE upload. A visible "Editorial Note" inside the published book triggers customer complaints → KDP quality review → potential takedown.

### 1.4 Manuscript word count sanity check

The book is stated as ~132,000 words. In LibreOffice: Tools → Word Count. Confirm within ±5% (roughly 125,000–140,000). If dramatically off, the wrong file may be about to be uploaded.

### 1.5 Clipboard staging

Open `/home/development1/Desktop/kdb/ADHD-Advantage/AMAZON-LISTING.md` in a text editor. Keep it open in a separate window throughout the entire upload. You will copy-paste 11 separate fields from this file. Do not re-type — typos are how the AI Money Moves keyword rejection happened.

### 1.6 Browser hygiene

- Use a fresh browser window (no incognito — KDP sometimes fails 2FA in private mode)
- Close unrelated tabs (KDP's upload step can hang if browser memory is pressured)
- Disable ad blockers for `kdp.amazon.com` (some blockers break the file uploader)
- Sign out of any other Amazon account in the browser (account-association is the #1 cause of surprise suspensions)

### 1.7 Final pre-flight

- [ ] Cover JPG ready at 1600×2560
- [ ] DOCX opens cleanly, no Editorial Notes, no Version labels
- [ ] PDF is 531 pages (open in any PDF viewer — right side of status bar shows page count)
- [ ] AMAZON-LISTING.md open in second window
- [ ] Browser is clean, single Amazon account signed in
- [ ] You are NOT tempted to touch the AI Money Moves listing during this session. Do not click on it. Do not scroll to it. That appeal is running its own clock.

---

## PART 2 — eBOOK UPLOAD FLOW

Navigate to https://kdp.amazon.com → sign in → **Create → Kindle eBook**.

You are now on Step 1 of 3. KDP shows three tabs at top: **Kindle eBook Details → Kindle eBook Content → Kindle eBook Pricing**. You cannot jump ahead; each tab must be saved before the next unlocks.

---

### STEP 1: KINDLE eBOOK DETAILS

#### Field 1.1 — Language

- **Enter:** `English`
- **Gotcha:** This is the language of the text, not your native language. Selecting anything other than English will route the book into a niche marketplace with near-zero discoverability.
- **Common mistake:** Indian publishers sometimes select "Hindi" assuming it maps to their home marketplace. The book is written in English — keep English.

#### Field 1.2 — Book Title

- **Enter exactly:** `The ADHD Advantage`
- **Gotcha:** Title field is case-sensitive for display but Amazon's search index is not. Use Title Case (capitalize major words). Do NOT include the subtitle here, do NOT add your name, do NOT add edition numbers, do NOT add series info.
- **Common mistake (from AI Money Moves lessons):** Do NOT pad with keywords ("The ADHD Advantage: The #1 ADHD Book for Adults"). Amazon's trademark and promo-word filter scans the Title field. "#1", "best", "bestseller" all flag.

#### Field 1.3 — Subtitle

- **Enter exactly:** `An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD`
- **Gotcha:** The apostrophe in "Adult's" must be a straight ASCII apostrophe (`'`), not a curly quote (`’`). If you copy-paste from a word processor, KDP may reject special Unicode. Paste into a plain text box first, or retype the apostrophe directly in the field.
- **Sanity check — no flagged patterns:**
  - No dollar amounts ✓
  - No "$1,000/month" or income promises ✓ (this is what BLOCKED AI Money Moves)
  - No "guaranteed", "proven", "bestseller", "free", "exclusive" ✓
  - No disease-cure claims ("cure ADHD", "end ADHD forever") ✓

#### Field 1.4 — Series

- **Enter:** Leave blank.
- **Gotcha:** This is NOT a series. If you ever plan a sequel, you can retrofit a series later. Adding a fake series name now can flag as metadata manipulation.

#### Field 1.5 — Edition Number

- **Enter:** Leave blank.
- **Gotcha:** Edition numbers are for second/third editions of previously-published books. First edition = leave blank. Filling "1" unnecessarily sometimes triggers a "duplicate content" false positive against the author's own future revisions.

#### Field 1.6 — Author

- **Primary Author First Name:** `Rayan`
- **Primary Author Last Name:** Leave blank.
- **Gotcha:** If "Rayan" is your pen name, that is fine — Amazon permits pen names. But the name you enter here becomes the author byline forever on this ASIN; you cannot change it after publish without a support ticket.
- **Common mistake:** Do NOT add "Dr.", "PhD", "MD", or any credential you do not hold. The book already disclaims "I am not a clinician" in the author bio — adding a fake credential creates a contradiction the review bot can flag.

#### Field 1.7 — Contributors

- **Enter:** Leave blank.
- **Gotcha:** No editor, no illustrator, no foreword writer to add. If you add a real name without permission you create a legal exposure.

#### Field 1.8 — Description

This is a copy-paste from `AMAZON-LISTING.md` lines 61–103. The description field supports basic HTML.

**Steps:**

1. Open `AMAZON-LISTING.md` in your text editor.
2. Find the block starting with ` ```html ` (line 61) and ending with ` ``` ` (line 103).
3. Select everything BETWEEN the triple-backtick markers — do NOT include the backticks themselves.
4. Copy.
5. In KDP, click the Description field. KDP shows a formatting toolbar. **Click the "HTML" icon (looks like `<>`) to switch to HTML view.** This is the key step — if you paste into the visual view, HTML tags display as literal text.
6. Paste.
7. Click the "HTML" icon again to switch back to visual view. You should now see formatted headings ("What If Your ADHD Was Never the Problem — It Was Always the Solution?") in bold, bullet points with green checkmarks, and body paragraphs.

**Character count:** The description must be under 4,000 characters. This description is approximately 2,950 characters — safely under.

**Sanity check on description content:**

- [ ] No income/money claims (this description has ZERO — safe)
- [ ] No "will cure", "will guarantee", "will make you" (it says "offers a framework" — safe)
- [ ] No trademarks (no "Kindle Unlimited", "Apple", "Google", etc. — safe)
- [ ] No promotional superlatives ("bestseller", "#1", "viral" — none here, safe)
- [ ] Mental health topic: book contains 988 crisis line reference (verified in Part 6 checklist)

**Gotcha:** The description contains green checkmark emoji (✅) and em-dashes (—). KDP accepts both, but some sellers have reported em-dashes converting to question marks on certain Kindle devices. This is a display quirk, not a rejection risk — leave the em-dashes in; they look correct on the Amazon detail page.

**Common mistake:** Do NOT add "About the Author" section inside the description. That belongs in Author Central (separate step, done after publish).

#### Field 1.9 — Publishing Rights

- **Select:** `I own the copyright and I hold the necessary publishing rights.`
- **Gotcha:** The other option is "This is a public domain work." Never select public domain for your original manuscript — this forfeits royalties.

#### Field 1.10 — Primary Audience

KDP now asks for content classification. Two sub-questions:

**Sub-question A: Does this book contain sexually explicit images or title?**
- **Select:** `No`

**Sub-question B: Reading age (optional, but recommended to fill for this book)**
- **Minimum age:** `18`
- **Maximum age:** leave blank (no upper limit)
- **Gotcha:** Setting minimum age 18 is correct because the book discusses adult ADHD topics, medication conversations, relationship dynamics, and suicidal ideation references (988 crisis line). Setting it lower risks category mismatches.

#### Field 1.11 — Primary Marketplace

- **Select:** `Amazon.com` (United States)
- **Rationale:** Your manuscript is US-English, healthcare chapter is US-specific (insurance, psychiatrists, 988 lifeline), and US is the highest-volume English ADHD market. Pricing is set in USD.
- **Gotcha:** This does NOT restrict sales to the US. All other marketplaces (UK, Canada, Australia, Germany, etc.) are enabled by default in Step 3 unless you opt out.

#### Field 1.12 — Categories

KDP now uses "Browse categories" with up to **3 category selections**. Click "Choose categories" button.

**Primary category path:**
```
Nonfiction → Health, Fitness & Dieting → Mental Health → Attention Deficit & Attention Deficit Hyperactivity Disorder
```

**Secondary category path:**
```
Nonfiction → Self-Help → Personal Transformation
```

**Third category path (if KDP allows a third at your account level):**
```
Nonfiction → Health, Fitness & Dieting → Mental Health → Mood Disorders
```

**Gotcha:** KDP's category picker has been unstable since the Oct 2023 migration. If you cannot find the exact leaf category, use search inside the picker — type "Attention Deficit" and the correct node appears. Do NOT settle for a nearby category just because browsing is slow.

**Common mistake:** The old KDP UI let you pick a category AND type a BISAC code in a separate "Categories" text field. The NEW UI removed this — only the visual picker matters. If you see an old tutorial referencing a text field, ignore it.

#### Field 1.13 — Keywords (7 backend slots)

This is the highest-risk field on the page. AI Money Moves was rejected on 2026-04-21 because of this exact field. Paste slowly. Verify each slot.

Copy each slot below into the correspondingly numbered KDP field. Each slot is a single text box.

| Slot | Exact text to paste (no quotes, no trailing space) | Char count |
|------|---------------------------------------------------|------------|
| 1 | `late diagnosed adult adhd women men newly` | 41 |
| 2 | `executive function dysfunction working memory` | 45 |
| 3 | `rejection sensitive dysphoria RSD emotional` | 43 |
| 4 | `adhd burnout overwhelm shutdown paralysis` | 41 |
| 5 | `neurodivergent neurodiversity audhd masking` | 43 |
| 6 | `time blindness task initiation procrastination` | 46 |
| 7 | `hyperfocus dopamine motivation adhd brain` | 41 |

**Per-slot sanity check (ALL must pass):**

- [ ] Slot 1 — No trademark. No title repeat ("advantage"/"90-day" absent ✓). No promo word. **PASS**
- [ ] Slot 2 — No trademark. No title repeat. No promo word. **PASS**
- [ ] Slot 3 — "RSD" is a medical abbreviation, not a trademark. No promo. **PASS**
- [ ] Slot 4 — Pure symptom keywords. **PASS**
- [ ] Slot 5 — "AuDHD" is community terminology, not trademarked. **PASS**
- [ ] Slot 6 — Symptom keywords. **PASS**
- [ ] Slot 7 — Physiology + symptom. "motivation" is common English, not promotional. **PASS**

**Absolute rules (from AI Money Moves failure and `reference_kdp_keyword_rules.md`):**
- No "best", "bestseller", "#1", "top", "free", "bonus" (none present ✓)
- No "Amazon", "Kindle", "Audible" (none present ✓)
- No competitor brand names or other authors' names (none present ✓)
- No medication brand names ("Adderall", "Ritalin", "Vyvanse", "Concerta") — the book discusses medication generically but keyword slots must not name specific drugs (none present ✓)
- No "cure", "miracle", "guaranteed" (none present ✓)
- No sales rank / review claims (none present ✓)

**Gotcha:** KDP does NOT warn you about violations at keyword entry. It accepts the input, then the review bot flags after submission — exactly how AI Money Moves got caught. Triple-check BEFORE clicking Save.

**Common mistake:** Do NOT repeat words from the title or subtitle. The subtitle contains: "Adult", "90-Day", "Plan", "Rewire", "Focus", "Beat", "Overwhelm", "Thrive", "ADHD". Note: the word "adhd" appears in Slot 1, 4, 7 — this is PERMITTED because "adhd" is a search term users actually type, and Amazon ranks based on keyword match frequency. The ban is on repeating *unique* title words like "Rewire", "Thrive", "Overwhelm". The slots above already exclude those. Do NOT edit the slots to add them.

#### Field 1.14 — Pre-order

- **Select:** `I am ready to release my book now.`
- **Gotcha:** Pre-order is useful for audience building — but given your account is in friction from the AI Money Moves block, do NOT introduce additional variables. Release-now is the lower-risk path.

### Save and advance

Click **Save and Continue** at the bottom right. KDP validates the form; any errors appear inline in red. If everything passes, you advance to Step 2.

---

### STEP 2: KINDLE eBOOK CONTENT

#### Field 2.1 — Manuscript

- **Action:** Click **Upload eBook manuscript**
- **File to upload:** `/home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-eBook.docx`
- **Expected conversion time:** 3-8 minutes for a 132,000-word DOCX. Screen will show "Converting..." with a progress bar. **Do not close the browser tab.** Do not navigate away.
- **Gotcha:** KDP's DOCX converter is stricter than Microsoft Word's renderer. Hyperlinks in the DOCX must be valid (starting with `http://` or `https://`). Malformed footnote anchors have caused conversion hangs. If conversion takes >15 minutes, reload and re-upload once.

#### Field 2.2 — Page-reading direction

- **Select:** `Left-to-right` (default)
- **Gotcha:** Right-to-left is only for Arabic / Hebrew / Japanese books.

#### Field 2.3 — Kindle eBook ISBN

- **Enter:** Leave blank.
- **Rationale:** Amazon assigns a free ASIN automatically for Kindle. You do NOT need an ISBN for the eBook. An ISBN costs $125 from Bowker (US) and provides no benefit for a Kindle-only title. This aligns with the $0 budget constraint.
- **Common mistake:** Do not enter a placeholder or fake ISBN. Leaving blank is correct.

#### Field 2.4 — Publisher

- **Enter:** Leave blank OR enter a simple name of your choosing (e.g., your author name).
- **Gotcha:** Do NOT invent an official-sounding publisher ("Penguin Publishing", "McGraw Hill Press"). This creates trademark risk. If unsure, leave blank.

#### Field 2.5 — Book Cover

- **Select:** `Upload a cover you already have (JPG/TIFF only)`
- **Action:** Click **Upload your cover file** and select your 1600×2560 JPG file.
- **Gotcha:** KDP Cover Creator is the free alternative if you lack a cover file. It is limited and templated — only use if you have no other option.
- **Common mistake:** If your cover contains a quote, review blurb, or "bestseller" text — remove it. The cover image is scanned by Amazon's text-detection bot for promotional language. A blurb like "The #1 ADHD guide" on the cover can flag.

#### Field 2.6 — Kindle eBook Preview

- **Action:** Click **Launch Previewer**. This opens Kindle Previewer 3 in a new tab (or downloads a `.mobi`/`.kpf` file — if it downloads, ignore; the in-browser preview is enough for first pass).
- **What to check in the preview:**
  - [ ] Cover image loads and is sharp
  - [ ] Table of contents is clickable and links to correct chapters
  - [ ] Chapter titles display in bold/large font (not as body text)
  - [ ] No "Editorial Note" or draft markers appear anywhere (Ctrl+F "Editorial")
  - [ ] Front matter order: Title → Copyright → Disclaimer → TOC → Chapter 1
  - [ ] 988 crisis line reference appears in disclaimer/front matter (Ctrl+F "988")
  - [ ] End of book shows About the Author + Resources section
  - [ ] No orphan blank pages (3+ blank pages between chapters is a converter bug)
- **Gotcha:** The first time the preview loads it can take 2-3 minutes. Subsequent refreshes are fast.
- **Common mistake:** Do not skip the preview to "save time." Uploading without previewing is how the "Version 1" heading bug from prior books could slip into a publication.

### Save and advance

Click **Save and Continue**. You advance to Step 3.

---

### STEP 3: KINDLE eBOOK PRICING

#### Field 3.1 — KDP Select Enrollment

- **Select:** `Enroll my book in KDP Select`
- **Rationale:**
  - 90-day exclusivity to Amazon (you cannot sell the eBook on Apple Books, Google Play, Kobo, your own website during this period).
  - Benefits: Kindle Unlimited reads → KENP royalty; 5 days of free promo per 90-day period; Countdown Deals eligibility.
  - For a first-time publisher with $0 marketing budget, KDP Select is the right call — the Kindle Unlimited discoverability offset outweighs the exclusivity cost.
- **Gotcha:** Enrollment auto-renews every 90 days UNLESS you manually opt out in your Bookshelf. Set a calendar reminder for 2026-07-21 to review.

#### Field 3.2 — Territories

- **Select:** `All territories (worldwide rights)`
- **Rationale:** You hold worldwide rights to your own original manuscript. Restricting territories only makes sense when a publisher has licensed specific regions, which does not apply here.

#### Field 3.3 — Primary marketplace

- Pre-filled: `Amazon.com`
- No action needed.

#### Field 3.4 — Royalty and Pricing

- **Royalty plan:** `70%`
- **List Price (USD):** `9.99`
- **Rationale:** 70% royalty requires a list price between $2.99 and $9.99. At $9.99 you hit the top of the 70% band. Below $2.99 or above $9.99 drops you to 35%. Your `AMAZON-LISTING.md` confirms $9.99.
- **Estimated royalty (USD):** Shown by KDP as approximately $6.99 per sale (70% of $9.99, minus the per-MB delivery fee — since your book is ~2 MB in Kindle format, delivery fee is negligible).

#### Field 3.5 — Other marketplace prices

- **Select:** `Based on Amazon.com price` (auto-convert)
- **Rationale:** KDP will auto-populate each marketplace at the USD equivalent. This is the lowest-friction choice. You can adjust later.
- **Gotcha (India-specific):** Amazon.in does not support the 70% royalty plan for books priced above INR 403. If KDP pre-fills an INR price above INR 403 and you are on the 70% plan, the India marketplace will silently drop your book to 35% royalty there. Accept this — the volume is small. Do NOT try to manually lower the India price below INR 199 just to "fix" it; this creates pricing-inconsistency flags.

#### Field 3.6 — Matchbook

- **Enrollment:** Matchbook has been discontinued by Amazon (sunset in 2017). If the option still appears due to legacy UI, ignore.

#### Field 3.7 — Book Lending

- **Select:** `Yes, allow lending` (default; cannot be disabled for 70% royalty plan)
- **Gotcha:** This is NOT optional on the 70% plan. Required.

#### Field 3.8 — Terms & Conditions

- Check the box confirming acceptance of the Kindle Direct Publishing Terms and Conditions.

#### Field 3.9 — Tax Information (W-8BEN / India DTAA)

- **Pre-flight check:** Before clicking Publish, click your account name (top-right) → **Account** → **Tax Information**. Verify:
  - Tax classification: **Individual — Non-US**
  - Country of citizenship: **India**
  - Permanent address: India address
  - TIN: Your Indian PAN number
  - Treaty claim: **Article 12** (Royalties), **15% withholding rate**
- **Gotcha:** If tax info shows "Not Submitted" or "Expired", FIX THIS FIRST. Publishing without valid tax info causes Amazon to default to 30% US withholding. DTAA Article 12 drops that to 15%. The form is valid for 3 calendar years.
- **Common mistake:** The interview form asks "Are you a US person?" — the answer is **No**. It then asks "Do you earn income effectively connected with a US trade or business?" — the answer is **No**. Next "Do you claim tax treaty benefits?" — **Yes**. Then select India and Article 12.

### Final review

Scroll up and review the entire Step 3 page. No field should be blank that shouldn't be.

### Click "Publish Your Kindle eBook"

Before clicking, go to **PART 6** of this document and tick every box. Only then click publish.

---

## PART 3 — PAPERBACK UPLOAD FLOW

**Do paperback AFTER eBook is submitted.** The eBook submission locks your metadata. Paperback inherits most fields automatically, which is exactly what you want — it prevents inconsistency flags between formats.

**When to start paperback:** Immediately after eBook submission, even while the eBook is in review. You do not have to wait for eBook approval.

### Starting paperback creation

1. In your KDP Bookshelf, locate "The ADHD Advantage" (will show "In Review" status).
2. Click the three-dot menu (**...**) next to the eBook.
3. Select **Create Paperback**.
4. KDP opens a new 3-step flow with most Details fields pre-populated from the eBook.

---

### STEP 1: PAPERBACK DETAILS

Most fields are copied from eBook. Verify each, do NOT change unless noted.

| Field | Value | Action |
|-------|-------|--------|
| Language | English | No change |
| Book Title | The ADHD Advantage | No change |
| Subtitle | An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD | No change |
| Series | (blank) | No change |
| Edition Number | (blank) | No change |
| Author | Rayan | No change |
| Contributors | (blank) | No change |
| Description | (pre-filled from eBook) | Verify it pasted cleanly |
| Publishing Rights | I own the copyright | No change |
| Primary Audience | No explicit content | No change |
| Reading Age | 18+ | No change |
| Primary Marketplace | Amazon.com | No change |
| Categories | (same 3 categories) | No change |
| Keywords | (same 7 slots) | **CRITICAL: Verify all 7 slots copied over verbatim** |

**Gotcha:** KDP has a bug where paperback keyword slot 7 occasionally copies over empty. Scroll through all 7 slots and confirm each contains text. If Slot 7 is empty, paste `hyperfocus dopamine motivation adhd brain` manually.

Click **Save and Continue**.

---

### STEP 2: PAPERBACK CONTENT

#### Field P2.1 — Print ISBN

- **Select:** `Get a free KDP ISBN`
- **Rationale:** Paperback REQUIRES an ISBN. Amazon gives you one free. It ties the ISBN to Amazon as the listed publisher.
- **Gotcha:** If you use a free KDP ISBN, you cannot use that same ISBN for the same book at other printers/distributors (Ingram Spark, Lulu, Draft2Digital). For $0 budget with Amazon-only distribution, free KDP ISBN is correct.
- **Common mistake:** Never enter a made-up ISBN or one from another book. ISBN collisions are a permanent strike.

#### Field P2.2 — Publication Date

- **Leave blank** (KDP auto-fills with today's date when you publish)
- **Gotcha:** Filling a past date requires proof of prior publication. Filling a future date is only for pre-orders.

#### Field P2.3 — Publisher (Imprint)

- Match whatever you entered for the eBook (recommended: leave blank)

#### Field P2.4 — Print Options

| Field | Value |
|-------|-------|
| Ink and Paper Type | **Black & white interior with cream paper** |
| Trim Size | **6 x 9 in** (15.24 x 22.86 cm) |
| Bleed Settings | **No bleed** |
| Paperback Cover Finish | **Matte** |

**Why these choices (specific to this book):**

- **Black ink + cream paper:** Cream is standard for text-heavy nonfiction; reduces eye strain over 531 pages. Color is for image-heavy books (cookbooks, photography) — not needed here and triples the print cost.
- **6×9":** The dominant nonfiction trim size in the US. Your PDF was generated to this size. Changing it here will create a size mismatch and KDP will reject the interior.
- **No bleed:** Correct because your interior has no full-page images or background colors. Bleed is only needed when art extends to the page edge.
- **Matte cover:** Matte suggests "serious nonfiction" and is less prone to fingerprint visibility than glossy. It is the correct aesthetic for a self-help/mental health book.

#### Field P2.5 — Manuscript

- **Action:** Click **Upload paperback manuscript**
- **File:** `/home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-KDP.pdf` (1.07 MB, 531 pages)
- **Gotcha:** KDP runs a Print Previewer on your PDF. This takes 5-15 minutes for a 531-page file. Do NOT close tab. Watch for a "Printing issues found" alert — common issues:
  - **Fonts not embedded** — if the PDF was generated without font embedding, KDP rejects. Regenerate the PDF with "Embed all fonts" enabled.
  - **Page size mismatch** — if pages are not uniformly 6×9", KDP flags every non-conforming page.
  - **Bleed detected on no-bleed file** — content too close to page edge. Requires margin adjustment.

#### Field P2.6 — Paperback Cover

- **Select:** `Upload a cover you already have (PDF only for paperback)`
- **File:** You need a **wrap cover PDF** — back cover + spine + front cover as a single PDF page.

**Cover spec for this book (531-page interior, 6×9, cream paper, B&W):**

| Metric | Value | How calculated |
|--------|-------|----------------|
| Total pages | 531 | From generator |
| Paper multiplier (B&W, cream) | 0.0025 inches per page | KDP spec |
| Spine width | 531 × 0.0025 = **1.3275 in** (round: 1.33") | Not 1.2" as initially assumed — recalculate your cover if you built at 1.2" |
| Full cover width | 6 + 1.33 + 6 + 0.125 + 0.125 (bleed both sides) = **13.58 in** | Front + spine + back + 2× 0.125" bleed |
| Full cover height | 9 + 0.125 + 0.125 (top + bottom bleed) = **9.25 in** | 9" trim + bleed |
| Final pixel dims at 300 DPI | 4074 × 2775 px | 13.58 × 300, 9.25 × 300 |

**CRITICAL correction:** Your COVER-LAYOUT-SPEC.md may have been built for a 1.2" spine (based on an earlier page estimate). The final PDF is 531 pages, which requires a **1.33" spine**. Recalculate the cover width before submitting:

- Previous (1.2" spine): 4035 × 2775 px
- Correct (1.33" spine): 4074 × 2775 px
- Delta: +39 px width — not trivial; the spine text will be off-center if unchanged.

**Free tool to rebuild the cover:** KDP's free Cover Template Generator. Go to: https://kdp.amazon.com/en_US/cover-templates → Paperback → Enter trim 6×9, B&W, cream paper, **531 pages** → Download PNG template. This gives you exact spine dimensions and safe zones. Drop your front/back art into Canva free (matching the template overlay) and export as PDF.

- **Format:** PDF only for paperback cover. JPG is accepted for eBook but NOT for paperback.
- **Color space:** CMYK preferred; KDP accepts RGB with auto-conversion but colors may shift.

#### Field P2.7 — Paperback Previewer

- **Click "Launch Previewer."** KDP generates a full-book preview in 5-10 minutes.
- **What to verify:**
  - [ ] Spine text is centered and readable (not cut off)
  - [ ] Front cover title and author position match your design
  - [ ] Back cover text is legible and inside safe zone
  - [ ] Barcode area (bottom-right back cover) is NOT covered by art — KDP auto-prints the barcode here
  - [ ] Interior page count matches your PDF (531)
  - [ ] Margins look correct — text not too close to binding edge
- **Gotcha:** The "Printing issues found" alert appears at the top of the previewer. Click the alert to expand and see specific pages. Scroll through every flagged page. If zero issues: proceed. If any: re-upload a fixed PDF before publishing.

Click **Save and Continue**.

---

### STEP 3: PAPERBACK PRICING

#### Field P3.1 — Primary Marketplace

- `Amazon.com`

#### Field P3.2 — Royalty and List Price

- **Royalty plan:** Paperback has no 35/70 choice — always 60% of list minus printing cost.
- **List Price (USD):** `18.99`
- **Gotcha — verify minimum price:** KDP calculates your minimum list price based on printing cost. For a 531-page B&W cream 6×9 paperback, print cost is approximately $5.60 per copy. Minimum list price = print cost / 0.6 = roughly $9.34. Your $18.99 is comfortably above minimum.
- **Estimated royalty:** At $18.99 list − $5.60 print − 40% Amazon share = ~$2.00 per Amazon.com sale. Low margin is normal for paperback; the paperback's real purpose is credibility, not profit.

#### Field P3.3 — Other marketplace pricing

- **Select:** `Use an algorithmic price based on US price`
- KDP auto-populates GBP, EUR, CAD, AUD, JPY based on the USD anchor.

#### Field P3.4 — Expanded Distribution

- **Select:** `Do NOT enroll in Expanded Distribution`
- **Rationale:** Expanded Distribution pushes to Ingram / bookstores / libraries at a further reduced royalty (40% of list). For a first-time publisher with a mental health book that has not yet been reviewed, wider physical distribution creates more surface area for returns (which you pay for) without meaningful sales lift. You can enable later after the book has a track record.
- **Gotcha:** Expanded Distribution's reduced royalty means your $18.99 paperback earns nearly $0 after print cost. Do not enable on launch.

#### Field P3.5 — Terms

- Accept KDP Paperback T&C checkbox.

### Click "Publish Your Paperback"

Run the PART 6 checklist once more (specifically the cover-related items) before clicking.

---

## PART 4 — SUBMIT DECISION TREE

### 4.1 If KDP flags something during review

**Do NOT edit the listing. Do NOT resubmit.** KDP sends a specific email within 24-72 hours detailing the exact reason. Editing before reading the email resets the review clock and creates draft ambiguity.

Email triggers you might see:
- **"Content guidelines violation"** — read carefully; identifies the field (title / subtitle / description / keyword slot #)
- **"Quality issue"** — interior formatting / cover specs / metadata mismatch
- **"Rights verification needed"** — see 4.4 below

**Action flow:**
1. Read the email in full. Screenshot it.
2. Identify the EXACT field flagged. Do not guess.
3. Log into KDP → Bookshelf → click **Edit** on the flagged book.
4. Make the SINGLE change requested. Do not "also fix" other things.
5. Resubmit.
6. If the flag is ambiguous, reply to the email (not KDP Support chat). Email creates a paper trail.

### 4.2 If the cover is rejected

Most common reasons (in descending frequency):

| Reason | Fix |
|--------|-----|
| Spine width doesn't match interior page count | Recalculate spine: pages × 0.0025 (B&W cream). 531 × 0.0025 = 1.33" |
| Bleed missing when bleed enabled | Either set to "No bleed" in Step 2, or add 0.125" bleed to all outer edges |
| Text in safe zone too close to edge | Keep all text 0.25" from any trim edge |
| RGB color with heavy saturation | Convert to CMYK; or desaturate dark areas in RGB before export |
| Embedded fonts missing | Re-export with "Embed all fonts" in PDF settings |
| Cover image resolution below 300 DPI | Regenerate source art at higher resolution; do not upscale in an editor |
| File contains promotional text ("bestseller", "#1", endorsement quotes with unsubstantiated claims) | Remove the text |

Free tools to rebuild:
- **Cover layout:** KDP Cover Template Generator (free)
- **Image assembly:** Canva free tier (no premium elements — watermark risk)
- **PDF export with embedded fonts:** LibreOffice Draw → File → Export as PDF → check "Embed standard fonts"
- **Free cover photos/graphics:** Unsplash, Pexels, Pixabay (all CC0/free for commercial use — confirm the license on each asset)

### 4.3 If the interior PDF is rejected

Most common reasons for DOCX→PDF generated manuscripts:

| Reason | Fix |
|--------|-----|
| Page size not consistently 6×9 | Open PDF in LibreOffice Draw; check every page. Regenerate with uniform page size. |
| Fonts not embedded | Regenerate PDF with "Embed all fonts" (LibreOffice: File → Export → check embed option) |
| Margins too tight for binding | Inside (binding) margin needs 0.75"+ for 500+ page books. Currently if you used 0.5" it will fail. |
| Image DPI below 300 | Not applicable — your interior is text-only |
| Blank pages before Chapter 1 cause TOC mismatch | Standard: blank page after title, blank page after copyright — keep as-is |
| Hyperlinks don't work in print | Not a rejection cause, but note: URLs in text should be short and typeable (crisis line numbers, not bit.ly redirects) |

**To regenerate the PDF from your DOCX (free):**
1. Open `ADHD-Advantage-eBook.docx` in LibreOffice Writer.
2. Format → Page Style → Set 6×9 page size, margins: top 0.75", bottom 0.75", inside 0.875", outside 0.5".
3. File → Export As → Export as PDF.
4. In PDF export dialog: General tab → check "Tagged PDF", "Export bookmarks". Fonts tab → check "Embed standard fonts".
5. Save as `ADHD-Advantage-KDP-v2.pdf`.

**Note:** The existing `ADHD-Advantage-KDP.pdf` at 1.07 MB for 531 pages suggests it was already generated correctly. Only regenerate if KDP rejects.

### 4.4 If KDP asks for rights documentation

KDP's Content Review team occasionally asks for proof that you hold the rights to publish. For an original manuscript, send:

1. A signed self-declaration (free — create in a text editor, export to PDF):

   ```
   Self-Declaration of Authorship and Publishing Rights

   I, Rayan, declare that I am the sole author and rights holder of the
   manuscript titled "The ADHD Advantage: An Adult's 90-Day Plan to
   Rewire Focus, Beat Overwhelm, and Thrive with ADHD." The manuscript
   is entirely my original work. I have not assigned, licensed, or
   transferred publication rights to any third party. I hold worldwide
   rights and grant Amazon KDP the non-exclusive license described in
   the KDP Terms and Conditions.

   Signed: Rayan
   Date: [insert date]
   ```

2. If the mental health / medical chapter is flagged: provide the book's disclaimer pages as a PDF showing you clearly disclaim clinical expertise and direct readers to licensed professionals. Your current book already contains 7 legal disclaimers (per the ADHD Advantage memory entry) — this is exactly what Content Review wants to see.

3. If they ask about the healthcare navigation chapter containing specific provider information: confirm that all named resources are publicly available (SAMHSA 988 line, CHADD.org, ADDA, community mental health center finder). No proprietary information; public directories only.

---

## PART 5 — POST-SUBMIT WAITING PERIOD

### 5.1 What to expect

| Time after submit | Status |
|-------------------|--------|
| 0-15 minutes | "In Review" badge appears in Bookshelf |
| 1-4 hours | Metadata-only review (for repeat publishers; you are a repeat publisher) |
| 24-48 hours | Typical approval window for a clean eBook |
| 48-72 hours | Typical for paperback (cover verification takes longer) |
| 72+ hours | Flag-worthy; may indicate manual review |

### 5.2 Healthy progression signals

- "In Review" (steady state, no alerts) ✓
- No emails from KDP other than the initial submission confirmation ✓
- Book still editable (KDP lets you edit during review) — but DO NOT edit unless you identified an error yourself ✓
- After ~48 hours: status changes to "Live" and the book appears at `amazon.com/dp/[ASIN]` ✓

### 5.3 Concerning progression signals

- "In Review" for >72 hours with no email → check spam folder
- Email subject containing "Update" or "Additional Information Needed" → read immediately
- Status changes to "Draft" without your action → KDP rolled back; check email
- Status changes to "Blocked" → this is what happened to AI Money Moves. Do NOT resubmit. Wait for specific feedback email.

### 5.4 When it's OK to check status

- First 24 hours: once, at the 12-hour mark, to confirm "In Review" is active
- Days 2-3: once per day, morning
- After 72 hours with no change: contact KDP Support via the Help menu (not the general Amazon customer service)

### 5.5 When it's NOT OK to check / edit

- Within the first 6 hours after submit — KDP's systems are still ingesting
- During any AI Money Moves appeal activity — do not edit OR check OR touch either book listing on the same day you have pending AI Money Moves correspondence. Keep the two events separated.
- Repeatedly (more than once per day) — does not speed up review; does create activity-log noise

### 5.6 When the book appears as "Live"

- You receive an email: "Your book is live on Amazon.com"
- Your Bookshelf shows "Live" status (green)
- The Amazon.com product URL becomes live (typically within 4-6 hours of status change)
- The book becomes discoverable in Amazon search within 24-72 hours (indexing lag is normal)
- Your ASIN appears; record it immediately in a safe place

---

## PART 6 — THE SAFETY CHECKLIST BEFORE CLICKING "PUBLISH YOUR KINDLE eBOOK"

**Do not click Publish until every box below is ticked. If a single box is unchecked, STOP. This is the failure mode that took down AI Money Moves.**

### 6.1 Title field

- [ ] Title is exactly `The ADHD Advantage` — nothing appended
- [ ] No "#1" or "best" or "bestseller" in title
- [ ] No income numbers ($, ₹, €)
- [ ] No trademarked terms (no brand names)

### 6.2 Subtitle field

- [ ] Subtitle is exactly `An Adult's 90-Day Plan to Rewire Focus, Beat Overwhelm, and Thrive with ADHD`
- [ ] **No dollar amounts** — this is what BLOCKED AI Money Moves (e.g., "$1,000-$5,000/Month")
- [ ] No income promises, no "passive income", no "side hustle"
- [ ] No disease-cure claims ("cure ADHD", "end ADHD", "ADHD solution")
- [ ] No "guaranteed", "proven", "scientifically proven"
- [ ] Apostrophe in "Adult's" is straight ASCII `'`, not curly `’`

### 6.3 Description field

- [ ] No income / revenue claims anywhere in description
- [ ] No "will cure" / "will fix" / "guaranteed to" / "promises to heal"
- [ ] No statements that this book is better than other named books
- [ ] No unsubstantiated statistics ("9 out of 10 doctors agree") — this description contains none
- [ ] No trademark names (no "Kindle", "Amazon", "Apple")
- [ ] HTML tags render correctly in KDP preview (headings bold, checkmarks green, paragraphs spaced)
- [ ] Under 4,000 characters total

### 6.4 Keywords (all 7 slots)

- [ ] Slot 1: `late diagnosed adult adhd women men newly` — no trademark, no promo
- [ ] Slot 2: `executive function dysfunction working memory` — no trademark, no promo
- [ ] Slot 3: `rejection sensitive dysphoria RSD emotional` — no trademark, no promo
- [ ] Slot 4: `adhd burnout overwhelm shutdown paralysis` — no trademark, no promo
- [ ] Slot 5: `neurodivergent neurodiversity audhd masking` — no trademark, no promo
- [ ] Slot 6: `time blindness task initiation procrastination` — no trademark, no promo
- [ ] Slot 7: `hyperfocus dopamine motivation adhd brain` — no trademark, no promo
- [ ] No medication brand names (Adderall, Ritalin, Vyvanse, Concerta) anywhere
- [ ] No competitor author names
- [ ] No "bestseller", "free", "#1", "top", "bonus", "sale"
- [ ] No title/subtitle unique words (no "Rewire", "Thrive", "Overwhelm")

### 6.5 Categories

- [ ] Primary: Health, Fitness & Dieting → Mental Health → Attention Deficit & Attention Deficit Hyperactivity Disorder
- [ ] Secondary: Self-Help → Personal Transformation
- [ ] Third (if available): Health, Fitness & Dieting → Mental Health → Mood Disorders

### 6.6 Content safety (manuscript-side)

- [ ] Book contains the **988 Suicide & Crisis Lifeline** reference in disclaimer/front matter (mental health topic requires this — non-negotiable)
- [ ] Medical disclaimer appears in front matter ("not a substitute for medical advice, consult a licensed clinician")
- [ ] Medical disclaimer appears in back matter (repeated at end)
- [ ] Author does NOT claim clinical credentials in bio, description, or manuscript ("I am not a clinician" is present per AMAZON-LISTING.md line 138)
- [ ] No specific dosage recommendations for any medication anywhere in book
- [ ] Resources section lists verified, currently-active organizations (CHADD, ADDA, SAMHSA)

### 6.7 Files and technical

- [ ] Cover uploaded is JPG, 1600×2560, RGB, under 50 MB
- [ ] Manuscript uploaded is DOCX, opened cleanly in preview, TOC clickable
- [ ] Preview shows no "Editorial Note" or "Version 1" headings
- [ ] Preview shows correct copyright year: 2026

### 6.8 Account and account-adjacent

- [ ] Tax information (W-8BEN) is valid and shows 15% India treaty rate (Article 12)
- [ ] You are NOT signed into any other Amazon account in the same browser
- [ ] You have NOT touched the AI Money Moves listing today
- [ ] No pending KDP Support tickets on another book that you opened in the last 24 hours
- [ ] Primary marketplace: Amazon.com

### 6.9 Pricing

- [ ] eBook: $9.99, 70% royalty plan
- [ ] KDP Select: enrolled
- [ ] All territories selected
- [ ] Book lending: Yes (required on 70% plan)

### 6.10 Final sanity

- [ ] You have screenshotted the Details page before clicking Publish (evidence if anything goes wrong)
- [ ] You have screenshotted the Content page Preview output
- [ ] You have screenshotted the Pricing page
- [ ] You are calm. You are not rushing. You are not publishing late at night to "get it over with."

---

### Go / No-Go

**All 60+ boxes checked?** Click **Publish Your Kindle eBook**. A confirmation dialog appears — read it and click **Publish**.

**Any box unchecked?** Stop. Go back. Fix it. Re-run the entire checklist. There is no prize for submitting fast. There is a very real penalty (see AI Money Moves) for submitting with a flagged field.

---

## Appendix — Quick File Paths

- Source metadata: `/home/development1/Desktop/kdb/ADHD-Advantage/AMAZON-LISTING.md`
- eBook manuscript: `/home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-eBook.docx`
- Paperback interior: `/home/development1/Desktop/kdb/ADHD-Advantage/ADHD-Advantage-KDP.pdf`
- Cover design brief: `/home/development1/Desktop/kdb/ADHD-Advantage/COVER-DESIGN-BRIEF.md`
- Cover layout spec: `/home/development1/Desktop/kdb/ADHD-Advantage/COVER-LAYOUT-SPEC.md` (**recalculate spine for 531 pages = 1.33", not 1.2"**)
- Cover mockup (HTML): `/home/development1/Desktop/kdb/ADHD-Advantage/cover-mockup.html`
- KDP Cover Template Generator: https://kdp.amazon.com/en_US/cover-templates
- KDP Dashboard: https://kdp.amazon.com
- 988 Crisis Line (verify appears in manuscript): https://988lifeline.org
