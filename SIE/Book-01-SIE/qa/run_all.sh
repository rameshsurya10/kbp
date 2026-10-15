#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
#
# SIE Exam Study Guide 2027 (SIE Book 1). Cloned 2026-10-13 from the Phlebotomy
# Book 1 run_all.sh; the SIE gates (outline_coverage, sie_calc, fig_order_check,
# source_domain_check) were added in SIE Task 2. Every gate runs against
# whatever manuscript/*.md files are present, so it stays correct as chapters
# land. Until the manuscript is written, several gates correctly FAIL on item
# counts (exam_sections 1/75, section_mix 1/75, intra_overlap with < 2 chapters,
# answer_check with 0 math items) -- expected, and NOT a crash; only a Python
# traceback here is a real failure to fix.
#
# This book has no reserve pool: every manuscript/*.md file is real book content.
set -u; cd "$(dirname "$0")/.."; rc=0

# The one related book on the account (same pen name, shared finance and law
# vocabulary). NO TEXT REUSE: no item and no 12+-word run may be carried over
# from it (plan "NO TEXT REUSE").
PSI=../../RealEstate-PSI/Book-01-National/manuscript

# Run a qa/ gate; a missing gate script FAILS (never skipped).
gate() {
  local script="qa/$1"; shift
  if [ ! -f "$script" ]; then
    echo "MISSING $script"; rc=1; return
  fi
  python3 "$script" "$@" || rc=1
}

echo "=== per-file structural gates ==="
for f in manuscript/*.md; do
  [ -f "$f" ] || continue
  case "$(basename "$f")" in
    00-*|00b-*|01-*|99-*) continue ;;  # front matter, Ch1 and back matter carry no quiz items
  esac
  case "$(basename "$f")" in
    18-*|19-*)  # one timed 75-item section per exam: sequence gates on the WHOLE file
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
gate intra_overlap.py manuscript
gate cross_dupe.py manuscript          # item-level copies inside this book, incl. both exams
gate fig_credit_check.py manuscript/*.md
gate fig_width_check.py manuscript/*.md     # placed {width=} = design width (7 pt floor)
gate source_domain_check.py manuscript/*.md  # no secondary/vendor domains, no other company's mark
gate source_overlap.py manuscript/*.md      # no 12+-word run shared with the refcache
gate giveaway_check.py manuscript           # exams vs teaching, rationales, chapter items, glossary
gate section_mix.py manuscript              # exams exactly 12/33/23/7; chapter tags (counts gated with --strict at final QA)
gate outline_coverage.py manuscript         # every chapter item's TEACH anchor + outline code
gate sie_calc.py manuscript/*.md            # calc annotations recompute
gate fig_order_check.py manuscript --drafting   # DRAFTING mode while chapters land out of order; Task 22 removes --drafting (strict: no gaps, every SVG placed)

echo "=== cross-book gates (PSI Real Estate) ==="
gate cross_dupe.py manuscript/*.md --also "$PSI"
gate source_overlap.py manuscript/*.md --ref "$PSI"

echo "=== mathematics correctness (BLOCKING) ==="
gate answer_check.py manuscript/*.md
gate distractor_check.py manuscript/*.md
gate calc_check.py manuscript/*.md

echo "=== shared_runs >= 7 words vs PSI RE (REPORT ONLY; read by hand, target 0 apart from stock stems) ==="
python3 qa/shared_runs.py 7 manuscript/*.md "$PSI" | grep -v ": 0 runs" || true

echo "=== shared_runs >= 7 words vs the refcache (REPORT ONLY; rule text, the outline and fact-check pages) ==="
python3 qa/shared_runs.py 7 manuscript/*.md tools/refcache | grep -v ": 0 runs" || true

echo; [ $rc -eq 0 ] && echo "ALL GATES PASS" || echo "GATES FAILED"; exit $rc
