# KDP Upload Checklist — Burrow & Bond

## Pre-flight (before opening kdp.amazon.com)
- [x] All Phase 1–9 tasks complete
- [x] COMPLIANCE-AUDIT.md all boxes checked (except runtime ones)
- [x] Output files present:
  - `output/Burrow-and-Bond-KDP.pdf` (paperback interior)
  - `output/Burrow-and-Bond-eBook.docx` (Kindle source)
  - `output/Burrow-and-Bond-Cover-Wrap.pdf` (paperback cover)
  - `cover/cover-final-front.png` (Kindle cover)
- [ ] KDP-LISTING.md open in another tab for copy-paste

## Browser hygiene (per conservative posture)
- [ ] Single account session in browser
- [ ] No incognito mode
- [ ] Ad blockers OFF for kdp.amazon.com
- [ ] Do NOT open AIMM listing in same session

## Upload sequence

### Step 1: Create new title (Kindle eBook)
1. KDP Bookshelf → Create → Kindle eBook
2. Paste Title, Subtitle from KDP-LISTING.md
3. Author = Bruce Nik
4. Description = paste from KDP-LISTING.md description body
5. Keywords = paste 7 slots from KDP-LISTING.md
6. Categories = select 3 from KDP-LISTING.md
7. Age range = leave blank (not for kids)
8. AI disclosure = Yes (paste calibrated explanation)
9. Upload manuscript: `output/Burrow-and-Bond-eBook.docx`
10. Upload cover: upload custom (`cover/cover-final-front.png`)
11. Preview in Kindle Previewer (look for missing fonts, broken TOC, weird formatting)
12. Save & Continue → Pricing
13. Set price $4.99 USD, 70% royalty, KDP Select enrollment optional
14. Publish

### Step 2: Create paperback (linked to same Kindle title)
1. From the just-published Kindle title → Create Paperback
2. Trim: 6 × 9 inches
3. Bleed: No bleed (interior is text-only B&W)
4. Paper: White paper (cream optional, costs slightly more)
5. ISBN: Use free KDP-assigned
6. Upload manuscript: `output/Burrow-and-Bond-KDP.pdf`
7. Upload cover: full wraparound PDF (`output/Burrow-and-Bond-Cover-Wrap.pdf`)
8. Preview in KDP Previewer (most-common fail: bleed mismatch — fix in PDF if so)
9. Save & Continue → Pricing
10. Set price $13.99 USD, 60% royalty
11. Publish

### Post-publish
- [ ] Wait 24–72h for both formats to go live
- [ ] Once live, email kdp-support@amazon.com requesting BISAC additions per KDP-LISTING.md
- [ ] Begin organic launch (decision deferred — see DESIGN.md Section 10)
