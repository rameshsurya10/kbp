#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
set -u; cd "$(dirname "$0")/.."; rc=0
echo "=== per-file structural gates ==="
for f in manuscript/0[2-9]*.md manuscript/1[0-2]*.md manuscript/2[12]*.md; do
  [ -f "$f" ] || continue
  echo "--- $f"; python3 qa/measure.py "$f" || rc=1
done
echo "=== whole-book gates ==="
python3 qa/absolutes.py manuscript/*.md || rc=1
python3 qa/intra_overlap.py manuscript || rc=1
echo "=== mathematics correctness (BLOCKING) ==="
python3 qa/answer_check.py manuscript/03-afqt-arithmetic-reasoning.md manuscript/04-afqt-math-knowledge.md manuscript/21-practice-test-1.md manuscript/22-practice-test-2.md || rc=1
python3 qa/distractor_check.py manuscript/03-afqt-arithmetic-reasoning.md manuscript/04-afqt-math-knowledge.md || rc=1
echo; [ $rc -eq 0 ] && echo "ALL GATES PASS" || echo "GATES FAILED"; exit $rc
