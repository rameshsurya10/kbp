#!/usr/bin/env bash
# Runs every gate. Exits non-zero if any fails.
set -u; cd "$(dirname "$0")/.."; rc=0
echo "=== per-file structural gates ==="
for f in manuscript/0[3-9]*.md manuscript/1[01]*.md manuscript/2[12]*.md; do
  [ -f "$f" ] || continue
  echo "--- $f"; python3 qa/measure.py "$f" || rc=1
done
echo "=== whole-book gates ==="
python3 qa/absolutes.py manuscript/*.md || rc=1
python3 qa/calc_check.py manuscript/*.md || rc=1
python3 qa/scenario_gate.py manuscript/0[3-9]*.md manuscript/2[12]*.md || rc=1
python3 qa/citation_check.py manuscript/*.md || rc=1
echo "=== cross-book duplicate-content gate (BLOCKING) ==="
python3 qa/intra_overlap.py manuscript || rc=1
python3 qa/overlap.py manuscript ../Book-01-Fire-Inspector-I/manuscript || rc=1
echo; [ $rc -eq 0 ] && echo "ALL GATES PASS" || echo "GATES FAILED"; exit $rc
