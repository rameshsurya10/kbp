# Refcache gaps (CRCST Book 1), 2026-11-03

Built by `tools/fetch_refcache.py`. 124 indexed files: 93 fetched today, 27 copied from the
CCMA Book 1 cache (each keeps its original `fetched 2026-10-28` line), and 4 HSPA PDFs registered
in `_hspa_pdfs/` (that folder was not changed).

## Access note
cdc.gov returns 403 to curl when only a User-Agent is sent. With ordinary browser `Accept` and
`Accept-Language` headers it serves pages and PDFs normally. No bot check or CAPTCHA was hit, and
Playwright was not needed. The script sends those headers.

## Not cached
| Wanted | Why not | What covers it instead |
|---|---|---|
| A current FDA page on reprocessing **single-use** devices | The old FDA page now survives only as an archive-it Wayback copy (linked from the FDA reprocessing page). It is not a live FDA page, so it was not cached. The guessed fda.gov URLs return 404. | `cdc_ds_reuse_single_use_devices.txt` (it describes the FDA's 2000 enforcement policy for third-party and hospital reprocessors); `ecfr_21cfr801_45.txt` |
| A NIOSH glutaraldehyde page | `cdc.gov/niosh/docs/2001-115/` returned a 165-byte redirect stub. No other URL was tried. | `osha_glutaraldehyde_best_practices.txt` (OSHA 3258-08N, 2006, the full joint best-practice document); `cdc_ds_chemical_disinfectants.txt` |
| A separate OSHA eyewash page | `osha.gov/medical-first-aid` does not mention eyewash or flushing (it is a topic hub), so the source was dropped. | `osha_29cfr1910_151.txt`: 1910.151(c) is the binding text |
| AAMI ST79/ST91/ST58, AORN, NFPA 13 (shelving clearance below sprinklers), ISO 11140-1 (chemical indicator types 1-6) | Paywalled, so they are out of scope by policy | Name only, for widely published facts. F7 (indicator types) and F11 (storage clearances) have **no primary free source in this cache**. Flag them `[VERIFY]` or keep them generic. |

## Caveats for writers
- **Dates.** The D&S guideline PDF says "Last update: June 2024" (earlier updates: May 2019 and Nov 2018 scheme). The Environmental guideline PDF says "Updated: July 2019". Cite those dates, not "2019" for both.
- **21 CFR 820.3.** This is now the QMSR text: it incorporates ISO 13485 / ISO 9000 definitions by reference (effective Feb 2026). It is no longer the old QSR definitions list.
- **Steam cycle times.** CDC Tables 7/8 (`cdc_ds_steam_cycle_times`, `cdc_ds_flash_parameters`) date from 2008. Teach "follow the device and sterilizer IFU" alongside them.
- **CDC HTML files.** Some keep page chrome (the "Skip directly to..." lines) at the top. The text that matters comes after it. Figure content saved from image alt text is marked `[Figure text: ...]`.
- **`_hspa_pdfs/hspa_handbook_2026_a.txt`.** Its source URL is not recorded in EXAM-FACTS.md, so the index row says so.
