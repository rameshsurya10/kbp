# Upload checklist — Wednesday 16 Sep 2026

Window: Tue–Thu, 9am–4pm ET. Change no prices. Publish = one review event each.

## Publish these three paperbacks

| Book | Content page | Price |
|---|---|---|
| PTCB Exam Prep | `/en_US/print-setup/paperback/4F7JXV836CK/content` | $24.96 |
| CDL Doubles & Triples | `/en_US/print-setup/paperback/GQKP9BTA13Z/content` | $17.99 |
| CDL Passenger | `/en_US/print-setup/paperback/WSAPWFAM4V6/content` | $17.99 |

All three are **Live / With unpublished changes** — files already staged and
converted. Prefix each with `https://kdp.amazon.com`.

### Method
1. Open the content page.
2. Click **Launch Previewer**, wait ~8s for it to hydrate.
3. Click **Approve** (a real click — a scripted `.click()` does not register).
4. It returns to /content and usually auto-advances to /pricing and submits.
   Confirm on the bookshelf that the status reads **Updates in review**.

> Approval alone can carry a title all the way to review. Make sure every file is
> final *before* approving — this is how Air Brakes shipped its old cover.

## Do NOT bundle: Air Brakes cover

CDL Air Brakes paperback (TXKQ5ZNZ7AF) went live 2026-09-15 with the **old**
cover. The fixed cover is built but not uploaded:

- `CDL-Haul-Pass/Book-02-Air-Brakes/output/CDL-AirBrakes-Cover-Wrap-final.pdf`
- `CDL-Haul-Pass/Book-02-Air-Brakes/output/CDL-AirBrakes-Cover-eBook-final.jpg`

Fixed: solid black top band → adaptive grad (sky/mountains visible again, all
headline contrast ≥ 3.5:1); redundant white barcode box removed.

Wait for the current review to clear (~18 Sep), then upload as a single update.

## Still open

- Same solid-black top scrim on **Hazmat**, **School Bus**, **Doubles** covers —
  fix ports directly from Air Brakes. Tanker is do-not-modify. Needs a decision.
- PTCB Amazon description still claims "5 practice tests — 450 questions /
  60 questions each"; real figures are **330** and **40**.
- Burrow & Bond KDP AI disclosure covers the cover only, not the 16 interior images.
- CDL Passenger / School Bus subtitles claim "250+ **Original**" (208 / 242 unique).

## Done 2026-09-15

- CWI Part B paperback, CWI Part C paperback — published
- CDL Air Brakes paperback — published (old cover, see above)
- All 5 Kindle eBooks published: CWI Part B, CWI Part C, PTCB, Doubles, Passenger
- `fix_docx_toc.py` added; PTCB/Doubles/Passenger DOCX now carry real TOCs
  (101 / 70 / 62 entries) where they previously had none
