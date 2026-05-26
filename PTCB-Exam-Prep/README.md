# PTCB Exam Prep 2026-2027

**Status:** Draft in progress (started 2026-05-26)
**Pen name:** Marina Kalb (proposed — verify uniqueness before locking)
**Trim:** 8.5 × 11 paperback, B&W interior
**Page target:** 380–420 pp
**Pricing:** PB $24.99 / Kindle $9.99
**Account posture:** Elevated scrutiny (see `COMPLIANCE-CHECKLIST.md` — AIMM-derived rules)

## Master index

| File | Purpose |
|---|---|
| `README.md` | This index |
| `KDP-LISTING.md` | Title, subtitle, description, 7 keywords, 3 categories, pricing — paste-ready |
| `COMPLIANCE-CHECKLIST.md` | AIMM-safety + PTCB trademark + medical-content disclaimers |
| `CONTENT-OUTLINE.md` | 7-part structure, page targets, Jan 2026 outline alignment |
| `PEN-NAME-PROFILE.md` | Marina Kalb bio (Author Central setup) |
| `VOICE-STYLE-GUIDE.md` | Voice, reading level, forbidden vocabulary, formatting conventions |
| `COVER-BRIEF.md` | Cover design spec + AI prompt |
| `RESEARCH-BLUEPRINT.md` | Competitor snapshot + PTCE Jan 2026 outline + sources |
| `manuscript/` | All chapter Markdown |
| `cover/` | Cover assets |
| `output/` | Built PDF + JPG + DOCX (KDP uploads) |
| `research/` | Source PDFs, drug lists, federal-law references |

## Build pipeline

Copy `generate_book.py`, `generate_cover.py`, `kdp_style.css` from `../Calm-the-Chaos/` once manuscript is drafted. 8.5×11 trim requires CSS adjustment (page size, multi-column drug-card layout). Same pandoc + weasyprint stack.

## Critical pre-publish gates

1. **CPhT or PharmD review** of every `[VERIFY]` flag in manuscript before typeset. Budget: $300–500 on Upwork. Single biggest review-protection move.
2. **Trademark disclaimer page** (in `manuscript/00-front-matter.md`) — non-negotiable.
3. **Cover scan** — no PTCB logo, no "endorsed by", no "#1", no review-stars graphic.
4. **AI-content disclosure** on KDP submission = Yes, "minimal — editing assistance and table formatting".
5. **Submit Tue–Thu 9am–4pm ET only.** No AIMM-listing edits in same session.

## Risk acknowledgment

This book is being built on a KDP account under elevated scrutiny (one prior AIMM block; one more strike could terminate publishing rights). The user has chosen to proceed despite the risk after a full niche audit. See `RESEARCH-BLUEPRINT.md` Section 9 for the risk register.
