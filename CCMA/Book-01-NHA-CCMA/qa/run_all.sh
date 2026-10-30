#!/usr/bin/env bash
# Every gate. Exits non-zero if any fails.
#
# NHA CCMA Exam Study Guide 2027 (CCMA Book 1). Ported 2026-10-28 from SIE
# Book 1's run_all.sh (itself cloned from Phlebotomy Book 1). SIE-only gates
# dropped: sie_calc (finance formulas). section_mix is domain_mix here, keyed
# to the 12 CCMA domain/subdomain codes; outline_coverage is keyed to the CCMA
# test-plan task codes. Every gate runs against whatever manuscript/*.md files
# are present, so it stays correct as chapters land. Until the manuscript is
# written, several gates correctly FAIL on item counts (exam_sections n/150,
# domain_mix exam split, intra_overlap with < 2 chapters, answer_check with no
# math items) -- expected, and NOT a crash; only a Python traceback here is a
# real failure to fix.
#
# This book has no reserve pool: every manuscript/*.md file is real book content.
set -u; cd "$(dirname "$0")/.."; rc=0

# The related book on the account (same pen name, same exam publisher, heavy
# overlap in phlebotomy, infection control, HIPAA and communication). NO TEXT
# REUSE: no item and no 12+-word run may be carried over from it.
CPT=../../Phlebotomy/Book-01-NHA-CPT/manuscript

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
    17-*|18-*)  # one timed 150-item section per exam: sequence gates on the WHOLE file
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
gate source_domain_check.py manuscript/*.md  # no secondary/vendor domains, no CCMA(R)/NHA(R)/CMA misuse
gate source_overlap.py manuscript/*.md      # no 12+-word run shared with the refcache
gate giveaway_check.py manuscript           # exams vs teaching, rationales, chapter items, glossary
gate domain_mix.py manuscript               # exams exactly the 150-item test-plan split; chapter tags (counts gated with --strict at final QA)
gate outline_coverage.py manuscript         # every chapter item's TEACH anchor + test-plan task code
gate fig_order_check.py manuscript --drafting   # DRAFTING mode while chapters land out of order; final QA removes --drafting
gate listing_consistency.py                 # PENDING (exit 0) until the PDF, KDP-LISTING.md and cover exist; --final before upload

echo "=== cross-book gates (Phlebotomy / NHA CPT, same pen name) ==="
gate cross_dupe.py manuscript/*.md --also "$CPT"
gate source_overlap.py manuscript/*.md --ref "$CPT"

echo "=== mathematics correctness (BLOCKING) ==="
gate answer_check.py manuscript/*.md
gate distractor_check.py manuscript/*.md
gate calc_check.py manuscript/*.md

echo "=== shared_runs >= 7 words vs the CPT book (REPORT ONLY; read by hand, target 0 apart from stock stems) ==="
python3 qa/shared_runs.py 7 manuscript/*.md "$CPT" | grep -v ": 0 runs" || true

echo "=== shared_runs >= 7 words vs the refcache (REPORT ONLY; agency text, the test plan and fact-check pages) ==="
python3 qa/shared_runs.py 7 manuscript/*.md tools/refcache | grep -v ": 0 runs" || true

echo; [ $rc -eq 0 ] && echo "ALL GATES PASS" || echo "GATES FAILED"; exit $rc
