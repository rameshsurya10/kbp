"""Internal-jargon gate (EA3-2026, added 2026-11-26).

The production pipeline has its own vocabulary: the source cache (refcache,
"as cached", "read from the cached text"), the KEY-FACTS file and its GAP rows,
drafting notes, lanes, SME ledgers, TODO markers, [VERIFY ...] tags, FACT-CHECK
and ESCALATE codes, and the controller. None of it may print. A leak ("Based on
the IRS payment-plan page as cached") reached two items before this gate
existed (Exam 1 Q61, Ch9 Q6).

Scanned: the PRINTED text of every manuscript file, i.e. everything outside
HTML comments (stripped at build) and outside [VERIFY: ...] tags (removed by
strip_verify.py before the publish build). A built PDF's text may be given too;
there VERIFY tags must already be gone, so a "VERIFY" hit counts.

Words that are also ordinary English are matched only in their pipeline sense:
"ledger" only as an SME/review ledger ("ledger row", "SME ledger", "the
ledger says"), never a client's general ledger; "drafting" only as "drafting
notes"/"drafting audit"/"drafting mode", never drafting a will or a protest
letter; "lane" only as a writing lane ("d1 lane", "exam lane", "lane writer");
"GAP", "TODO", "VERIFY", "FACT-CHECK" and "ESCALATE" only in capitals.

Usage:
    python3 qa/internal_jargon.py manuscript/*.md [output/BOOK.pdf ...]
Exit 1 on any hit.
"""
import re
import subprocess
import sys
from pathlib import Path

# (label, pattern). Case-insensitive unless the pattern sets (?-i:...).
JARGON = [
    ("cache", r"\bcached\b|\bre-?cached\b|\bcache[sd]? (?:text|page|file|copy|row)"),
    ("refcache", r"\brefcache\b"),
    ("key-facts", r"\bkey-facts\b|(?-i:\bKEY FACTS\b)"),   # "Key facts:" in prose is fine
    ("gap-row", r"(?-i:\bGAP\b)"),
    ("todo", r"(?-i:\bTODO\b)"),
    ("verify-tag", r"(?-i:\bVERIFY\b)"),
    ("fact-check", r"(?-i:\bFACT-CHECK\b)"),
    ("escalate", r"(?-i:\bESCALATE\b)"),
    ("controller", r"\bcontroller\b"),
    ("lane", r"\b(?:d[1-4]|exam|chapter|writing|drafting) lanes?\b|\blanes? (?:writer|agent|draft)s?\b"),
    ("ledger", r"\b(?:SME|review|source|verification) ledgers?\b|\bledger (?:rows?|entr(?:y|ies)|codes?)\b"
               r"|\bthe ledger (?:says|shows|records|row)\b|\bsme/\d"),
    ("drafting", r"\bdrafting[- ](?:notes?|audit|mode|comment)\b|\bmid-draft\b|\bdrafts/exam"),
]
JARGON_RE = re.compile("|".join(f"(?P<g{i}>{p})" for i, (_, p) in enumerate(JARGON)), re.I)
LABELS = {f"g{i}": label for i, (label, _) in enumerate(JARGON)}

COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
VERIFY_TAG_RE = re.compile(r"\[VERIFY:[^\]]*\]")


def _blank(m: re.Match) -> str:
    """Replace a match with spaces, keeping newlines so line numbers stay true."""
    return re.sub(r"[^\n]", " ", m.group())


def printed_text(md: str) -> str:
    """The text that prints: comments and VERIFY tags blanked, line structure kept."""
    return VERIFY_TAG_RE.sub(_blank, COMMENT_RE.sub(_blank, md))


def scan(text: str) -> list[tuple[int, str, str]]:
    """(line number, label, matched text) for every jargon hit in printed text."""
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for m in JARGON_RE.finditer(line):
            hits.append((n, LABELS[m.lastgroup], m.group()))
    return hits


def read(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        return subprocess.run(["pdftotext", "-layout", str(path), "-"],
                              capture_output=True, text=True, check=True).stdout
    return printed_text(path.read_text(encoding="utf-8"))


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    total = 0
    for name in argv:
        path = Path(name)
        hits = scan(read(path))
        for n, label, text in hits:
            print(f"JARGON {path}:{n}: [{label}] {text!r}")
        total += len(hits)
    print(f"internal_jargon: {total} hit(s) in {len(argv)} file(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
