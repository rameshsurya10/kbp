#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
#
# NHA Phlebotomy Exam Study Guide (Phlebotomy Book 1). Cloned 2026-10-08 from
# the HESI A2 Book 1 run_all.sh (itself generalized from the ASVAB / CodePass
# sources). Every gate runs against whatever manuscript/*.md files are present,
# so it stays correct as chapters land. At scaffolding stage (stubs only)
# several gates correctly FAIL on item counts (exam_sections 1/100,
# domain_mix 1/100, ...) -- expected, and NOT a crash; only a Python traceback
# here is a real failure to fix.
#
# This book has no reserve pool / build_exams.py step: every manuscript/*.md
# file is real book content.
set -u; cd "$(dirname "$0")/.."; rc=0

# Sibling manuscripts (paths from the book dir). NO-SIBLING-REUSE: no item and
# no 12+-word run may be carried over from any of them (spec section 4).
SIBLINGS="../../TEAS/Book-01-TEAS7/manuscript ../../HESI/Book-01-HESI-A2/manuscript ../../PTCB-Exam-Prep/manuscript"

echo "=== per-file structural gates ==="
for f in manuscript/*.md; do
  [ -f "$f" ] || continue
  case "$(basename "$f")" in
    00-*|00b-*|01-*|99-*) continue ;;  # front matter, Ch1 and back matter carry no quiz items
  esac
  case "$(basename "$f")" in
    09-*|10-*)  # one timed 100-item section per exam: sequence gates on the WHOLE file
      echo "--- $f"; python3 qa/measure.py "$f" || rc=1
      python3 qa/exam_sections.py "$f" || rc=1 ;;
    *) echo "--- $f"; python3 qa/measure.py "$f" || rc=1 ;;
  esac
done

echo "=== whole-book gates ==="
python3 qa/absolutes.py manuscript/*.md || rc=1
python3 qa/punct_tell.py manuscript/*.md || rc=1
python3 qa/outlier_tell.py manuscript/*.md || rc=1
python3 qa/padding_tell.py manuscript/*.md || rc=1
python3 qa/intra_overlap.py manuscript || rc=1
python3 qa/cross_dupe.py manuscript || rc=1   # item-level copies inside this book, incl. both exams
python3 qa/fig_credit_check.py manuscript/*.md || rc=1
python3 qa/fig_width_check.py manuscript/*.md || rc=1   # placed {width=} = design width (7 pt floor)
python3 qa/brand_domain_check.py manuscript/*.md || rc=1   # no maker names, incl. inside Sources URLs (Task 14 fix I1)
python3 qa/source_overlap.py manuscript/*.md || rc=1   # no 12+-word run shared with the refcache (fact-check sources + test plan)
python3 qa/giveaway_check.py manuscript || rc=1   # exams vs teaching, rationales, chapter items, glossary
python3 qa/domain_mix.py manuscript || rc=1       # exams exactly 26/20/28/12/14; chapter tags (counts gated with --strict at Task 15)

echo "=== cross-book gates (TEAS, HESI, PTCB) ==="
for SIB in $SIBLINGS; do
  python3 qa/cross_dupe.py manuscript/*.md --also "$SIB" || rc=1
  python3 qa/source_overlap.py manuscript/*.md --ref "$SIB" || rc=1
done

echo "=== mathematics correctness (BLOCKING) ==="
python3 qa/answer_check.py manuscript/*.md || rc=1
python3 qa/distractor_check.py manuscript/*.md || rc=1
python3 qa/calc_check.py manuscript/*.md || rc=1

echo "=== shared_runs >= 7 words vs each sibling (REPORT ONLY; read by hand, target 0 apart from stock stems) ==="
for SIB in $SIBLINGS; do
  echo "--- vs $SIB"
  python3 qa/shared_runs.py 7 manuscript/*.md "$SIB" | grep -v ": 0 runs" || true
done

echo; [ $rc -eq 0 ] && echo "ALL GATES PASS" || echo "GATES FAILED"; exit $rc
