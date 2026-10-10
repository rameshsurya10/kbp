#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
#
# Generalized for HESI A2 Book 1 (HESI A2 Study Guide) from the ASVAB Book 1 /
# CodePass Book 2 sources this qa/ directory was copied from: those scripts
# hardcoded specific chapter filenames (e.g. manuscript/03-afqt-arithmetic-reasoning.md)
# that do not exist in this book. Every gate below instead runs against whatever
# manuscript/*.md files are actually present, so it stays correct as chapters are
# added later without needing another hand-edit. At this scaffolding stage (front
# matter + Chapter 1 + one sample item only) several gates will correctly report 0
# or 1 items and FAIL on their own "gate >0" item-count check -- that is expected
# and is NOT a crash; only a Python traceback here is a real failure to fix.
#
# This book has no reserve pool / build_exams.py step (a mock-exam draw mechanism
# some sibling kbp exam-prep books use): every manuscript/*.md file is real book
# content, so every file below is measured directly with no pool-exemption branch.
set -u; cd "$(dirname "$0")/.."; rc=0

echo "=== per-file structural gates ==="
for f in manuscript/*.md; do
  [ -f "$f" ] || continue
  case "$(basename "$f")" in
    00-*|00b-*|99-*) continue ;;  # front/back matter carry no quiz items to measure
  esac
  case "$(basename "$f")" in
    09-*)  # exam: balance/length gates on the whole file, sequence gates per timed section
      echo "--- $f"; python3 qa/measure.py --no-sequence-gates "$f" || rc=1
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
python3 qa/cross_dupe.py manuscript || rc=1   # item-level copies, incl. 07/08/09 that intra_overlap skips
python3 qa/fig_credit_check.py manuscript/*.md || rc=1
python3 qa/source_overlap.py manuscript/*.md || rc=1   # copyright: no 12+-word run shared with the OpenStax reference text
python3 qa/giveaway_check.py manuscript || rc=1   # Ch6 teaching/glossary must not hand over PT English answers
# NO-TEAS-REUSE: no item and no 12+-word run may be carried over from the sibling TEAS 7 book
python3 qa/cross_dupe.py manuscript/*.md --also ../../TEAS/Book-01-TEAS7/manuscript || rc=1
python3 qa/source_overlap.py manuscript/*.md --ref ../../TEAS/Book-01-TEAS7/manuscript || rc=1

echo "=== mathematics correctness (BLOCKING) ==="
python3 qa/answer_check.py manuscript/*.md || rc=1
python3 qa/distractor_check.py manuscript/*.md || rc=1
python3 qa/calc_check.py manuscript/*.md || rc=1

echo; [ $rc -eq 0 ] && echo "ALL GATES PASS" || echo "GATES FAILED"; exit $rc
