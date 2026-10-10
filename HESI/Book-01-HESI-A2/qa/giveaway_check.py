"""Check that teaching prose and the glossary do not hand over item answers.

Book-agnostic form (HESI Task 2, fix round 0). The TEAS original hardcoded
06-english.md, 08/09-practice-test files and Q118-Q150; this version is driven
entirely by the CONFIG block below, and a missing file is skipped, never a crash.

What is compared:
  - Teaching prose = every TEACH_GLOB chapter file with its items, answer keys
    and HTML comments removed.
  - Glossary = the GLOSSARY_HEADING section of BACK_FILE, when present.
  - A CHAPTER item (TEACH_GLOB file) is probed against its OWN chapter's
    teaching prose -- ADVISORY: hits print as "WARN" and do not fail.
  - An EXAM item (EXAM_GLOB file) is probed against ALL teaching prose, ALL
    chapter answer rationales, plus the glossary -- BLOCKING: hits print as "GIVEAWAY" and exit 1.
  (Controller ruling, HESI Task 2: teaching-chapter items legitimately test
  what the chapter just taught; only the exam must be un-answerable by recall.)

Probes per item (the TEAS logic, unchanged):
  - the keyed option's text, when it is two or more words (phrase match);
  - the keyed option's text, when it is one word, unless that word IS the rule
    being taught (RULE_WORDS: e.g. "fewer", "well", "lie", "accept");
  - the item's target terms -- the word or word part the item is built on --
    declared in the item block as <!-- TARGET: term1, term2 --> (this replaces
    the TEAS hardcoded TARGETS table);
  - a stem-quoted term ("What does X mean?").
A hit means the item can be answered by recalling a teaching line instead of
applying the rule. Exit 1 on any EXAM hit; chapter hits are WARN only.

Which items are probed: items whose <!-- TAG: ... --> is in CHECK_TAGS, plus
untagged items. TEAS ran this on English items only, for a reason that still
holds: a science or math key (e.g. "mitochondrion", "2") necessarily appears
in the teaching that explains it, so probing it would flag correct teaching,
not a giveaway. Set CHECK_TAGS = None to probe every item.

Usage: python3 qa/giveaway_check.py [manuscript_dir]
"""
import re
import sys
from pathlib import Path

# ---- CONFIG ---------------------------------------------------------------
TEACH_GLOB = "0[2-8]*.md"          # teaching chapters (their items are chapter items)
EXAM_GLOB = "09-*.md"              # full-length practice exam file(s)
BACK_FILE = "99-back-matter.md"
GLOSSARY_HEADING = r"^# Glossary\b"  # section runs to the next "# " heading
CHECK_TAGS = {"vocab", "grammar"}  # None = probe every item
# One-word keys that are the taught rule itself (the rule must name them).
RULE_WORDS = {"lie", "accept", "instead", "well", "fewer", "editing"}
# ---------------------------------------------------------------------------

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*\s*(.*)$")
KEY = re.compile(r"^\*\*Q(\d+):\s*([A-D])\*\*")
OPT = re.compile(r"^([A-D])\.\s+(.*)$")
COMMENT = re.compile(r"<!--.*?-->", re.S)
TAG = re.compile(r"<!--\s*TAG:\s*([\w-]+)\s*-->")
TARGET = re.compile(r"<!--\s*TARGET:\s*(.*?)\s*-->")
STEM_TERM = re.compile(r"What does (?:the \w+ )?([\w-]+) mean")


def norm(s: str) -> str:
    return " " + re.sub(r"[^a-z0-9]+", " ", s.lower()).strip() + " "


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def teaching_prose(text: str) -> str:
    out = []
    for line in COMMENT.sub(" ", text).splitlines():
        if STEM.match(line) or KEY.match(line) or OPT.match(line) or line.startswith("### Answer key"):
            continue
        out.append(line)
    return norm("\n".join(out))


def rationale_prose(text: str) -> str:
    """Answer-explanation text of a chapter's items (the "**Qn: X** --" lines).

    Readers see every chapter rationale (they print at the chapter end), so an
    exam key or target named there is as much a giveaway as one in the teaching.
    Added 2026-10-05 after exam Q143 (metastasize) was handed over by Ch4 Q6's
    rationale, which the teaching-only haystack could not see.
    """
    out = [KEY.sub(" ", l) for l in COMMENT.sub(" ", text).splitlines() if KEY.match(l)]
    return norm("\n".join(out))


def glossary(mdir: Path) -> str:
    back = read(mdir / BACK_FILE)
    m = re.search(GLOSSARY_HEADING, back, re.M)
    if not m:
        return " "
    rest = back[m.end():]
    e = re.search(r"^# ", rest, re.M)
    return norm(COMMENT.sub(" ", rest[:e.start()] if e else rest))


def items(text: str):
    """Yield (q, stem, key_text, tag, targets) for every keyed item."""
    lines = text.splitlines()
    keys = {int(m.group(1)): m.group(2) for l in lines for m in [KEY.match(l)] if m}
    starts = [i for i, l in enumerate(lines) if STEM.match(l)]
    for n, i in enumerate(starts):
        block = lines[i:starts[n + 1] if n + 1 < len(starts) else len(lines)]
        m = STEM.match(lines[i])
        q = int(m.group(1))
        opts = {}
        for l in block[1:]:
            o = OPT.match(l)
            if o and o.group(1) not in opts:
                opts[o.group(1)] = o.group(2).strip()
        if keys.get(q) not in opts:
            continue
        btext = "\n".join(block)
        t = TAG.search(btext)
        targets = [x.strip() for tm in TARGET.finditer(btext) for x in tm.group(1).split(",") if x.strip()]
        yield q, m.group(2), opts[keys[q]], (t.group(1) if t else None), targets


def probes(stem: str, key: str, targets: list):
    out = []
    k = norm(key).strip()
    if k and (len(k.split()) >= 2 or k not in RULE_WORDS):
        out.append(("key", k))
    out += [("target", t) for t in targets]
    m = STEM_TERM.search(stem)
    if m:
        out.append(("stem term", m.group(1).lower()))
    return out


def check(fname: str, text: str, haystack: str, where: str, label: str):
    hits = checked = 0
    for q, stem, key, tag, targets in items(text):
        if CHECK_TAGS is not None and tag is not None and tag not in CHECK_TAGS:
            continue
        checked += 1
        for kind, p in probes(stem, key, targets):
            np = norm(p).strip()
            if np and f" {np} " in haystack:
                hits += 1
                print(f"{label} {fname} Q{q}: {kind} \"{p}\" appears in {where}")
    return hits, checked


def main() -> int:
    mdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "manuscript"
    chapters = sorted(mdir.glob(TEACH_GLOB))
    exams = sorted(mdir.glob(EXAM_GLOB))
    texts = {p.name: read(p) for p in chapters + exams}
    teach = {p.name: teaching_prose(texts[p.name]) for p in chapters}
    hits = warns = n_ch = n_ex = 0
    for p in chapters:
        w, c = check(p.name, texts[p.name], teach[p.name], f"{p.name} teaching (advisory)", "WARN")
        warns += w; n_ch += c
    all_teach = ("".join(teach.values()) + glossary(mdir)
                 + "".join(rationale_prose(texts[p.name]) for p in chapters))
    for p in exams:
        h, c = check(p.name, texts[p.name], all_teach, "chapter teaching, rationales or the glossary", "GIVEAWAY")
        hits += h; n_ex += c
    if not exams:
        print(f"no {EXAM_GLOB} exam file yet: 0 exam test items")
    print(f"teaching files: {len(chapters)}   {n_ch + n_ex} test items checked "
          f"({n_ch} chapter, {n_ex} exam; tags {sorted(CHECK_TAGS) if CHECK_TAGS else 'all'} + untagged)")
    if n_ch + n_ex == 0:
        print("0 test items")
    print(f"giveaway_check: {hits} exam finding(s)   gate 0   "
          f"({warns} advisory chapter WARN(s), not gated)")
    print("RESULT: PASS" if hits == 0 else "RESULT: FAIL")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
