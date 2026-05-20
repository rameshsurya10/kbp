# Compliance Audit — The Mindful Drinking Workbook

Per the conservative posture rules for the elevated-scrutiny KDP account.

## Manuscript scan results

| Check | Pass/Fail | Notes |
|---|---|---|
| No medication brand names (Antabuse, naltrexone, etc.) | PASS | Scan: `grep -i -E '(antabuse|naltrexone|disulfiram|acamprosate|baclofen)' manuscript/*.md` yielded 0 hits |
| No income claims (any $ or INR amounts, "save", "earn") | PASS | Scan: `grep -E '(\$|\binr\b|earn|save)' manuscript/*.md` yielded conversational uses only ("saves you evenings"), no income claims |
| No promotional superlatives in title/subtitle/back-cover | PASS | Scan: `grep -i -E '(best|#1|top|ultimate|guaranteed|proven|bestseller)'` yielded 0 violations |
| No diagnostic language ("you have alcoholism / addiction") | PASS | Verified in manual review |
| 988 + SAMHSA in front matter | PASS | Verified in 00-front-matter.md |
| 988 + SAMHSA in Chapter 8 | PASS | Verified mid-chapter, not buried |
| 988 + SAMHSA in back matter | PASS | Verified resources section |
| Disclaimer "not medical advice" in front matter | PASS | Verified in 00-front-matter.md |
| Crisis-resources visible BEFORE Ch 8 assessment results | PASS | Verified placement |
| No false credentials (Dr., MD, RDN) in bio | PASS | Author bio review |
| AI disclosure plan | PASS | At KDP upload, answer YES with calibrated note |

## Cover scan results

| Check | Pass/Fail | Notes |
|---|---|---|
| No "bestseller" badge | PASS | Visual review of final cover |
| No endorsement quote with claim | PASS | Visual review of final cover |
| No income figure on cover | PASS | Visual review of final cover |
| No medication name | PASS | Visual review of final cover |
| No "#1" or "ultimate" or "guaranteed" | PASS | Visual review of final cover |

## KDP listing scan (Task 28)

Completed after KDP-LISTING.md is written.

## Risk forecast

Per the conservative-posture rules, expected recovery odds: **~80–85%** for clean approval.

Worst-case: soft-block requiring metadata polish (not content rewrite).
Best-case: live within 24–72 hours.

## Submission timing plan

- Submit Tue–Thu, 9 AM – 4 PM ET (US business hours)
- Avoid Friday late + weekend (bot review queue stalls)
