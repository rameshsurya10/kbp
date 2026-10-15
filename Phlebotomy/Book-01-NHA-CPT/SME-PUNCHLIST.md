# SME punch list (Task 14 Step 2, merged by tools/merge_sme.py)

Every factual claim in the book was checked against a cached source in `tools/refcache/`.

- Each manuscript file has its own row-by-row ledger in `sme/`, one row per VERIFY tag and per FACT-CHECK comment.
- `sme/00-sme-care-and-rows.md` holds the 19 SME-care facts, the earlier punch-list rows 1-66 with updated status, and the figure audit.
- The pre-merge punch list is kept in `sme/_history-punchlist-rows-1-66.md`.
- This file is generated: edit the ledgers, then run `python3 tools/merge_sme.py`.

Result codes:

| Code | Meaning |
|---|---|
| Y | supported as printed |
| FIXED-CITE | tag corrected |
| FETCHED-Y | supported by a newly cached source |
| CHANGED | printed wording corrected |
| SME | no free source settles it; needs the human CPT/PBT reviewer |
| ESCALATE | resolved by the controller |
| N/A | moot: the claim is not printed (comment only) |

## Summary by file

| file | rows | Y | FIXED-CITE | FETCHED-Y | CHANGED | SME | ESCALATE | N/A |
|---|---|---|---|---|---|---|---|---|
| [02-core-knowledge.md](sme/02-core-knowledge.md) | 99 | 92 | 5 | 0 | 1 | 1 | 0 | 0 |
| [03-safety-and-compliance.md](sme/03-safety-and-compliance.md) | 269 | 254 | 3 | 2 | 0 | 10 | 0 | 0 |
| [04-patient-preparation.md](sme/04-patient-preparation.md) | 169 | 139 | 1 | 2 | 3 | 24 | 0 | 0 |
| [05-equipment-tubes-order.md](sme/05-equipment-tubes-order.md) | 122 | 113 | 2 | 6 | 1 | 0 | 0 | 0 |
| [06-draw-capillary-complications.md](sme/06-draw-capillary-complications.md) | 148 | 131 | 3 | 0 | 7 | 6 | 0 | 1 |
| [07-special-collections-poct.md](sme/07-special-collections-poct.md) | 165 | 143 | 6 | 0 | 6 | 9 | 0 | 1 |
| [08-processing.md](sme/08-processing.md) | 140 | 121 | 5 | 8 | 0 | 6 | 0 | 0 |
| [09-practice-exam-1.md](sme/09-practice-exam-1.md) | 123 | 85 | 11 | 9 | 8 | 8 | 2 | 0 |
| [10-practice-exam-2.md](sme/10-practice-exam-2.md) | 137 | 106 | 11 | 3 | 10 | 6 | 1 | 0 |
| **total** | **1372** | **1184** | **47** | **30** | **36** | **70** | **3** | **2** |

The 19 SME-care facts are all CLEARED, with two or more independent sources each. Earlier rows 1-66: 49 CLEARED and 17 SME. See `sme/00-sme-care-and-rows.md`.

## Open for the human SME reviewer (per-tag rows marked SME)

| file | ledger row | claim as printed |
|---|---|---|
| 02-core-knowledge | 98 | 'what is often called the H pattern' (name of the median-cubital link) |
| 03-safety-and-compliance | 101 | FACT-CHECK: interpreting/diagnosing/advising outside scope; decline untrained tasks |
| 03-safety-and-compliance | 118 | FACT-CHECK: code names and activation numbers are facility-specific |
| 03-safety-and-compliance | 138 | FACT-CHECK: non-sharps incidents reported promptly, within the shift |
| 03-safety-and-compliance | 142 | FACT-CHECK: report wording objective, no speculation or blame |
| 03-safety-and-compliance | 220 | FACT-CHECK (Q68): result interpretation outside scope |
| 03-safety-and-compliance | 225 | FACT-CHECK (Q72): line draws need training; nurse's request does not extend scope |
| 03-safety-and-compliance | 232 | FACT-CHECK (Q77): rhythm reading and code drugs are advanced, not BLS |
| 03-safety-and-compliance | 247 | FACT-CHECK (Q91): code names facility-specific; any staff may activate |
| 03-safety-and-compliance | 264 | FACT-CHECK (Q105): objective entries, no blame or speculation |
| 03-safety-and-compliance | 269 | FACT-CHECK (Q109): non-sharps incidents within same shift |
| 04-patient-preparation | 3 | (FC) an incomplete requisition is corrected ... before you collect |
| 04-patient-preparation | 9 | (FC) late timed draw labeled with actual time and the nurse is told |
| 04-patient-preparation | 15 | ID by setting: outpatient name+DOB; inpatient band; no band; patient who cannot answer |
| 04-patient-preparation | 16 | (FC) unable to state identity: band to requisition plus nurse or caregiver confirms |
| 04-patient-preparation | 21 | (FC) chosen name in conversation, record identifiers for ID |
| 04-patient-preparation | 23 | (FC) implied/expressed consent definitions rest on a single non-U.S. source |
| 04-patient-preparation | 27 | (FC) steps when consent is withdrawn mid-draw |
| 04-patient-preparation | 41 | (FC) the term "basal state" (now hedged: "is often called") and its link to reference values |
| 04-patient-preparation | 48 | (FC) alternative antiseptic per facility policy, record the allergy |
| 04-patient-preparation | 53 | (FC) never draw a standing patient (inference) |
| 04-patient-preparation | 56 | (FC) both mastectomy sides affected -> consult nurse/provider |
| 04-patient-preparation | 58 | (FC) the IV is stopped by the nurse or authorized staff, not the phlebotomist |
| 04-patient-preparation | 67 | (FC) asking how to address; advice on gendered titles (single non-clinical source) |
| 04-patient-preparation | 71 | (FC) Q1: incomplete requisition corrected before collection |
| 04-patient-preparation | 76 | (FC) Q5: late timed draw labeled with actual time, nurse told |
| 04-patient-preparation | 87 | Q16 key A: band matched to requisition, identity confirmed with nurse/caregiver |
| 04-patient-preparation | 90 | (FC) Q18: chosen name in conversation, record identifiers for ID |
| 04-patient-preparation | 102 | (FC) Q29: steps when consent is withdrawn mid-draw |
| 04-patient-preparation | 106 | (FC) Q32: guardian refusal reported to care team, documented per policy |
| 04-patient-preparation | 123 | (FC) Q44: the term "basal state" |
| 04-patient-preparation | 136 | (FC) Q54: alternative antiseptic per facility policy |
| 04-patient-preparation | 143 | (FC) Q60: never draw a standing patient |
| 04-patient-preparation | 150 | (FC) Q66: IV stopped by nurse/authorized staff, not the phlebotomist |
| 04-patient-preparation | 155 | (FC) Q70: bilateral mastectomy -> consult nurse/provider |
| 06-draw-capillary-complications | 60 | FACT-CHECK: whether a specimen collected from an accidental arterial puncture is sent, and how it is |
| 06-draw-capillary-complications | 62 | FACT-CHECK: petechiae below the tourniquet as a cue to expect prolonged bleeding at the site |
| 06-draw-capillary-complications | 67 | FACT-CHECK: stopping the draw (tourniquet off, needle out) at seizure onset |
| 06-draw-capillary-complications | 107 | FACT-CHECK: why a second site goes below rather than above the first |
| 06-draw-capillary-complications | 131 | FACT-CHECK: petechiae under the tourniquet as a cue for prolonged bleeding |
| 06-draw-capillary-complications | 136 | FACT-CHECK: stopping the draw (tourniquet off, needle out) at seizure onset |
| 07-special-collections-poct | 7 | FACT-CHECK: "collect as ordered and tell the nurse" when antibiotics have started is a workflow line |
| 07-special-collections-poct | 15 | FACT-CHECK: stopper disinfectant -- ACL and Brant use 70% alcohol; Akron uses chlorhexidine for venipuncture bottles |
| 07-special-collections-poct | 36 | FACT-CHECK: "light tourniquet" and "firm pressure afterward" for older adults |
| 07-special-collections-poct | 39 | FACT-CHECK: who may access central lines (nurse or specially trained staff; phlebotomist assists) is facility policy; |
| 07-special-collections-poct | 72 | FACT-CHECK: urine dipstick row (fresh urine; pads read at the stated time) is general waived-test practice |
| 07-special-collections-poct | 95 | FACT-CHECK: paternity testing as a chain-of-custody example |
| 07-special-collections-poct | 118 | FACT-CHECK: "fragile veins leak easily around the needle" is a general explanation; Utah states only that |
| 07-special-collections-poct | 122 | FACT-CHECK: the division of tasks between nurse and phlebotomist in an assisted line draw is facility |
| 07-special-collections-poct | 152 | FACT-CHECK: the reason for hand washing (sugar on the skin can raise a meter reading) is |
| 08-processing | 51 | [FC] tell the nurse; outpatient told plainly, return visit; voicemail free of test details |
| 08-processing | 61 | [FC] research kits: study tubes, labels, pre-printed air waybill; follow study manual |
| 08-processing | 76 | [FC] cold agglutinins bind red cells as the specimen cools; lost with the cells |
| 08-processing | 103 | [FC] lipemic (post-meal) serum looks cloudy rather than red (Q28 A) |
| 08-processing | 110 | [FC] recollection call: plain explanation, no test details in voicemail |
| 08-processing | 114 | [FC] requisition/specimen mismatch held and resolved per procedure, not discarded |
| 09-practice-exam-1 | 3 | Q2 key: gauge is printed on the needle package and read there |
| 09-practice-exam-1 | 29 | FC: ordering office supplies a missing diagnosis; phlebotomist never assigns codes |
| 09-practice-exam-1 | 33 | FC: an order dated for a later day is confirmed with the ordering office before collection |
| 09-practice-exam-1 | 36 | FC: the thumb's own pulse as the reason it is not used for palpation |
| 09-practice-exam-1 | 52 | FC: facing a lip-reading patient and speaking clearly to an older adult |
| 09-practice-exam-1 | 99 | FC: for an inpatient recollection the patient's nurse is notified |
| 09-practice-exam-1 | 103 | FC: outside-client results go out by interface, printed report or fax |
| 09-practice-exam-1 | 114 | FC: specimens are received at the laboratory's accessioning area before testing |
| 10-practice-exam-2 | 37 | FC: coverage questions referred to billing/registration staff |
| 10-practice-exam-2 | 49 | FC: registration staff correct a demographic error in the record before labels print |
| 10-practice-exam-2 | 52 | FC: "taut but not tight" anchoring tension; flattening from overstretching |
| 10-practice-exam-2 | 55 | FC: speaking directly to a patient with intellectual disability, support worker present |
| 10-practice-exam-2 | 63 | FC: acknowledging an upset patient's frustration before explaining next steps |
| 10-practice-exam-2 | 98 | FC: asking the patient which sites have worked before |
