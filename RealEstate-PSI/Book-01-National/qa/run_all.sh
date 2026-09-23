#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
#
# Generalized for RealEstate-PSI Book 1 from the ASVAB Book 1 / CodePass Book 2
# sources this qa/ directory was copied from: those scripts hardcoded specific
# chapter filenames (e.g. manuscript/03-afqt-arithmetic-reasoning.md) that do not
# exist in this book. Every gate below instead runs against whatever manuscript/*.md
# files are actually present, so it stays correct as chapters are added later
# without needing another hand-edit. At this scaffolding stage (front matter +
# Chapter 1 only, no item chapters yet) several gates will correctly report 0
# items and FAIL on their own "gate >0" item-count check — that is expected and
# is NOT a crash; only a Python traceback here is a real failure to fix.
set -u; cd "$(dirname "$0")/.."; rc=0

echo "=== per-file structural gates ==="
for f in manuscript/*.md; do
  [ -f "$f" ] || continue
  case "$(basename "$f")" in
    00-*|00b-*|99-*) continue ;;  # front/back matter carry no quiz items to measure
  esac
  # 20-reserve-pool.md is a bag build_exams.py draws mock exams from -- nobody
  # ever sits it. Its run-length / repeated-4-window gates are skipped here (all
  # other measure.py checks still apply): by pigeonhole, a 355-item pool has only
  # 228 four-letter windows that can satisfy max-run<=2, so those two gates become
  # mathematically impossible to satisfy somewhere around 231 items -- long before
  # the pool is done growing. Those gates exist to stop a candidate exploiting a
  # key sequence, so they belong on the *generated* mock exams (4 x 80 items = 77
  # windows each, comfortably satisfiable), which remain fully gated. Do not remove
  # this exemption without re-deriving the pigeonhole math for the pool's final size.
  extra_flags=""
  [ "$(basename "$f")" = "20-reserve-pool.md" ] && extra_flags="--no-sequence-gates"
  echo "--- $f"; python3 qa/measure.py "$f" $extra_flags || rc=1
done

echo "=== whole-book gates ==="
python3 qa/absolutes.py manuscript/*.md || rc=1
python3 qa/intra_overlap.py manuscript || rc=1

echo "=== mathematics correctness (BLOCKING) ==="
python3 qa/answer_check.py manuscript/*.md || rc=1
python3 qa/distractor_check.py manuscript/*.md || rc=1
python3 qa/calc_check.py manuscript/*.md || rc=1

echo; [ $rc -eq 0 ] && echo "ALL GATES PASS" || echo "GATES FAILED"; exit $rc
