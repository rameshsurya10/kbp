#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
#
# Enrolled Agent (EA) Exam Part 1 Study Guide (EA1-2026). Cloned 2026-11-17
# from EPA608 Book 1's run_all.sh (itself from CRCST, CCMA, SIE and
# Phlebotomy). domain_mix is keyed to the 6 Part 1 domains (d1-d6; exams
# 16/20/20/18/13/13 in domain order, chapters 82/100/100/88/65/65);
# outline_coverage to the 46 outline codes (1.1-6.4; PLAN.md section 3). Every
# gate runs against whatever manuscript/*.md files are present, so it stays
# correct as chapters land.
#
# SCAFFOLD STATE (2026-11-17): manuscript/ holds 18 stubs (heading + a
# drafting-notes comment, zero items). Zero-item exam stubs report PENDING in
# exam_sections.py and domain_mix.py (pass --strict at final QA to fail them);
# listing_consistency.py is PENDING until the PDF, KDP-LISTING.md and
# cover_wrap.py exist. The gates that refuse to pass on nothing (intra_overlap,
# cross_dupe, answer_check, distractor_check, calc_check: "a gate matching
# nothing is not a gate") are reported PENDING by need_items() below ONLY while
# the whole manuscript has zero item stems; the moment the first item lands
# they run and gate normally. Only a Python traceback is a crash to fix.
#
# NO CROSS-BOOK GATES YET: Parts 2 and 3 are planned but not written. When a
# sibling EA book exists, add cross_dupe --also / source_overlap --ref here.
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
    14-*|15-*|16-*)  # one 100-item practice exam per file: sequence gates on the WHOLE file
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
gate source_domain_check.py manuscript/*.md  # no vendor/blog domains, no "official"/"IRS-approved" claims, no "actual exam questions", no old Prometric scale
gate internal_jargon.py manuscript/*.md     # no pipeline jargon in printed text (ported from EA3-2026, 2026-11-26)
gate source_overlap.py manuscript/*.md      # no 12+-word run shared with the refcache (IRC, IRS publications, PSI bulletin)
gate giveaway_check.py manuscript           # exams vs teaching, rationales, chapter items, glossary, Key 2026 Numbers
gate domain_mix.py manuscript               # exams exactly 16/20/20/18/13/13 in domain order; chapter tags (counts gated with --strict at final QA)
gate outline_coverage.py manuscript         # every chapter item's TEACH anchor + outline code
gate fig_order_check.py manuscript --drafting   # DRAFTING mode while chapters land out of order; final QA removes --drafting
gate listing_consistency.py                 # PENDING until the PDF, KDP-LISTING.md and cover_wrap.py exist; run --final before upload

echo "=== mathematics correctness (BLOCKING) ==="
need_items answer_check.py manuscript/*.md
need_items distractor_check.py manuscript/*.md
need_items calc_check.py manuscript/*.md

echo "=== shared_runs >= 7 words vs the refcache (REPORT ONLY; statute, IRS and PSI text) ==="
python3 qa/shared_runs.py 7 manuscript/*.md tools/refcache | grep -v ": 0 runs" || true

echo; [ $rc -eq 0 ] && echo "ALL GATES PASS$([ $pending -gt 0 ] && echo " ($pending PENDING: scaffold, 0 items)")" || echo "GATES FAILED"; exit $rc
