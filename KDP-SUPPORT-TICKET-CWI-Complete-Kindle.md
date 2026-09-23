# KDP Support Ticket — Kindle eBook cannot be published (generic error, no field identified)

**Category to choose on the contact form:** Publishing → Book Setup / Publishing Issue

---

## Subject

Kindle eBook A2GLUZ28N0Q1QQ — "Publish" fails with a generic error and an empty
error list; "Save as Draft" succeeds with identical data

---

## Message

Hello,

I am unable to publish a Kindle eBook. The Publish button returns only the
generic banner **"Please fix the highlighted error(s) to continue."** but no
field anywhere on the page is highlighted, and the server response contains an
**empty error list**. Saving the exact same form as a draft succeeds.

**Title details**

| | |
|---|---|
| Title | CWI Exam Study Guide 2026-2027: Parts A, B & C Complete for Structural & Pipe Welders |
| Author | Ray Mercer |
| Kindle eBook title ID | A2GLUZ28N0Q1QQ |
| Current status | Draft |
| Linked paperback | MC6RHA283YK — ASIN **B0HJZ222V1** — already **Live** |
| List price | $12.99 USD (70% royalty, KDP Select enrolled, worldwide rights, DRM enabled) |
| Manuscript | EPUB, uploaded 16 Sep 2026 07:06 GMT — "File processing complete. Manuscript check complete." |
| Cover | Uploaded successfully, thumbnail renders in the Content step |

**What happens**

Clicking **Publish Your Kindle eBook** sends:

```
POST /en_US/title-setup/kindle/A2GLUZ28N0Q1QQ/pricing/action/save-and-publish?formId=form-main-1
```

which returns **HTTP 200** with:

```json
{"formId":"form-main-1",
 "saveError":"Please fix the highlighted error(s) to continue.",
 "saveErrorAggregatedErrors":{},
 "errors":{}}
```

The `errors` object is empty, so the page has nothing to highlight. No field on
the Details, Content or Pricing step displays an error message.

**The key evidence — Save works, Publish does not**

Submitting the identical form to the save endpoint:

```
POST /en_US/title-setup/kindle/A2GLUZ28N0Q1QQ/pricing/action/save?formId=form-main-1
```

returns success: `"Potter:update:success","Save Successful!"`.

Same data, same form, same session — the draft save is accepted and the publish
is refused. That indicates the submitted data is valid and the rejection is
happening in the publish step itself.

**What I have already checked and ruled out**

- **All 13 marketplace prices** are inside their stated ranges, and none is
  marked invalid: US 12.99 (range 2.99–12.99), CA 12.99 (2.99–12.99),
  AU 15.99 (3.99–15.99), MX 199.99 (34.99–199.99), JP 1650 (99–20000),
  BR 31.99 (1.99–400), UK 9.64 (1.77–12.99), DE/FR/ES/IT/NL 11.26 (2.69–12.99),
  IN 599 (49–10999).
- **KDP Select** — tried both enrolled and not enrolled; fails either way.
- **Royalty rate** 70%, **worldwide rights**, and all territory rights are
  present in the submitted payload.
- **Linked paperback** — the failure occurred while it was publishing and still
  occurs now that it is Live.
- **Details step** — title, subtitle, author, description, 7 keywords, 3
  categories and publishing rights are all complete.
- **Content step** — manuscript converted successfully, cover uploaded, DRM set,
  AI-content disclosure completed, no spelling or image issues reported.
- **Browsers/session** — reproduced repeatedly over two days, most recently on
  **18 Sep 2026 05:02 GMT**, with the same empty-error response every time.

**What I am asking for**

Please check the server-side publish validation for title A2GLUZ28N0Q1QQ and
tell me which condition is failing, since the response returns no field-level
error for me to act on. If there is an account- or title-level block on this
item, please let me know what it is so I can correct it.

Thank you.

---

## Notes for us (do not paste below this line)

- Draft is saved in the intended state: $12.99, KDP Select ON, 70%, worldwide,
  DRM Yes. Nothing needs re-entering once support clears it.
- The list price has silently drifted twice on this page ($12.99 → $11.99).
  Re-check the price immediately before any future publish attempt.
- 16 elements on the pricing page share `id="save-and-publish-announce"`;
  the real button is
  `button#save-and-publish-announce:has-text("Publish Your Kindle eBook")`.
- Do not keep re-tuning the form. Save proves the data is accepted.
