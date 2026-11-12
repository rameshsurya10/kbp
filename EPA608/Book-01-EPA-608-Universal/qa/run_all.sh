#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
#
# EPA 608 Universal Exam Study Guide 2027 (EPA608 Book 1). Ported 2026-11-12
# from CRCST Book 1's run_all.sh (itself from CCMA, SIE and Phlebotomy).
# domain_mix is keyed to the 4 EPA 608 test sections (core, t1, t2, t3; exams
# 25/25/25/25, chapters 200/80/140/80); outline_coverage to the 24 outline codes
# (C.1-C.7, I.1-I.4, II.1-II.6, III.1-III.7; PLAN.md section 3). Every gate
# runs against whatever manuscript/*.md files are present, so it stays correct
# as chapters land.
#
# SCAFFOLD STATE (2026-11-12): manuscript/ holds 16 stubs (heading + a
# drafting-notes comment, zero items). Zero-item exam stubs report PENDING in
# exam_sections.py and domain_mix.py (pass --strict at final QA to fail them);
# listing_consistency.py is PENDING until the PDF, KDP-LISTING.md and
# cover_wrap.py exist. The gates that refuse to pass on nothing (intra_overlap,
# cross_dupe, answer_check, distractor_check, calc_check: "a gate matching
# nothing is not a gate") are reported PENDING by need_items() below ONLY while
# the whole manuscript has zero item stems; the moment the first item lands
# they run and gate normally. Only a Python traceback is a crash to fix.
#
# NO CROSS-BOOK GATES: EPA608 has no same-field sibling book. The pen name
# Cole Brandt is shared with the WeldPass CWI and PressurePass API books
# (welding / pressure-vessel inspection, a different field), so cross_dupe
# --also / source_overlap --ref point at nothing. Add them here if a second
# HVAC/R book is ever written.
#
# This book has no reserve pool: every manuscript/*.md file is real book content.
set -u; cd "$(dirname "$0")/.."; rc=0

# Run a qa/ gate; a missing gate script FAILS (never skipped).
gate() {
  local script="qa/$1"; shift
  if [ ! -f "$script" ]; then
    echo "MISSING $script"; rc=1; return
  fi
  python3 "$script" "$@" || rc=1
}

# Scaffold state: zero **Qn.** stems in the whole manuscript.
ITEMS=$(cat manuscript/*.md 2>/dev/null | grep -c '^\*\*Q[0-9][0-9]*\.\*\*' || true)
pending=0
# need_items GATE ARGS...: run the gate, or report it PENDING while the manuscript has no items.
need_items() {
  if [ "${ITEMS:-0}" -eq 0 ]; then
    echo "PENDING qa/$1 (manuscript has 0 items; runs once the first item lands)"; pending=$((pending + 1))
  else
    gate "$@"
  fi
}
echo "manuscript item stems: $ITEMS"

echo "=== per-file structural gates ==="
for f in manuscript/*.md; do
  [ -f "$f" ] || continue
  case "$(basename "$f")" in
    00-*|00b-*|01-*|99-*) continue ;;  # front matter, Ch1 and back matter carry no quiz items
  esac
  case "$(basename "$f")" in
    12-*|13-*|14-*)  # one 100-item Universal exam per file: sequence gates on the WHOLE file
      echo "--- $f"; python3 qa/measure.py "$f" || rc=1
      python3 qa/exam_sections.py "$f" || rc=1 ;;
    *) echo "--- $f"; python3 qa/measure.py "$f" || rc=1 ;;
  esac
done

echo "=== whole-book gates ==="
gate absolutes.py manuscript/*.md
gate punct_tell.py manuscript/*.md
gate outlier_tell.py manuscript/*.md
gate padding_tell.py manuscript/*.md
need_items intra_overlap.py manuscript
need_items cross_dupe.py manuscript          # item-level copies inside this book, incl. all three exams
gate fig_credit_check.py manuscript/*.md
gate fig_width_check.py manuscript/*.md     # placed {width=} = design width (7 pt floor)
gate source_domain_check.py manuscript/*.md  # no vendor/blog domains, no "EPA-approved" study material, no "actual exam questions"
gate source_overlap.py manuscript/*.md      # no 12+-word run shared with the refcache (regulation and EPA page text)
gate giveaway_check.py manuscript           # exams vs teaching, rationales, chapter items, glossary, Key Dates and Numbers
gate domain_mix.py manuscript               # exams exactly 25/25/25/25 in section order; chapter tags (counts gated with --strict at final QA)
gate outline_coverage.py manuscript         # every chapter item's TEACH anchor + outline code
gate fig_order_check.py manuscript --drafting   # DRAFTING mode while chapters land out of order; final QA removes --drafting
gate listing_consistency.py                 # all inputs exist since 2026-11-12 (cover_wrap.py + KDP-LISTING.md); run --final before upload

echo "=== mathematics correctness (BLOCKING) ==="
need_items answer_check.py manuscript/*.md
need_items distractor_check.py manuscript/*.md
need_items calc_check.py manuscript/*.md

echo "=== shared_runs >= 7 words vs the refcache (REPORT ONLY; regulation and EPA page text) ==="
python3 qa/shared_runs.py 7 manuscript/*.md tools/refcache | grep -v ": 0 runs" || true

echo; [ $rc -eq 0 ] && echo "ALL GATES PASS$([ $pending -gt 0 ] && echo " ($pending PENDING: scaffold, 0 items)")" || echo "GATES FAILED"; exit $rc
