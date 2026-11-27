"""tools/domain_lookup.py builds the score-by-domain worksheet tables for the
three practice exams (14-, 15-, 16-) from their domain tags
(EA1-2026; cloned 2026-11-17 from EPA608)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import domain_lookup as dl  # noqa: E402

MIX = {"d1": 16, "d2": 20, "d3": 20, "d4": 18, "d5": 13, "d6": 13}


def exam(mix):
    out, q = ["# Practice Exam 1", ""], 1
    for tag, n in mix.items():
        for _ in range(n):
            out += [f"**Q{q}.** Stem?", "", "A. a", "B. b", "C. c", "D. d", "", "### Answer key",
                    f"**Q{q}: A** — r.", "", f"<!-- TAG: {tag} | OUTLINE: {tag[1]}.1 -->", ""]
            q += 1
    return "\n".join(out)


BACK = ("# Scoring Worksheets\n\n<!-- DOMAIN-LOOKUP:14:BEGIN -->\n<!-- DOMAIN-LOOKUP:14:END -->\n\n"
        "<!-- DOMAIN-LOOKUP:15:BEGIN -->\n<!-- DOMAIN-LOOKUP:15:END -->\n\n"
        "<!-- DOMAIN-LOOKUP:16:BEGIN -->\n<!-- DOMAIN-LOOKUP:16:END -->\n")


@pytest.fixture
def mdir(tmp_path, monkeypatch):
    m = tmp_path / "manuscript"
    m.mkdir()
    monkeypatch.setattr(dl, "MANUSCRIPT", m)
    monkeypatch.setattr(dl, "BACK", m / "99-back-matter.md")
    return m


def test_exam_files_and_sections():
    assert dl.EXAMS == {"14": "14-practice-exam-1.md", "15": "15-practice-exam-2.md", "16": "16-practice-exam-3.md"}
    assert list(dl.SECTION_NAMES) == list(MIX)


def test_table_lists_items_by_section(mdir):
    (mdir / "14-practice-exam-1.md").write_text(exam(MIX))
    t = dl.table("14")
    assert "| Preliminary Work with Taxpayer Data | 16 | 1, 2, 3" in t
    assert ("| Specialized Returns for Individuals | 13 | "
            + ", ".join(str(n) for n in range(88, 101)) + " |") in t
    assert "| **Total** | **100** |" in t


def test_wrong_mix_refuses(mdir):
    (mdir / "14-practice-exam-1.md").write_text(exam(dict(MIX, d1=17, d2=19)))
    with pytest.raises(SystemExit):
        dl.table("14")


def test_write_fills_existing_exam_and_keeps_placeholder(mdir):
    (mdir / "14-practice-exam-1.md").write_text(exam(MIX))
    new = dl.rebuild(BACK)
    exam1 = new.split("DOMAIN-LOOKUP:14:END")[0]
    exam2 = new.split("DOMAIN-LOOKUP:15:BEGIN")[1].split("DOMAIN-LOOKUP:15:END")[0]
    exam3 = new.split("DOMAIN-LOOKUP:16:BEGIN")[1]
    assert dl.PLACEHOLDER not in exam1 and dl.PLACEHOLDER in exam2 and dl.PLACEHOLDER in exam3


def test_zero_item_stub_keeps_placeholder(mdir):
    (mdir / "14-practice-exam-1.md").write_text("# Practice Exam 1\n\n<!-- drafting-notes: stub -->\n")
    new = dl.rebuild(BACK)
    assert new.count(dl.PLACEHOLDER) == 3 * len(dl.SECTION_NAMES)
