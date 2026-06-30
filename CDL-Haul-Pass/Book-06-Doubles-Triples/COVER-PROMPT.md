# Cover Prompt — Book 6 Doubles & Triples (photo-composite BACKUP path only)

The **active** cover is the vector `generate_cover.py` (violet/plum, type-led — KDP-safe by construction). Use this prompt **only** if you decide to switch to the photo-composite path (`compose_cover.py`), which needs a **text-free** truck photo saved to `cover/doubles-art.png`.

> Reminder (SERIES-COMPLIANCE + Book-2 history): KDP rejected an AI-photo cover before. The photo MUST be **text-free** (no letters, no logos, no placards, no badges) so the live code-drawn type is the only text, and `compose_cover.py` keeps all text in the KDP safe zones.

## Image generation prompt (text-free)
> A clean, professional photograph of a modern semi-truck pulling **two trailers (a set of doubles)** on an open highway, shot three-quarter front so the string of trailers recedes behind the cab. Bright, even daylight; simple sky and road; shallow depth of field. **No text, no lettering, no logos, no license plates, no company names, no placards, no badges anywhere in the image.** Leave clean, uncluttered space at the **top** and **bottom** of the frame for titles to be added later. Realistic, modern, not cartoonish. Vertical 6:9 framing.

## After generating
1. Confirm the image is fully text-free (zoom in on the trailers, cab, mud flaps, plates).
2. Save as `cover/doubles-art.png`.
3. In `compose_cover.py`: set `BG = ROOT / "cover" / "doubles-art.png"`, swap the palette to the violet/plum hexes (see `COVER-BRIEF.md`), update the title to "DOUBLES & TRIPLES / ENDORSEMENT", the back copy, the spine string, and the output filenames to `CDL-Doubles-Cover-*`.
4. Recompute `PAGE_COUNT` from the built interior PDF, then run `python3 compose_cover.py`.
5. Bot-scan check: thumbnail-legible, no stray text, barcode corner clear.
</content>
