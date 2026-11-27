"""
strip_verify.py — remove [VERIFY...] SME-review tags from the manuscript
before a KDP publish build, without ever touching the SME-facing manuscript.

WHY THIS EXISTS (see .superpowers/sdd/pp-FINAL-REVIEW.md, finding I2):

manuscript/*.md carries inline [VERIFY...] tags so the SME reviewer can see
exactly which facts/locations are still unconfirmed. That's correct DURING
review. But the review found the tags sit on the CORRECT answer-key option in
68 of 68 sampled tagged items (100%) — so any tag left in a published book is
a direct answer-key leak to the reader. The tags must be gone before publish,
and stripping them is dangerous to do by hand (633+ occurrences, wrapping
across source lines, two different bracket shapes) — hence this tool.

WHAT IT DOES
    1. Reads every manuscript/*.md file.
    2. Writes a stripped copy of each to manuscript-publish/*.md — the
       SME-facing manuscript/ directory is opened read-only and is NEVER
       written to by this script.
    3. Removes every bracket span that contains the word VERIFY, case-
       insensitive, wherever VERIFY sits inside the brackets:
         - [VERIFY]
         - [VERIFY market]
         - [VERIFY — Ch 9 §9.6]
         - [VERIFY the exact governing-rate rule against API 510's own
           guidance]                         (long free-text form)
         - [RP 571 3.11 — VERIFY]            (VERIFY at the END of the tag —
                                               a second tag shape found in
                                               21-sim-exam-closed-book.md that
                                               a naive "starts with [VERIFY"
                                               regex would miss entirely)
       including tags whose bracket content spans a source-line wrap (the
       manuscript hard-wraps prose at ~100 chars, so a long tag routinely
       lands half on one line and half on the next).
    4. Cleans up the whitespace/punctuation left behind: collapses the
       runs of space/tab/single-newline immediately touching a removed tag
       down to at most one separator, and drops that separator entirely
       when it would otherwise leave a space before closing punctuation
       ( . , ; : ! ? ) ] } * ) or immediately after an opening bracket/quote.
    5. Verifies the result (see verify_output() below) and exits non-zero,
       printing exactly what failed, if any check does not hold.

WHAT IT DELIBERATELY DOES NOT DO
    - It does not alter option text, key letters, numeric values, or any
      other content. The only edits are: delete a VERIFY-tagged bracket
      span; adjust immediately-adjacent whitespace/punctuation spacing.
    - It does not strip <!-- drafting-notes --> HTML comments or otherwise
      reproduce generate_book.py's clean_chapter() step — that stays a
      build-time concern. A handful of VERIFY-bracket mentions that live
      inside drafting-notes comments (e.g. "[VERIFY] tags in this chapter")
      DO get stripped by this tool (they match the same bracket pattern),
      which is harmless either way since those comments never reach the
      rendered book. See KNOWN RESIDUE in verify_output()'s report for the
      one bare, non-bracketed "VERIFY" mention this tool intentionally
      leaves untouched (it's inside a drafting-notes comment and is not a
      tag — see below).
    - It does not run a publish build. Use --build to do so explicitly.

USAGE
    python3 strip_verify.py              # strip + verify, write manuscript-publish/
    python3 strip_verify.py --check-only # verify an existing manuscript-publish/ without rewriting it
    python3 strip_verify.py --build      # strip + verify, THEN build the PDF from manuscript-publish/
                                          # (equivalent two-step: run this script, then
                                          #  MANUSCRIPT_DIR_OVERRIDE=manuscript-publish
                                          #  python3 generate_book.py --pdf)
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
SOURCE_DIR = PROJECT_ROOT / "manuscript"
PUBLISH_DIR = PROJECT_ROOT / "manuscript-publish"

# ---------------------------------------------------------------------------
# Tag matching
# ---------------------------------------------------------------------------

# A VERIFY tag is a bracket span containing the whole word VERIFY anywhere
# inside it, case-insensitive. Manuscript brackets never nest (verified by a
# from-scratch scan: 0 nested, 0 unclosed across all 23 files), so excluding
# '[' and ']' from the inner character class is sufficient to land exactly on
# the tag's own closing bracket — it also naturally spans newlines, since a
# character class matches '\n' without needing re.DOTALL.
TAG_CORE = r"\[[^\[\]]*\bVERIFY\b[^\[\]]*\]"

# Whitespace immediately touching the tag that's safe to fold away: spaces and
# tabs ONLY — never a newline.
#
# A newline is load-bearing in this manuscript: it is what separates one MCQ
# option line from the next. An earlier version of this pattern folded away a
# single non-paragraph-break newline, which meant a tag sitting at the end of
# an option line ("B. ...inspectors [VERIFY]\nC. Welders...") consumed the
# newline and glued option C onto option B — silently merging 52 items down from
# four options to three in the built book. Tags that WRAP across a source-line
# boundary are already handled by TAG_CORE itself, whose character class
# matches '\n' inside the brackets, so folding newlines here buys nothing and
# costs correctness.
_WS_UNIT = r"[ \t]"
_LEAD = rf"(?:{_WS_UNIT})*"
_TRAIL = rf"(?:{_WS_UNIT})*"

# Adjacent tags ("[VERIFY: A] [VERIFY: B]") are removed as one span, so the
# single joiner below is not doubled into "—  text" (Task 12 review M6).
FULL_TAG_RE = re.compile(_LEAD + TAG_CORE + rf"(?:(?:{_WS_UNIT})*" + TAG_CORE + ")*" + _TRAIL, re.IGNORECASE)
TAG_COUNT_RE = re.compile(TAG_CORE, re.IGNORECASE)

# After a tag + its adjacent whitespace is deleted, decide whether to leave
# a single space joining what's now adjacent, or nothing at all.
CLOSE_NO_SPACE = set(".,;:!?)]}*")
OPEN_NO_SPACE = set("([{\"'“‘")


def strip_verify_tags(text: str) -> tuple[str, int]:
    """Remove every VERIFY-bracket tag from `text`. Returns (new_text, count)."""
    pieces: list[str] = []
    last_end = 0
    count = 0
    for m in FULL_TAG_RE.finditer(text):
        start, end = m.start(), m.end()
        prev_char = text[start - 1] if start > 0 else ""
        next_char = text[end] if end < len(text) else ""
        if next_char in CLOSE_NO_SPACE or next_char in ("", "\n"):
            joiner = ""
        elif prev_char in OPEN_NO_SPACE or prev_char == "":
            joiner = ""
        else:
            joiner = " "
        pieces.append(text[last_end:start])
        pieces.append(joiner)
        last_end = end
        count += len(TAG_COUNT_RE.findall(m.group(0)))
    pieces.append(text[last_end:])
    return "".join(pieces), count


# ---------------------------------------------------------------------------
# Item-count / key-letter invariants (mirrors generate_book.py's own regexes
# so the counts this tool checks are the same ones the build script cares
# about — see OPTION_LINE / QUIZ_STEM_LINE / QUIZ_KEY_LINE / FLASH_LINE there)
# ---------------------------------------------------------------------------

STEM_RE = re.compile(r"^\*\*Q(\d+)\.", re.MULTILINE)
KEY_RE = re.compile(r"^\*\*Q(\d+):\s*([A-D])\b", re.MULTILINE)
FLASH_RE = re.compile(r"^\*\*(\d+)\.\s", re.MULTILINE)


# This book's (Enrolled Agent (EA) Exam Part 3 Study Guide: Representation, Practices and Procedures, EA3-2026) target source total across
# manuscript/*.md is 800 items: 500 chapter items (02-13) + three 100-item
# practice exams (14, 15, 16); qa/domain_mix.py BOOK_TOTAL is the same number. No flashcards: a paragraph starting "**1. " is counted by
# FLASH_RE and FAILS this check (a trap hit on an earlier book), so procedure
# steps use a plain "1. " list or "**Step 1:**". Item counts are printed on the
# cover and in the subtitle, so they are never cut. Re-confirm against the
# built manuscript at the final gate.
EXPECTED_TOTALS = {"stems": 800, "keys": 800, "flash": 0}


def extract_counts(text: str) -> dict:
    return {
        "stems": len(STEM_RE.findall(text)),
        "keys": len(KEY_RE.findall(text)),
        "flash": len(FLASH_RE.findall(text)),
    }


def extract_key_letters(text: str) -> list[tuple[str, str]]:
    """(question number, key letter) pairs in source order — used to prove
    stripping never touched an answer letter."""
    return [(n, letter) for n, letter in KEY_RE.findall(text)]


# ---------------------------------------------------------------------------
# Strip + write
# ---------------------------------------------------------------------------


def run_strip() -> dict[str, str]:
    """Strip every manuscript/*.md into manuscript-publish/*.md. Returns
    {filename: original_text} for use by verify_output()."""
    if not SOURCE_DIR.is_dir():
        raise SystemExit(f"manuscript dir not found: {SOURCE_DIR}")
    PUBLISH_DIR.mkdir(parents=True, exist_ok=True)

    originals: dict[str, str] = {}
    total_tags = 0
    for path in sorted(SOURCE_DIR.glob("*.md")):
        original = path.read_text(encoding="utf-8")
        stripped, n = strip_verify_tags(original)
        (PUBLISH_DIR / path.name).write_text(stripped, encoding="utf-8")
        originals[path.name] = original
        total_tags += n
        print(f"  {path.name}: removed {n} tag(s)")
    print(f"✓ stripped {total_tags} VERIFY tag(s) across {len(originals)} files "
          f"→ {PUBLISH_DIR}")
    return originals


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------


def _normalize_for_diff(text: str) -> str:
    """Remove tags, then collapse all whitespace to single spaces and drop
    space-before-closing-punctuation — the same spacing latitude
    strip_verify_tags() is allowed to take. Two texts that normalize to the
    same string differ from each other by *nothing but* tag removal and
    whitespace/punctuation spacing."""
    text = FULL_TAG_RE.sub(" ", text)
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r" +([.,;:!?)\]}*])", r"\1", text)
    text = re.sub(r"([([{\"'“‘]) +", r"\1", text)
    return text.strip()


def verify_output(originals: dict[str, str]) -> bool:
    ok = True
    print("\n--- verification ---")

    # 1. Zero VERIFY-tag-bracket residue.
    residue_files = []
    for path in sorted(PUBLISH_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if FULL_TAG_RE.search(text) or re.search(r"\[[^\[\]]*\bVERIFY\b[^\[\]]*\]", text, re.IGNORECASE):
            residue_files.append(path.name)
    if residue_files:
        ok = False
        print(f"✗ FAIL: VERIFY-bracket tag residue remains in: {residue_files}")
    else:
        print("✓ zero VERIFY-bracket tags remain in manuscript-publish/*.md")

    # 2. Bare ALL-CAPS "VERIFY" outside brackets and outside HTML comments —
    #    this is the one shape a tag could hide in without matching the
    #    bracket pattern. Report bare mentions of any case for transparency,
    #    but only fail on ALL-CAPS ones sitting in real (non-comment) text.
    bare_all_caps_in_body = []
    bare_other_total = 0
    for path in sorted(PUBLISH_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        comment_spans = [m.span() for m in re.finditer(r"<!--.*?-->", text, re.DOTALL)]

        def in_comment(pos: int) -> bool:
            return any(s <= pos < e for s, e in comment_spans)

        for m in re.finditer(r"\bVERIFY\b", text, re.IGNORECASE):
            # already-excluded: matches that are part of a surviving bracket
            # tag would have failed check 1 above; here we only see bare
            # (non-bracket) mentions since all bracket ones were removed.
            token = m.group(0)
            if token.isupper():
                if not in_comment(m.start()):
                    bare_all_caps_in_body.append((path.name, m.start()))
            else:
                bare_other_total += 1

    if bare_all_caps_in_body:
        ok = False
        print(f"✗ FAIL: bare ALL-CAPS VERIFY found outside comments/tags: {bare_all_caps_in_body}")
    else:
        print("✓ zero bare ALL-CAPS VERIFY tokens outside comments/tags "
              f"(informational: {bare_other_total} ordinary lowercase/mixed-case "
              "uses of the English word \"verify\" remain in body prose — expected, "
              "not a tag, left untouched per spec)")

    # 3. Item counts unchanged (EXPECTED_TOTALS, and matching per-file counts
    #    too).
    src_totals = {"stems": 0, "keys": 0, "flash": 0}
    pub_totals = {"stems": 0, "keys": 0, "flash": 0}
    count_mismatches = []
    for fname, original in originals.items():
        stripped = (PUBLISH_DIR / fname).read_text(encoding="utf-8")
        c_src = extract_counts(original)
        c_pub = extract_counts(stripped)
        for k in src_totals:
            src_totals[k] += c_src[k]
            pub_totals[k] += c_pub[k]
        if c_src != c_pub:
            count_mismatches.append((fname, c_src, c_pub))
    if count_mismatches:
        ok = False
        print(f"✗ FAIL: item-count mismatch: {count_mismatches}")
    else:
        print(f"✓ item counts unchanged: stems {pub_totals['stems']}, "
              f"keys {pub_totals['keys']}, flashcards {pub_totals['flash']}")
    if pub_totals != EXPECTED_TOTALS:
        ok = False
        print(f"✗ FAIL: expected {EXPECTED_TOTALS}, got {pub_totals}")

    # 4. Key letters byte-identical, in order, per file.
    letter_mismatches = []
    for fname, original in originals.items():
        stripped = (PUBLISH_DIR / fname).read_text(encoding="utf-8")
        src_letters = extract_key_letters(original)
        pub_letters = extract_key_letters(stripped)
        if src_letters != pub_letters:
            letter_mismatches.append(fname)
    if letter_mismatches:
        ok = False
        print(f"✗ FAIL: answer-key letters changed in: {letter_mismatches}")
    else:
        print("✓ all answer-key letters byte-identical to source, in order")

    # 5. Diff summary: normalized (tags removed, whitespace collapsed) source
    #    must equal normalized stripped output — proves the only difference
    #    between source and stripped-output is tag removal + whitespace/
    #    punctuation cleanup, nothing else.
    content_mismatches = []
    for fname, original in originals.items():
        stripped = (PUBLISH_DIR / fname).read_text(encoding="utf-8")
        if _normalize_for_diff(original) != _normalize_for_diff(stripped):
            content_mismatches.append(fname)
    if content_mismatches:
        ok = False
        print(f"✗ FAIL: non-tag/non-whitespace content changed in: {content_mismatches}")
    else:
        print("✓ diff summary: every changed file differs from its source by "
              "tag removal + whitespace/punctuation cleanup only (independently "
              "verified by normalizing both sides and comparing)")

    return ok


def check_only() -> bool:
    """Verify an existing manuscript-publish/ against manuscript/ without
    regenerating it."""
    if not PUBLISH_DIR.is_dir():
        raise SystemExit(f"{PUBLISH_DIR} does not exist — run without --check-only first.")
    originals = {p.name: p.read_text(encoding="utf-8") for p in sorted(SOURCE_DIR.glob("*.md"))}
    return verify_output(originals)


# ---------------------------------------------------------------------------
# Optional publish build from manuscript-publish/
# ---------------------------------------------------------------------------


def run_build() -> None:
    """Invoke generate_book.py against manuscript-publish/ instead of
    manuscript/, via the MANUSCRIPT_DIR_OVERRIDE env var generate_book.py
    honors. Equivalent manual two-step:

        python3 strip_verify.py
        MANUSCRIPT_DIR_OVERRIDE=manuscript-publish python3 generate_book.py --pdf
    """
    env = dict(os.environ)
    env["MANUSCRIPT_DIR_OVERRIDE"] = str(PUBLISH_DIR)
    print(f"\n→ building publish PDF from {PUBLISH_DIR} ...")
    subprocess.run([sys.executable, str(PROJECT_ROOT / "generate_book.py"), "--pdf"],
                    cwd=PROJECT_ROOT, env=env, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check-only", action="store_true",
                         help="verify an existing manuscript-publish/ without rewriting it")
    parser.add_argument("--build", action="store_true",
                         help="after stripping + verifying, build the publish PDF from manuscript-publish/")
    args = parser.parse_args()

    if args.check_only:
        ok = check_only()
    else:
        originals = run_strip()
        ok = verify_output(originals)

    if not ok:
        print("\n✗ strip_verify.py FAILED — see failures above. "
              "manuscript-publish/ is NOT safe to build from.")
        return 1

    print("\n✓ strip_verify.py PASSED — manuscript-publish/ is clean.")

    if args.build:
        run_build()

    return 0


if __name__ == "__main__":
    sys.exit(main())
