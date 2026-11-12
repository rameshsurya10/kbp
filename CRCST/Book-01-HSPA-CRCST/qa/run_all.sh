#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
#
# CRCST Exam Study Guide 2027 (CRCST Book 1). Ported 2026-11-03 from CCMA
# Book 1's run_all.sh (itself from SIE Book 1 and Phlebotomy Book 1).
# domain_mix is keyed to the 7 CRCST content sections (s1-s7); outline_coverage
# to the 143 S1 content-outline codes (section.roman.letter). Every gate runs
# against whatever manuscript/*.md files are present, so it stays correct as
# chapters land.
#
# SCAFFOLD STATE (2026-11-03): manuscript/ holds 18 stubs (heading + a
# drafting-notes comment, zero items). Zero-item exam stubs report PENDING in
# exam_sections.py and domain_mix.py (pass --strict at final QA to fail them);
# listing_consistency.py is PENDING until the PDF, KDP-LISTING.md and
# cover_wrap.py exist. The gates that refuse to pass on nothing (intra_overlap,
# cross_dupe, answer_check, distractor_check, calc_check: "a gate matching
# nothing is not a gate") are reported PENDING by need_items() below ONLY while
# the whole manuscript has zero item stems; the moment the first item lands
# they run and gate normally. Only a Python traceback is a crash to fix.
#
# This book has no reserve pool: every manuscript/*.md file is real book content.
set -u; cd "$(dirname "$0")/.."; rc=0

# The sibling books on the account under the same pen name (Leah Brennan),
# overlapping in infection control, OSHA, PPE, HIPAA and communication. NO TEXT
# REUSE: no item and no 12+-word run may be carried over from either.
CCMA=../../CCMA/Book-01-NHA-CCMA/manuscript
CPT=../../Phlebotomy/Book-01-NHA-CPT/manuscript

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
    15-*|16-*)  # one timed 150-item section per exam: sequence gates on the WHOLE file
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
need_items cross_dupe.py manuscript          # item-level copies inside this book, incl. both exams
gate fig_credit_check.py manuscript/*.md
gate fig_width_check.py manuscript/*.md     # placed {width=} = design width (7 pt floor)
gate source_domain_check.py manuscript/*.md  # no secondary/vendor domains, no CRCST(R)/HSPA(R)/IAHCSMM(R), no "HSPA-approved"
gate source_overlap.py manuscript/*.md      # no 12+-word run shared with the refcache (incl. HSPA's own documents)
gate giveaway_check.py manuscript           # exams vs teaching, rationales, chapter items, glossary
gate domain_mix.py manuscript               # exams exactly the 150-item S1 split; chapter tags (counts gated with --strict at final QA)
gate outline_coverage.py manuscript         # every chapter item's TEACH anchor + S1 outline code
gate fig_order_check.py manuscript --drafting   # DRAFTING mode while chapters land out of order; final QA removes --drafting
gate listing_consistency.py                 # PENDING (exit 0) until the PDF, KDP-LISTING.md and cover_wrap.py exist; --final before upload

echo "=== cross-book gates (CCMA and CPT, same pen name) ==="
need_items cross_dupe.py manuscript/*.md --also "$CCMA" --also "$CPT"
gate source_overlap.py manuscript/*.md --ref "$CCMA" --ref "$CPT"

echo "=== mathematics correctness (BLOCKING) ==="
need_items answer_check.py manuscript/*.md
need_items distractor_check.py manuscript/*.md
need_items calc_check.py manuscript/*.md

echo "=== shared_runs >= 7 words vs the sibling books (REPORT ONLY; read by hand, target 0 apart from stock stems) ==="
python3 qa/shared_runs.py 7 manuscript/*.md "$CCMA" | grep -v ": 0 runs" || true
python3 qa/shared_runs.py 7 manuscript/*.md "$CPT" | grep -v ": 0 runs" || true

echo "=== shared_runs >= 7 words vs the refcache (REPORT ONLY; agency text and HSPA's documents) ==="
python3 qa/shared_runs.py 7 manuscript/*.md tools/refcache | grep -v ": 0 runs" || true

echo; [ $rc -eq 0 ] && echo "ALL GATES PASS$([ $pending -gt 0 ] && echo " ($pending PENDING: scaffold, 0 items)")" || echo "GATES FAILED"; exit $rc
