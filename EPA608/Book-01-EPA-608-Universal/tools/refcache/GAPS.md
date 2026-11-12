# Refcache gaps (EPA608 Book 1), 2026-11-12

Built by `tools/fetch_refcache.py` (honest User-Agent
`kbp-refcache/1.0 (study-guide source cache; honest client)`, plain curl, no
browser impersonation, no alternate headers, no mirrors). **119 index rows:
110 cached, 9 gaps.** Row IDs are stable (`index.json` `id`).

WebFetch was tried first and returns a model-written summary, not page text
(it refused to reproduce 40 CFR 82.157 verbatim), so it cannot serve a
verbatim cache; the fetcher saves the served HTML/PDF text instead. Pages that
blocked the client were NOT retried any other way.

## Blocked or not cached

| ID | Wanted | Why not | What covers it instead |
|---|---|---|---|
| R045 | Federal Register, ER&R final rule (89 FR, Oct 11 2024, doc 2024-21967) | federalregister.gov served a bot-check page (not circumvented) | The rule's regulation text: 40 CFR Part 84 Subpart C on LII (R093-R102); EPA fact sheets R038-R042 |
| R046 | Federal Register doc 2026-10388 (May 2026) | Bot-check page (not circumvented) | EPA's May 2026 fact sheet (R043) and regulatory-actions page (R032): a PROPOSED exemption of road/intermodal TRUs from 84.106 leak repair; not final |
| R070 | EPA, U.S. Management of HCFC-123 | Page is a 56-word stub linking a PDF (not a block); below the 60-word floor | `ods_phaseout_class_ii` (R068) lists HCFC-123 in the schedule; teach the 2030 HCFC end date only |
| R107 | OSHA, Compressed Gas and Equipment topic page | HTTP 403 (not retried) | 29 CFR 1910.101 (R109); 49 CFR 173.301 (R113) |
| R108 | OSHA, Confined Spaces topic page | HTTP 403 (not retried) | SNAP Refrigerant Safety (asphyxiation) R048; EPA test topics R003 |
| R116-R118 | NIOSH Pocket Guide: R-12, R-22, phosgene | HTTP 403 from cdc.gov (not retried) | Teach hazards qualitatively (oxygen displacement, frostbite, toxic decomposition products in flame) from EPA test topics (R003) and SNAP safety (R048); **print no exposure-limit numbers** |
| R119 | PHMSA (DOT) cylinder page | HTTP 403 (not retried) | 49 CFR 173.301, 173.304a, 172.400 on LII (R113-R115) |
| — | ACHR News, SupplyHouse blog, ESCO Institute (2027 question bank) | Secondary sources, already 403 at Gate 0 (EXAM-FACTS §2); not refetched | EXAM-FACTS §5 wording rule: "reported by the certifying organizations" |
| — | eCFR (ecfr.gov) | Bot check at Gate 0 (EXAM-FACTS §2); not used | Cornell LII mirror of the same CFR text |
| — | ASHRAE 15/34, AHRI 700, UL 60335-2-40 | Paywalled, out of scope by policy | Name only. AHRI 700-2016 is incorporated into Appendix A (R086); ASHRAE 34 classes appear on EPA's SNAP page as an image only (R048) |

## Values the current regulation text states (leak repair)

Quoted numbers, read in the cached text:

- **40 CFR 82.157(a)** (R078): "As of April 10, 2020, this section applies only to
  appliances with a full charge of 50 or more pounds of any class I or class II
  refrigerant..."; it does not apply to appliances holding solely substitutes.
- **40 CFR 82.157(c)(2)** (R078): 20 percent commercial refrigeration; 30 percent
  industrial process refrigeration; 10 percent comfort cooling and other
  appliances with a full charge of 50 or more pounds.
- **40 CFR 84.106(a)** (R096): "refrigerant-containing appliances with a full
  charge of 15 or more pounds of refrigerant" containing a regulated substance
  (HFC) or a substitute with GWP greater than 53; excludes ODS-only appliances and
  the residential and light commercial AC and heat pump subsector; "The
  requirements of this section apply as of January 1, 2026."
- **40 CFR 84.106(c)(2)** (R096): "(i) 20 percent leak rate for commercial
  refrigeration appliances; (ii) 30 percent leak rate for industrial process
  refrigeration appliances; and (iii) 10 percent leak rate for comfort cooling
  appliances, refrigerated transport appliances, or other refrigerant-containing
  appliances with a full charge of 15 or more pounds..."
- **Repair/verification/inspection timelines** are the same in both rules
  (30 days / 120 days with an industrial process shutdown; follow-up test within
  10 days; quarterly inspections at 500 lb and up, annual below). 125 percent
  chronic-leaker report by March 1 in both.

**Did the Oct 2024 rule move the thresholds?** The percentages did not move. The
rule added a second program (Part 84) that applies the same 20/30/10 percent
rates to HFC and high-GWP-substitute appliances from 15 lb (vs 50 lb for CFC/HCFC
under Part 82), effective Jan 1 2026. The only later change found is a May 2026
**proposal** to exempt transport refrigeration units; nothing in the cache shows
it finalized (re-check `hfc_regulatory_actions_err` before upload).

## Values NOT found in any cached tier-1 text (do not key)

- Maximum leak-test pressure for low-pressure centrifugal chillers (test topic,
  no number in the cache).
- High-pressure cut-out setting of recovery devices used on low-pressure
  appliances (test topic, no number).
- Rupture-disc pressure on low-pressure chillers.
- An 80 percent cylinder-fill RULE: EPA's test topics name the risk of filling
  "more than 80 percent full"; no cached regulation states 80 percent (DOT uses
  filling densities). Teach it as the EPA test-topic guidance, cited to R003.
- Per-section 70 percent requirement for Universal (Appendix D gives 70 percent
  for the test; per-section scoring is program practice).

## Caveats for writers

- **LII text formatting:** LII splits sentences at defined-term links, so the
  cached CFR files have line breaks mid-sentence. Search the flattened text
  (join lines) when locating a quote; cite the paragraph, e.g. `(c)(2)`.
- **R038 and R039** (ER&R fact sheets dated 2024-09 and 2025-10) have identical
  text; cite R038 or the 2026 topic fact sheets (R040-R042).
- **EPA's 2016 rule fact sheets (R026-R029)** describe the 2016 rule BEFORE the
  2020 rescission for substitute-only appliances; never key a current threshold
  on them alone.
- **Penalty figure** (R106) is inflation-adjusted yearly; print it dated
  ("for penalties assessed on or after January 8, 2025") and note that older
  study materials quote lower figures.
- **Test Topics (R003)** is a topic list, not rule text. It clears "this is on
  the exam" and the qualitative practices it names (liquid first, heat oil to
  130 °F, vapor before liquid when recharging, nitrogen not oxygen), but every
  regulatory number still comes from the CFR rows.
