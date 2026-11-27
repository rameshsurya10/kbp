"""Check that teaching prose, rationales and the glossary do not hand over item answers.

Book-agnostic form from earlier books, re-pointed to EA3-2026 (from EA2-2026 and EA1-2026) (scaffold
2026-11-17, cloned from EPA608 Book 1; the calibration below is the clone source's and
is re-checked when the first chapters land). Driven entirely by the CONFIG block below; a missing file
is skipped, never a crash.

What is compared:
  - Teaching prose = every TEACH_GLOB chapter file (02-13) with its items,
    answer keys and HTML comments removed.
  - Rationales = every chapter "**Qn: X** --" answer line (they print at the
    chapter end, so readers see them).
  - Glossary = the GLOSSARY_HEADING section of BACK_FILE, when present.
  - A CHAPTER item is probed against its OWN chapter's teaching -- ADVISORY:
    hits print as "WARN" and do not fail.
  - An EXAM item (EXAM_GLOBS: 14-, 15-, 16-) is probed against ALL chapter
    teaching, ALL chapter rationales, every chapter item (stem + keyed option)
    and the glossary -- BLOCKING: hits print as "GIVEAWAY" and exit 1.
  (Controller ruling from an earlier book: chapter items legitimately test what the
  chapter just taught; only the exams must be un-answerable by recall.)

CALIBRATION RULING (clone source, kept). Every item in this book is a
knowledge item: a domain key such as "head of household" or "qualifying relative"
MUST appear in the teaching that explains it. On an earlier book, key-only
probing of knowledge sections flagged 27 of 90 correct exam items, all of
them correct teaching, not giveaways. So:
  - CHECK_TAGS = set(): no d1-d4 item has its key phrase or stem term
    probed on its own. Untagged items still get the full probe set
    (and fail domain_mix anyway).
  - SCENARIO probe, EVERY exam item, every section: the exam stem shares a run
    of >= SCENARIO_RUN consecutive words with one source unit (a teaching
    paragraph, a rationale line, a chapter item's stem + keyed option, or a
    glossary line). If that SAME unit also contains the exam's keyed option
    text, the exam item is answerable by recalling a worked example ->
    GIVEAWAY (blocking). The run alone, without the key, is a scenario echo ->
    WARN (advisory; the reviewer checks it by hand against the banned-target
    list). Stock stems ("which of the following is true", 6 words) sit
    below the run length.
  - TARGET probe, every item: terms declared in the item block as
    <!-- TARGET: term1, term2 --> (e.g. a terminology word the exam item wants
    decoded from its parts) must not appear in the haystack.
Matching is exact-form only (normalized words). Close forms and paraphrases
(exclude / exclusion) are checked by hand in every exam review (the
mandatory hand synonym-check).

Usage: python3 qa/giveaway_check.py [manuscript_dir]
"""
import re
import sys
from pathlib import Path

# ---- CONFIG ---------------------------------------------------------------
TEACH_GLOB = ["0[2-9]-*.md", "1[0-3]-*.md"]   # teaching chapters 02-13 (their items are chapter items)
EXAM_GLOBS = ["14-*.md", "15-*.md", "16-*.md"]   # the three practice exams
BACK_FILE = "99-back-matter.md"
GLOSSARY_HEADING = r"^# Glossary\b"           # section runs to the next "# " heading
# The back-matter quick reference ("Key 2026 Numbers") is probed against the
# exams exactly like the glossary.
QUICKREF_HEADING = r"^# Key 2026 (?:Business |Procedure )?Numbers\b"   # Part 3: "Key 2026 Procedure Numbers"
CHECK_TAGS: set | None = set()               # tags whose KEY/stem-term is probed (ruling above); None = all
SCENARIO_RUN = 8                             # words shared with one source unit = a reused scenario
# One-word keys that are the taught rule itself (only used for untagged items here).
RULE_WORDS: set = set()
# ---------------------------------------------------------------------------

STEM = re.compile(r"^\*\*Q(\d+)\.\*\*\s*(.*)$")
KEY = re.compile(r"^\*\*Q(\d+):\s*([A-D])\*\*")
OPT = re.compile(r"^([A-D])\.\s+(.*)$")
COMMENT = re.compile(r"<!--.*?-->", re.S)
TAG = re.compile(r"<!--\s*TAG:\s*([\w-]+)\s*(?:\|[^>]*?)?-->")   # plain or extended TAG comment
TARGET = re.compile(r"<!--\s*TARGET:\s*(.*?)\s*-->")
STEM_TERM = re.compile(r"What does (?:the \w+ )?([\w-]+) mean")


def norm(s: str) -> str:
    return " " + re.sub(r"[^a-z0-9]+", " ", s.lower()).strip() + " "


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def strip_items(text: str) -> list[str]:
    out = []
    for line in COMMENT.sub(" ", text).splitlines():
        if STEM.match(line) or KEY.match(line) or OPT.match(line) or line.startswith("### Answer key"):
            continue
        out.append(line)
    return out


def teaching_prose(text: str) -> str:
    return norm("\n".join(strip_items(text)))


def teaching_units(text: str) -> list[str]:
    """Teaching paragraphs (blank-line separated), normalized."""
    paras = re.split(r"\n\s*\n", "\n".join(strip_items(text)))
    return [norm(p) for p in paras if p.strip()]


def rationale_lines(text: str) -> list[str]:
    """Answer-explanation lines of a chapter's items (the "**Qn: X** --" lines).

    Readers see every chapter rationale (they print at the chapter end), so an
    exam key or target named there is as much a giveaway as one in the teaching.
    Added on an earlier book after an exam key was handed over by a chapter
    rationale, which the teaching-only haystack could not see.
    """
    return [norm(KEY.sub(" ", l)) for l in COMMENT.sub(" ", text).splitlines() if KEY.match(l)]


def rationale_prose(text: str) -> str:
    return "".join(rationale_lines(text))


def back_section_text(mdir: Path, heading: str) -> str:
    """A back-matter h1 section (heading to the next "# "), comments removed."""
    back = read(mdir / BACK_FILE)
    m = re.search(heading, back, re.M)
    if not m:
        return ""
    rest = back[m.end():]
    e = re.search(r"^# ", rest, re.M)
    return COMMENT.sub(" ", rest[:e.start()] if e else rest)


def glossary_text(mdir: Path) -> str:
    return back_section_text(mdir, GLOSSARY_HEADING)


def quickref_text(mdir: Path) -> str:
    return back_section_text(mdir, QUICKREF_HEADING)


def glossary(mdir: Path) -> str:
    return norm(glossary_text(mdir)) if glossary_text(mdir) else " "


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


def item_units(text: str) -> list[str]:
    """One unit per chapter item: its stem + its keyed option (both print)."""
    return [norm(stem + " " + key) for _, stem, key, _, _ in items(text)]


def key_probed(tag) -> bool:
    return CHECK_TAGS is None or tag is None or tag in CHECK_TAGS


def probes(stem: str, key: str, targets: list, tag=None):
    out = []
    if key_probed(tag):
        k = norm(key).strip()
        if k and (len(k.split()) >= 2 or k not in RULE_WORDS):
            out.append(("key", k))
        m = STEM_TERM.search(stem)
        if m:
            out.append(("stem term", m.group(1).lower()))
    out += [("target", t) for t in targets]
    return out


def longest_shared_run(a: list[str], b_text: str, n: int) -> str:
    """Longest run (>= n words) of `a` found verbatim in normalized `b_text`."""
    best = ""
    i = 0
    while i <= len(a) - n:
        j = i + n
        if f" {' '.join(a[i:j])} " in b_text:
            while j < len(a) and f" {' '.join(a[i:j + 1])} " in b_text:
                j += 1
            run = " ".join(a[i:j])
            if len(run) > len(best):
                best = run
            i = j
        else:
            i += 1
    return best


_INDEX: dict = {}


def _candidates(words: list[str], units: list[tuple[str, str]]) -> list[int]:
    """Indices of units sharing at least one SCENARIO_RUN-gram with `words`
    (an n-gram index over the units, built once per units list)."""
    key = id(units)
    if key not in _INDEX:
        idx: dict = {}
        for u, (_, unit) in enumerate(units):
            w = unit.split()
            for i in range(len(w) - SCENARIO_RUN + 1):
                idx.setdefault(tuple(w[i:i + SCENARIO_RUN]), set()).add(u)
        _INDEX[key] = idx
    idx = _INDEX[key]
    found: set = set()
    for i in range(len(words) - SCENARIO_RUN + 1):
        found |= idx.get(tuple(words[i:i + SCENARIO_RUN]), set())
    return sorted(found)


def scenario_hits(stem: str, key: str, units: list[tuple[str, str]]):
    """Yield (blocking, where, run) for each unit sharing a scenario run with the stem."""
    words = norm(stem).split()
    k = norm(key).strip()
    for u in _candidates(words, units):
        where, unit = units[u]
        run = longest_shared_run(words, unit, SCENARIO_RUN)
        if run:
            yield (bool(k) and f" {k} " in unit), where, run


def check(fname: str, text: str, haystack: str, where: str, label: str, units=None):
    hits = warns = checked = 0
    for q, stem, key, tag, targets in items(text):
        checked += 1
        for kind, p in probes(stem, key, targets, tag):
            np = norm(p).strip()
            if np and f" {np} " in haystack:
                hits += 1
                print(f"{label} {fname} Q{q}: {kind} \"{p}\" appears in {where}")
        for blocking, src, run in scenario_hits(stem, key, units or []):
            if blocking:
                hits += 1
                print(f"{label} {fname} Q{q}: scenario + key reused from {src}: \"{run}\"")
            else:
                warns += 1
                print(f"WARN {fname} Q{q}: scenario echo (no key) in {src}: \"{run}\"")
    return hits, warns, checked


def main() -> int:
    mdir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "manuscript"
    chapters = sorted(p for g in TEACH_GLOB for p in mdir.glob(g))
    exams = sorted(p for g in EXAM_GLOBS for p in mdir.glob(g))
    texts = {p.name: read(p) for p in chapters + exams}
    teach = {p.name: teaching_prose(texts[p.name]) for p in chapters}
    hits = warns = n_ch = n_ex = 0
    for p in chapters:
        own_units = [(f"{p.name} teaching", u) for u in teaching_units(texts[p.name])]
        h, w, c = check(p.name, texts[p.name], teach[p.name], f"{p.name} teaching (advisory)", "WARN", own_units)
        warns += h + w; n_ch += c
    all_teach = ("".join(teach.values()) + glossary(mdir) + norm(quickref_text(mdir))
                 + "".join(rationale_prose(texts[p.name]) for p in chapters))
    units = []
    for p in chapters:
        units += [(f"{p.name} teaching", u) for u in teaching_units(texts[p.name])]
        units += [(f"{p.name} rationale", u) for u in rationale_lines(texts[p.name])]
        units += [(f"{p.name} item", u) for u in item_units(texts[p.name])]
    units += [("the glossary", norm(l)) for l in glossary_text(mdir).splitlines() if l.strip()]
    units += [("the quick reference", norm(l)) for l in quickref_text(mdir).splitlines() if l.strip()]
    for p in exams:
        h, w, c = check(p.name, texts[p.name], all_teach,
                        "chapter teaching, rationales, the glossary or the quick reference", "GIVEAWAY", units)
        hits += h; warns += w; n_ex += c
    if not exams:
        print(f"no {' / '.join(EXAM_GLOBS)} exam file yet: 0 exam test items")
    print(f"teaching files: {len(chapters)}   {n_ch + n_ex} test items checked "
          f"({n_ch} chapter, {n_ex} exam; key probes on tags "
          f"{'all' if CHECK_TAGS is None else (sorted(CHECK_TAGS) or 'none')} + untagged; "
          f"scenario run >= {SCENARIO_RUN} words and TARGET terms on every item)")
    if n_ch + n_ex == 0:
        print("0 test items")
    print(f"giveaway_check: {hits} exam finding(s)   gate 0   "
          f"({warns} advisory WARN(s), not gated)")
    print("RESULT: PASS" if hits == 0 else "RESULT: FAIL")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
