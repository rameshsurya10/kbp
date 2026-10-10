"""Check that Chapter 6 teaching and the back-matter glossary do not hand over
practice-test English answers.

For every English item in the two practice tests (Q118-Q150 of
08-practice-test-1.md and 09-practice-test-2.md) the check looks, in the
Chapter 6 TEACHING prose (items and answer keys excluded) and in the glossary
section of 99-back-matter.md, for:
  - the keyed option's text, when it is two or more words (phrase match);
  - the keyed option's text, when it is one word, unless that word IS the rule
    being taught (RULE_WORDS: e.g. "fewer", "well", "lie", "accept");
  - the item's target term (TARGETS below: the word or word part the item is
    built on, such as "endoscopy" or "nauseated"), or a stem-quoted term
    ("What does X mean?").
A hit means the item can be answered by recalling a teaching line instead of
applying the rule. Exit 1 on any hit.

Usage: python3 qa/giveaway_check.py [manuscript_dir]
"""
import re
import sys
from pathlib import Path

PT_FILES = ["08-practice-test-1.md", "09-practice-test-2.md"]
ENGLISH_RANGE = range(118, 151)
# One-word keys that are the taught rule itself (the rule must name them).
RULE_WORDS = {"lie", "accept", "instead", "well", "fewer", "editing"}
# Target terms each item is built on (key word, stem word, or example term).
TARGETS = {
    ("08", 120): ["necessary"],
    ("08", 131): ["nauseated"],
    ("08", 146): ["hypertension", "hyperkalemia"],
    ("08", 147): ["gastroenterologist", "gastroenterology"],
    ("08", 148): ["endoscopy"],
    ("08", 149): ["leukocyte"],
    ("08", 150): ["bilateral"],
    ("09", 118): ["definitely"],
    ("09", 119): ["diagnoses", "diagnosis"],
    ("09", 127): ["beginning"],
    ("09", 135): ["curious"],
    ("09", 144): ["charge"],
    ("09", 145): ["dysphagia"],
    ("09", 146): ["subcutaneous"],
    ("09", 147): ["polyuria"],
    ("09", 148): ["contraindicated", "contraindication"],
}


def norm(s: str) -> str:
    return " " + re.sub(r"[^a-z0-9]+", " ", s.lower()).strip() + " "


def teaching_text(mdir: Path) -> str:
    out = []
    for line in (mdir / "06-english.md").read_text(encoding="utf-8").splitlines():
        if re.match(r"(\*\*Q\d+[.:]|[A-D]\. )", line) or line.startswith("<!--"):
            continue
        out.append(line)
    back = (mdir / "99-back-matter.md").read_text(encoding="utf-8")
    g = back.find("# Glossary of Medical Word Parts")
    e = back.find("# Figure Credits")
    out.append(back[g:e] if g >= 0 else "")
    return norm("\n".join(out))


def items(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    keys = {int(m.group(1)): m.group(2) for l in lines
            for m in [re.match(r"\*\*Q(\d+): ([A-D])\*\*", l)] if m}
    for i, l in enumerate(lines):
        m = re.match(r"\*\*Q(\d+)\.\*\* (.*)", l)
        if not m or int(m.group(1)) not in ENGLISH_RANGE:
            continue
        q = int(m.group(1))
        opts = {x[0]: x[3:] for x in lines[i + 1:i + 8] if re.match(r"[A-D]\. ", x)}
        yield q, m.group(2), opts[keys[q]]


def main() -> int:
    mdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "manuscript"
    teach = teaching_text(mdir)
    hits = 0
    for f in PT_FILES:
        tag = f[:2]
        for q, stem, key in items(mdir / f):
            probes = []
            k = norm(key).strip()
            if len(k.split()) >= 2 or k not in RULE_WORDS:
                probes.append(("key", k))
            probes += [("target", t) for t in TARGETS.get((tag, q), [])]
            m = re.search(r"What does (?:the \w+ )?([\w-]+) mean", stem)
            if m:
                probes.append(("stem term", m.group(1).lower()))
            for kind, p in probes:
                if f" {norm(p).strip()} " in teach:
                    hits += 1
                    print(f"GIVEAWAY {f} Q{q}: {kind} \"{p}\" appears in Ch6 teaching or the glossary")
    print(f"giveaway_check: {hits} finding(s)   gate 0")
    print("RESULT: PASS" if hits == 0 else "RESULT: FAIL")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
