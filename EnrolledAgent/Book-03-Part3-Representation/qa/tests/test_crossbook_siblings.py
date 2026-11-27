"""EA3-2026 cross-book wiring (scaffold 2026-11-25): Part 3 is published under the same pen
name as Part 1 (EA1-2026) and Part 2 (EA2-2026), so qa/run_all.sh must compare every Part 3
item and printed text with BOTH siblings' manuscript-publish folders (NO-SIBLING-REUSE).

These tests prove (1) run_all.sh names both sibling folders, fails when one is missing,
and runs cross_dupe --also and source_overlap --ref once per sibling; (2) against the REAL
sibling folders, an item or a sentence copied from Part 1 or Part 2 into a Part 3 chapter is
flagged by the same gate commands run_all.sh uses.
"""
import re
import subprocess
import sys
from pathlib import Path

import pytest

BOOK = Path(__file__).resolve().parents[2]
QA = BOOK / "qa"
RUN_ALL = (QA / "run_all.sh").read_text(encoding="utf-8")
SIBLINGS = {"PART1": BOOK.parent / "Book-01-Part1-Individuals" / "manuscript-publish",
            "PART2": BOOK.parent / "Book-02-Part2-Businesses" / "manuscript-publish"}
STEM = re.compile(r"^\*\*Q\d+\.\*\*", re.M)


def test_run_all_names_both_siblings_and_requires_them():
    assert "PART1=../Book-01-Part1-Individuals/manuscript-publish" in RUN_ALL
    assert "PART2=../Book-02-Part2-Businesses/manuscript-publish" in RUN_ALL
    assert 'SIBLINGS=("$PART1" "$PART2")' in RUN_ALL
    assert re.search(r'for sib in "\$\{SIBLINGS\[@\]\}"; do\n\s+\[ -d "\$sib" \] \|\| \{ echo "MISSING sibling', RUN_ALL)


def test_run_all_runs_each_crossbook_gate_once_per_sibling():
    loops = re.findall(r'for sib in "\$\{SIBLINGS\[@\]\}"; do[^\n]*\n(.*?)\ndone', RUN_ALL, re.S)
    bodies = " ".join(loops)
    assert 'cross_dupe.py --also "$sib" manuscript' in bodies
    assert 'source_overlap.py --ref "$sib" manuscript/0[2-9]-*.md manuscript/1[0-6]-*.md' in bodies


@pytest.mark.parametrize("name", list(SIBLINGS))
def test_sibling_folder_has_published_items(name):
    d = SIBLINGS[name]
    assert d.is_dir(), d
    n = sum(len(STEM.findall(p.read_text(encoding="utf-8"))) for p in d.glob("*.md"))
    assert n == 800, f"{name}: {n} items in {d}"


def _first_chapter_item(d: Path) -> str:
    text = next(p for p in sorted(d.glob("0[2-9]-*.md"))).read_text(encoding="utf-8")
    start = STEM.search(text).start()
    nxt = STEM.search(text, start + 5)
    block = text[start:nxt.start() if nxt else len(text)]
    return block.split("\n### Practice set")[0].split("\n## ")[0]


@pytest.mark.parametrize("name", list(SIBLINGS))
def test_item_copied_from_a_sibling_is_flagged(tmp_path, name):
    m = tmp_path / "manuscript"
    m.mkdir()
    (m / "06-powers-of-attorney-disclosure.md").write_text(
        "# Chapter 6\n\n" + _first_chapter_item(SIBLINGS[name]), encoding="utf-8")
    r = subprocess.run([sys.executable, str(QA / "cross_dupe.py"), "--also", str(SIBLINGS[name]), str(m)],
                       capture_output=True, text=True, timeout=300)
    assert "Traceback" not in r.stderr, r.stderr
    assert r.returncode == 1, r.stdout[-2000:]


@pytest.mark.parametrize("name", list(SIBLINGS))
def test_sentence_copied_from_a_sibling_is_flagged(tmp_path, name):
    src = next(p for p in sorted(SIBLINGS[name].glob("0[2-9]-*.md"))).read_text(encoding="utf-8")
    para = next(ln for ln in src.splitlines()
                if len(ln.split()) >= 30 and not ln.startswith(("#", "**Q", "<!--", "|", "!", "A.", "B.")))
    f = tmp_path / "07-building-the-case.md"
    f.write_text("# Chapter 7\n\n" + para + "\n", encoding="utf-8")
    r = subprocess.run([sys.executable, str(QA / "source_overlap.py"), str(f), "--ref", str(SIBLINGS[name])],
                       capture_output=True, text=True, timeout=600)
    assert "Traceback" not in r.stderr, r.stderr
    assert r.returncode == 1, r.stdout[-2000:]
