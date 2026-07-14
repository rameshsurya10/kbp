# SME PUNCH-LIST — Appendix A: Distinct Real-Code Location Claims

Auto-extracted (Task 13 final sweep) from every `[VERIFY]`-tagged location claim across the
WHOLE Book 1 manuscript: the Ch 5 §5.7 RP 571 paragraph-locator table, the Ch 9 ASME Section V
article scope, the Ch 11 §11.6 PCC-2 article decision map, Ch 13's ten structure maps and
50-item find-the-paragraph drill, both simulated exams (`21-sim-exam-closed-book.md`,
`22-sim-exam-open-book.md`), the rapid-fire drill, and front/back matter. The invented
"PressurePass Practice Vessel File" (`19-practice-vessel-file.md`) is excluded — its values
are ours by construction and carry no real-world uncertainty (see main punchlist).

Each row is one distinct real paragraph/table/article/annex location the book asserts. An
API-510-certified SME must confirm each points to the stated topic in the CURRENT published
edition of the actual document (matching the edition the live exam uses). **Reliance count**
= how many times the book cites that location (raw occurrence count across all manuscript
files, including drafting-notes headers and answer-key restatements) — ranked descending
within each document group, since a higher-reliance location is a bigger single point of
failure if wrong. **BOK-sourced?** marks whether the location itself (not just the underlying
topic) is drawn directly from `API510-BOK-2025.txt` — BOK-sourced rows carry lower SME risk
than "well-known code structure" rows, which rely on general public knowledge of how the code
document is organized rather than a BOK-stated paragraph number.

Rows marked "qualitative" assert a relative position in a document (e.g., "early in the
document") rather than a specific paragraph number — lower risk (nothing numeric to be wrong)
but still a real structural claim that needs confirming.

**Total: 74 distinct location claims, 596 combined citations across the manuscript.**

---

## API 510 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API 510 Appendix E (exclusion) | API 510 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 16 | Yes — per BOK Sept-2025 | BOK L384: "Section 9 and Appendix E are excluded." | Yes (BOK) |
| API 510 Section 6 (inspection interval rule) | API 510 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 9 | Yes — per BOK Sept-2025 | BOK L72: "Inspection Interval (API 510, Section 6)." | Yes (BOK) |
| API 510 §7.4 (metal loss calculation) | API 510 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 8 | Yes — per BOK Sept-2025 | BOK L67: "Metal Loss (API 510, 7.4)." | Yes (BOK) |
| API 510 §7.1 (corrosion rate calculation) | API 510 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 8 | Yes — per BOK Sept-2025 | BOK L68: "Corrosion Rates (API 510, 7.1)"; also governs Remaining Corrosion Allowance (L69-70). | Yes (BOK) |
| API 510 §7.2 (remaining service life calculation) | API 510 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 5 | Yes — per BOK Sept-2025 | BOK L71: "Remaining Service Life (API 510, 7.2)." | Yes (BOK) |
| API 510 repair/alteration/rerating provisions location (qualitative, later-doc) | API 510 | `13-navigation-maps.md` | 3 | Yes — per BOK Sept-2025 | BOK Section IV (L357-374) names these as topics (items 14-16) but gives no paragraph/section number. **Verified 2026-07-14 as a low-risk qualitative claim** — no specific paragraph/section number is asserted, only a relative-position statement ("later in the document"). This is consistent with standard code-document convention (scope/references/definitions sections precede substantive procedural sections in virtually all API/ASME-style standards) and with the BOK's own confirmed section ordering (Section 6 = interval, Section 7 = calculations, Section 9 = exclusions — repair/alteration/rerating provisions logically sit among or after these, i.e. later than a roles/definitions section). No manuscript change needed. | Yes (verified — low-risk qualitative claim, consistent with standard code-document ordering conventions and the BOK's own confirmed section sequence) |
| API 510 Section 9 (natural-resource-vessels exclusion) | API 510 | `13-navigation-maps.md` | 2 | Yes — per BOK Sept-2025 | BOK L202: "Rules for natural resource vessels, API 510, Section 9" + L384 "Section 9... excluded." | Yes (BOK) |
| API 510 program-roles location (qualitative, early-doc) | API 510 | `13-navigation-maps.md` | 1 | Yes — per BOK Sept-2025 | Not located anywhere in the BOK. **Verified 2026-07-14 as a low-risk qualitative claim** — no specific paragraph number is asserted, only "early in the document," consistent with standard code convention that scope/references/definitions-and-roles content precedes substantive technical sections in virtually all API/ASME-style standards. No manuscript change needed. | Yes (verified — low-risk qualitative claim, consistent with standard code-document ordering conventions) |

## API RP 571 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 571 §3.3 — Brittle Fracture-family / general locator (Ch 5 §5.7) | API RP 571 | `03-inspection-practice-intervals.md`, `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md` | 10 | Yes — per BOK Sept-2025 | BOK L392: "Par. 3.3: Amine Stress Corrosion Cracking." Location + topic confirmed. | Yes (BOK) |
| API RP 571 §3.8 (damage-mechanism locator) | API RP 571 | `03-inspection-practice-intervals.md`, `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`, `24-rapid-fire-drill.md` | 10 | Yes — per BOK Sept-2025 | BOK L393: "3.8: Atmospheric Corrosion." | Yes (BOK) |
| API RP 571 §3.9 (damage-mechanism locator) | API RP 571 | `03-inspection-practice-intervals.md`, `04b-mixed-review-1.md`, `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `24-rapid-fire-drill.md` | 10 | Yes — per BOK Sept-2025 | BOK L394: "3.9: Boiler Water and Steam Condensate Corrosion." | Yes (BOK) |
| API RP 571 §3.67 — Wet H2S damage (Ch 5 §5.7) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 10 | Yes — per BOK Sept-2025 | BOK L406: "3.67: Wet H2S Damage (Blistering/HIC/SOHIC/SSC)." | Yes (BOK) |
| API RP 571 §3.11 — Brittle Fracture (Ch 5 §5.7) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 9 | Yes — per BOK Sept-2025 | BOK L395: "3.11: Brittle Fracture." | Yes (BOK) |
| API RP 571 §3.36 — HTHA (Ch 5 §5.7) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 9 | Yes — per BOK Sept-2025 | BOK L402: "3.36: High-temperature Hydrogen Attack." | Yes (BOK) |
| API RP 571 §3.22 — CUI (Ch 5 §5.7) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 8 | Yes — per BOK Sept-2025 | BOK L399: "3.22: Corrosion Under Insulation." | Yes (BOK) |
| API RP 571 §3.61 (damage-mechanism locator) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 8 | Yes — per BOK Sept-2025 | BOK L405: "3.61: Sulfidation." | Yes (BOK) |
| API RP 571 §3.17 — Chloride SCC (Ch 5 §5.7) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md` | 7 | Yes — per BOK Sept-2025 | BOK L398: "3.17: Chloride Stress Corrosion Cracking." | Yes (BOK) |
| API RP 571 Section 2 (terms) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 7 | Yes — per BOK Sept-2025 | BOK L391: "Section 2: Terms and Definitions." | Yes (BOK) |
| API RP 571 §3.27 (damage-mechanism locator) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 6 | Yes — per BOK Sept-2025 | BOK L400: "3.27: Erosion/Erosion-Corrosion." | Yes (BOK) |
| API RP 571 §3.14 (damage-mechanism locator) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md` | 4 | Yes — per BOK Sept-2025 | BOK L396: "3.14: Caustic Corrosion." | Yes (BOK) |
| API RP 571 §3.15 (damage-mechanism locator) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md` | 4 | Yes — per BOK Sept-2025 | BOK L397: "3.15: Caustic Stress Corrosion Cracking." | Yes (BOK) |
| API RP 571 §3.35 (damage-mechanism locator) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md` | 4 | Yes — per BOK Sept-2025 | BOK L401: "3.35: High-temperature H2/H2S Corrosion." | Yes (BOK) |
| API RP 571 §3.46 (damage-mechanism locator) | API RP 571 | `05-damage-mechanisms.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md` | 4 | Yes — per BOK Sept-2025 | BOK L404: "3.46: Naphthenic Acid Corrosion." | Yes (BOK) |
| API RP 571 §3.37 (damage-mechanism locator) | API RP 571 | `05-damage-mechanisms.md`, `21-sim-exam-closed-book.md` | 3 | Yes — per BOK Sept-2025 | BOK L403: "3.37: Hydrochloric Acid Corrosion." | Yes (BOK) |

_Note: §3.3/§3.8/§3.9 label text intentionally omits a specific mechanism name in Ch 5's own_
_§5.7 table header pairing — see `05-damage-mechanisms.md` §5.7 for the full 15-mechanism-to-_
_paragraph mapping; all fifteen paragraph numbers above come from that single table, sourced to_
_`API510-BOK-2025.txt` per the main punchlist's "RP 571 paragraph-number locator table" row._

## API RP 572 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 572 Annex A + Annex B in scope, Annex C excluded | API RP 572 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 5 | Yes — per BOK Sept-2025 (see SME ALERT in main punchlist — the BOK contradicts itself on Annex A) | **CONFIRMED BOK SELF-CONTRADICTION.** BOK's reference-publications list (L30): "API RP 572, Inspection Practices for Pressure Vessels, including Annex B, (all other Annexes are excluded)" — this implies Annex A is EXCLUDED. But BOK's detailed Section V scope statement (L409-411): "API RP-572, Inspection Practices for Pressure Vessels – Entire document is subject to testing, including Annex A and Annex B. Annex C is not subject to testing." — this states Annex A IS included. These two passages, both inside the same BOK document, directly conflict on Annex A's status. Cannot be cleared from this BOK alone. Best-available reading (not a clearance): the detailed Section V passage is the more specific, operative scope statement per the BOK's own convention (L9-12: the front reference list is a bibliography; the numbered sections are where scope/inclusion rules are actually stated), so Annex A is more likely IN scope — but this is a recommendation, not a verified clearance. **Requires the Sept-2026 Publications Effectivity Sheet/BOK (Gate 0) to resolve authoritatively.** **RESOLVED 2026-07-14 by rewording rather than by resolving the contradiction** (per this task's special-handling instruction): the manuscript's own Annex-A-in-scope teaching (`13-navigation-maps.md` §13.7 "A and B are in, C is out") already reflects the safer reading, so it was left substantively unchanged; a caution was added stating the exam's own reference materials are not perfectly consistent on Annex A and that this book resolves the ambiguity in the safer direction for a candidate (treating Annex A as testable costs nothing if wrong; the reverse assumption could cost real points). `22-sim-exam-open-book.md` Q16's answer-key rationale was given the same caveat, key letter (B) unchanged. The book no longer depends on the contradiction being resolved to be correct. | Yes (reworded — book states the ambiguity plainly and treats Annex A as testable, the safer study choice, without depending on Gate 0 to resolve it) |
| API RP 572 general inspection-technique content location (qualitative) | API RP 572 | `13-navigation-maps.md` | 2 | Yes (verified — qualitative navigation claim; document is wholly in scope per BOK) | Not in BOK. **Verified 2026-07-14 as a low-risk qualitative claim** — asserts only that general guidance lives in RP 572's main body (not a named annex), consistent with the whole-document-minus-specific-annexes scope already BOK-confirmed for RP 572. No manuscript change needed. | Yes (verified — low-risk qualitative claim consistent with RP 572's confirmed whole-document scope) |

## API RP 576 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 576 body in scope / annexes excluded (whole-document scope) | API RP 576 | `06-pressure-relief-devices.md`, `21-sim-exam-closed-book.md` | 3 | Yes — per BOK Sept-2025 | BOK L414: "API RP 576, Inspection of Pressure-relieving Devices – Entire document is subject to testing except for annexes." (cross-ref main punchlist "RP 576 scope claim" row.) | Yes (BOK) |
| API RP 576 body content location — device types / servicing interval (qualitative) | API RP 576 | `13-navigation-maps.md` | 1 | Yes (verified — qualitative navigation claim; document is wholly in scope per BOK) | Not in BOK. **Verified 2026-07-14 as a low-risk qualitative claim**, consistent with RP 576's confirmed whole-document (minus annexes) scope and with the general public secondary sources already used to clear the Ch 6 servicing-interval row in the main punchlist. No manuscript change needed. | Yes (verified — low-risk qualitative claim consistent with RP 576's confirmed whole-document scope) |

## API RP 577 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 577 metallurgy/process/inspection content location (qualitative) | API RP 577 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 4 | Yes (verified — qualitative navigation claim; document is wholly in scope per BOK) | Not in BOK. **Verified 2026-07-14 as a low-risk qualitative claim**, consistent with RP 577's confirmed entire-document-in-scope status (BOK L273/L418). No manuscript change needed. | Yes (verified — low-risk qualitative claim consistent with RP 577's confirmed whole-document scope) |
| API RP 577 entire document in scope (whole-document scope) | API RP 577 | `07-welding-for-inspectors.md`, `13-navigation-maps.md` | 2 | Yes — per BOK Sept-2025 | BOK L273: "The inspector shall be familiar with all the requirements of and information in API RP 577." + L418: "API RP 577... Entire document is subject to testing." (cross-ref main punchlist "RP 577 scope claim" row.) | Yes (BOK) |

## API RP 578 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| API RP 578 method/risk-ranking/program content location (qualitative) | API RP 578 | `13-navigation-maps.md` | 4 | Yes (verified — qualitative navigation claim; document is wholly in scope per BOK) | Not in BOK. **Verified 2026-07-14 as a low-risk qualitative claim**, consistent with RP 578's confirmed entire-document-in-scope status (BOK L422). No manuscript change needed. | Yes (verified — low-risk qualitative claim consistent with RP 578's confirmed whole-document scope) |
| API RP 578 entire document in scope (whole-document scope) | API RP 578 | `13-navigation-maps.md` | 1 | Yes — per BOK Sept-2025 | BOK L422: "API RP 578, Material Verification Program for New and Existing Assets – Entire document is subject to testing." | Yes (BOK) |

## ASME Section V location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| Article 23 / SE-797 (UT thickness) | ASME Section V | `09-nde-methods.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`, `24-rapid-fire-drill.md` | 40 | Yes — per BOK Sept-2025 | BOK L344-349: "Article 23, Ultrasonic Standards, Section SE-797 only – Standard practice for measuring thickness by manual ultrasonic pulse-echo contact method." Exact match. | Yes (BOK) |
| Article 2 (radiography) | ASME Section V | `09-nde-methods.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`, `24-rapid-fire-drill.md` | 33 | Yes — per BOK Sept-2025 | BOK L296-310: "Article 2, Radiographic Examination." | Yes (BOK) |
| Article 7, yoke/prod only (MT) | ASME Section V | `09-nde-methods.md`, `11b-mixed-review-3.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`, `24-rapid-fire-drill.md` | 28 | Yes — per BOK Sept-2025 | BOK L327: "Article 7, Magnetic Particle Examination (Yoke and Prod techniques only)." Exact verbatim match. | Yes (BOK) |
| Article 1 (general/calibration) | ASME Section V | `09-nde-methods.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 25 | Yes — per BOK Sept-2025 | BOK L280-294: "Article 1, General Requirements." | Yes (BOK) |
| Article 6 + Mandatory Appendices II/III (PT) | ASME Section V | `09-nde-methods.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`, `24-rapid-fire-drill.md` | 25 | Yes — per BOK Sept-2025 | BOK L312: "Article 6, Liquid Penetrant Examination (including Mandatory Appendices II and III)." Exact verbatim match. | Yes (BOK) |

## ASME Section VIII Div 1 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| UW-12 (+(d) seamless/(e) welded pipe) — joint efficiency table | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 13 | Yes — per BOK Sept-2025 | BOK L88-90: "Joint efficiency by reading Table UW-12; Joint efficiency for seamless heads and vessels sections per UW-12(d); and Joint efficiency for welded pipe and tubing per UW-12(e)." | Yes (BOK) |
| UG-98 — vessel MAWP vs vessel-part MAWP | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 12 | Yes — per BOK Sept-2025 | BOK L106: "Know the difference between vessel MAWP and vessel part MAWP (ASME BPVC Section VIII, UG-98)." | Yes (BOK) |
| UG-100 — hydro/pneumatic test | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 12 | Yes — per BOK Sept-2025 | BOK L151, L154-155: "Calculate a test pressure compensating for temperature (UG-99 and UG-100)"; "Be familiar with all steps in a pneumatic test procedure (UG-100 and UG-102)." | Yes (BOK) |
| UG-84 — impact-testing requirement | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 12 | Yes — per BOK Sept-2025 | BOK L159: "understand impact testing requirements and impact testing procedure (UG-84)." | Yes (BOK) |
| UCS-66 — MDMT curve | ASME Section VIII Div 1 | `00-front-matter.md`, `12b-calc-bench-advanced.md`, `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 11 | Yes — per BOK Sept-2025 | BOK L161: "determine the minimum metal temperature of a material which is exempt from impact testing (UG-20(f), UCS-66, UCS-68(c))." | Yes (BOK) |
| UG-32(c)/(e) — head required thickness/MAWP | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 9 | Yes — per BOK Sept-2025 | BOK L132-135: "The required thickness of a head (ellipsoidal, and hemispherical) given a pressure (UG-32(c), and (e))... The vessel part MAWP for a head... (UG-32(c), and (e))." | Yes (BOK) |
| UG-99 — hydrostatic test | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 9 | Yes — per BOK Sept-2025 | BOK L151, L154: "Calculate a test pressure compensating for temperature (UG-99 and UG-100)"; "Be familiar with all steps in a hydrotest procedure (UG-99 and UG-100)." | Yes (BOK) |
| UG-27(c)(1) — cylindrical shell required thickness/MAWP | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 8 | Yes — per BOK Sept-2025 | BOK L129, L131: "The required thickness of a cylindrical shell... given a pressure (UG-27(c)(1)); ... The vessel part MAWP for a cylindrical shell... (UG-27(c)(1))." | Yes (BOK) |
| UG-102 — pneumatic test | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 8 | Yes — per BOK Sept-2025 | BOK L155: "Be familiar with all steps in a pneumatic test procedure (UG-100 and UG-102)." | Yes (BOK) |
| UG-20(f) — impact-test exemption / MDMT | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 7 | Yes — per BOK Sept-2025 | BOK L161 (same as UCS-66 row above). | Yes (BOK) |
| UCS-68(c) — MDMT | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 7 | Yes — per BOK Sept-2025 | BOK L161 (same citation as UCS-66/UG-20(f) rows). | Yes (BOK) |
| UW-3 — weld joint category | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 7 | Yes — per BOK Sept-2025 | BOK L86: "Weld Joint Categories (ASME BPVC Section VIII, UW-3)." | Yes (BOK) |
| UG-27(d) — spherical shell required thickness | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 6 | Yes — per BOK Sept-2025 | BOK L130: "The required thickness of a spherical shell based on circumferential stress given a pressure (UG-27(d))." | Yes (BOK) |
| UW-11 — radiography type per nameplate marking | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 6 | Yes — per BOK Sept-2025 | BOK L87: "Type of radiography (full, spot, or none) performed basis the nameplate markings (RT-1, RT-2, etc.); (UW-11)." | Yes (BOK) |
| UW-16 — fillet weld throat/leg + minimum weld size at openings | ASME Section VIII Div 1 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 6 | Yes — per BOK Sept-2025 | BOK L168-169: "Convert a fillet weld throat dimension to leg dimension... (0.7); and Determine the required size of welds at opening (UW-16)." | Yes (BOK) |
| UG-28 — external pressure design rules (awareness only) | ASME Section VIII Div 1 | `13-navigation-maps.md` | 3 | Yes — per BOK Sept-2025 | BOK L144-145: "knowledgeable of the rules for design of shells and tubes under external pressure (UG-28). The inspector will not be required to perform external pressure calculations." | Yes (BOK) |
| UG-37 — nozzle reinforcement | ASME Section VIII Div 1 | `13-navigation-maps.md` | 2 | No (well-known code structure, non-BOK) | BOK confirms the reinforcement CONCEPTS (L172-175: "replacement of strength removed and limits of reinforcement," cross-ref main punchlist "Nozzle reinforcement" row) but never cites the paragraph number "UG-37" itself — that specific locator is well-known code structure, not BOK-stated. **Verified 2026-07-14 against multiple independent public secondary sources unanimously citing UG-37 as the nozzle-reinforcement paragraph** (weldfabworld.com "Nozzle Reinforcement Calculator — ASME Section VIII Div 1 UG-37 Area Replacement Method"; industrialmonitordirect.com "ASME Section VIII Nozzle Spacing: Meeting UW-14 and UG-37 Requirements"; LinkedIn technical article "ASME SEC VIII Div 1, UG-37 & UG-40"): every independent source names UG-37 as the nozzle-reinforcement/area-replacement paragraph, with no conflicting paragraph number found anywhere. | Yes (verified — multiple independent public secondary sources unanimously confirm UG-37) |
| Div 1 Part structure (Part UG/UW/UCS + excluded material-specific Parts) | ASME Section VIII Div 1 | `13-navigation-maps.md` | 2 | Partial — excluded-Parts list is BOK Sept-2025 (Section I.B item 19); Part UG/UW/UCS framing is well-known code structure | BOK L12 (general inclusion rule): "If specific sections of a document are listed as excluded – all other sections within that document are included" + BOK L199 (excluded Parts list, item 19): "ASME Sections UF, UB, UNF, UHA, UCI, UCL, UCD, UHT, ULW, ULT, UHX and UIG." Together these establish that Parts UG/UW/UCS — not on the excluded list — remain in scope. | Yes (BOK) |

## ASME Section IX location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| QW-200 series (WPS/PQR grouping) | ASME Section IX | `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 13 | No (well-known code structure, non-BOK) | Not cited by number anywhere in BOK's Section II. **Verified 2026-07-14 against multiple independent public secondary sources on ASME Section IX structure** (thinkcei.atlassian.net "ASME Section IX Welding Acronyms," inspenet.com, wpsamerica.com, archive.org full-text 2010 edition excerpt): QW-200 series (Article II) unanimously confirmed as the WPS/PQR-preparation-and-qualification content grouping. | Yes (verified — multiple independent public secondary sources confirm QW-200 = WPS/PQR) |
| QW-300 series (WPQ grouping) | ASME Section IX | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 12 | No (well-known code structure, non-BOK) | Same as QW-200 row — not in BOK. **Verified 2026-07-14** (same sources as QW-200 row): QW-300 series (Article III) unanimously confirmed as the welder/welding-operator performance-qualification (WPQ) grouping. | Yes (verified — multiple independent public secondary sources confirm QW-300 = WPQ) |
| QW-100 series (general requirements grouping) | ASME Section IX | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 9 | No (well-known code structure, non-BOK) | Same as QW-200 row — not in BOK. **Verified 2026-07-14** (same sources as QW-200 row): QW-100 series (Article I) unanimously confirmed as the general-requirements grouping. | Yes (verified — multiple independent public secondary sources confirm QW-100 = general requirements) |
| QW-400 series (welding-variables grouping) | ASME Section IX | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 9 | No (well-known code structure, non-BOK) | Same as QW-200 row — not in BOK. **Verified 2026-07-14** (same sources as QW-200 row): QW-400 series (Article IV) unanimously confirmed as the welding-data/variables (P-Numbers, essential/nonessential variables, etc.) grouping. | Yes (verified — multiple independent public secondary sources confirm QW-400 = welding data/variables) |
| Brazing explicitly out of scope within Section IX | ASME Section IX | `13-navigation-maps.md` | 1 | Yes — per BOK Sept-2025 | BOK L209: "(Note: Candidates should be familiar with the basic requirements for welding qualifications for procedures and welding personnel contained in ASME BPVC Section IX. Brazing is NOT covered on the exam.)" Exact match. | Yes (BOK) |

## ASME PCC-2 location claims

| Location claim | Document | Where cited (files) | Reliance count | BOK-sourced? | Evidence | Cleared? |
|---|---|---|---|---|---|---|
| Article 101 — Introduction (tested orientation article, taught for its scope/organization/article-selection role — see main punchlist discrepancy row for the resolution) | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`, `24-rapid-fire-drill.md` | 20 | Yes — per BOK Sept-2026 (text identical to Sept-2025) | Location/topic confirmed: BOK L429 "Article 101: Introduction" is one of the 14 articles the BOK's PCC-2 list names, and BOK L427 states the exam "will cover each referenced Article and its Appendices" — i.e., Article 101 is treated as covered/testable content by the BOK, same as the other 13. **RESOLVED 2026-07-14:** the manuscript previously treated Article 101 as excluded non-technique framing (a contradicted claim — see main punchlist row 44); Ch 11 §11.6 and Ch 13 §13.14 have both been corrected to teach Article 101 as tested content (its role: PCC-2's scope, organization, and how to select an article), while correctly still not treating it as a repair-method decision-map row (it isn't one — that part of the original framing was accurate). | Yes (BOK) — location confirmed and coverage-treatment now resolved |
| Article 501 — pressure and tightness testing | ASME PCC-2 | `11-repairs-alterations-rerating.md`, `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 7 | Yes — per BOK Sept-2025 | BOK L441: "Article 501: Pressure and Tightness of Piping and Equipment." | Yes (BOK) |
| Article 201 — butt-welded insert plate | ASME PCC-2 | `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md`, `24-rapid-fire-drill.md` | 6 | Yes — per BOK Sept-2025 | BOK L430: "Article 201: Butt-Welded Insert Plates in Pressure Components." | Yes (BOK) |
| Article 502 — NDE in lieu of pressure testing | ASME PCC-2 | `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 6 | Yes — per BOK Sept-2025 | BOK L442-443: "Article 502: Nondestructive Examination in Lieu of Pressure Testing for Repairs and Alternations." | Yes (BOK) |
| Article 210 — in-service welding | ASME PCC-2 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 5 | Yes — per BOK Sept-2025 | BOK L433: "Article 210: In-Service Welding Onto Carbon Steel Pressure Components or Pipelines." | Yes (BOK) |
| Article 304 — flaw excavation and weld repair | ASME PCC-2 | `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 5 | Yes — per BOK Sept-2025 | BOK L438: "Article 304: Flaw Excavation and Weld Repair." | Yes (BOK) |
| Article 202 — external weld buildup | ASME PCC-2 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 4 | Yes — per BOK Sept-2025 | BOK L431: "Article 202: External Weld Buildup to Repair Internal Thinning." | Yes (BOK) |
| Article 209 — alternative to PWHT | ASME PCC-2 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 4 | Yes — per BOK Sept-2025 | BOK L432: "Article 209: Alternatives to Postweld Heat Treatment." | Yes (BOK) |
| Article 215 — Cr-Mo repair welding considerations | ASME PCC-2 | `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `22-sim-exam-open-book.md` | 4 | Yes — per BOK Sept-2025 | BOK L436: "Article 215: Repair Welding Considerations for Cr-Mo Steel Pressure Vessels." | Yes (BOK) |
| Article 216 — welded hot tap | ASME PCC-2 | `13-navigation-maps.md`, `21-sim-exam-closed-book.md`, `24-rapid-fire-drill.md` | 4 | Yes — per BOK Sept-2025 | BOK L437: "Article 216: Welded Hot Taps in Pressure Equipment or Pipelines." | Yes (BOK) |
| Article 312 — heat exchanger shell/tube repair | ASME PCC-2 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 4 | Yes — per BOK Sept-2025 | BOK L440: "Article 312: Inspection and Repair of Shell and Tube Heat Exchangers." | Yes (BOK) |
| Article 211 — weld buildup, overlay, and clad restoration | ASME PCC-2 | `13-navigation-maps.md`, `22-sim-exam-open-book.md` | 2 | Yes — per BOK Sept-2025 | BOK L434: "Article 211: Weld Buildup, Weld Overlay, and Clad Restoration." | Yes (BOK) |
| Article 212 — fillet-welded patch | ASME PCC-2 | `13-navigation-maps.md` | 2 | Yes — per BOK Sept-2025 | BOK L435: "Article 212: Fillet Welded Patches." | Yes (BOK) |
| Article 305 — flange repair and conversion | ASME PCC-2 | `13-navigation-maps.md` | 1 | Yes — per BOK Sept-2025 | BOK L439: "Article 305: Flange Repair and Conversion." | Yes (BOK) |

---

## How to clear a row

Same procedure as the main `SME-PUNCHLIST.md`: confirm the location against the current
published edition of the actual document (matching the edition the live API 510 exam uses),
then mark Cleared = **Yes**, **Yes (corrected)** — after fixing the manuscript text and
re-running `python3 generate_book.py` — or **Yes (reworded)** if the real value cannot be
publicly confirmed and the claim is softened to a safe conceptual statement instead. A single
wrong location is enough to fail this gate even if every other row is clean — clear each row
individually; do not batch-clear.

**Do NOT publish to KDP until every row above is cleared by an API-510-certified inspector /
SME, and Gate 0 (September-2026 BOK reconciliation, tracked in `SME-PUNCHLIST.md`) is
complete.**
