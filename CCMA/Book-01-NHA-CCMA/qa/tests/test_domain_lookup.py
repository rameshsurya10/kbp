"""tools/domain_lookup.py builds the score-by-domain worksheet tables for the
two CCMA practice exams (17-, 18-) from their domain tags (ported from SIE)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import domain_lookup as dl  # noqa: E402

MIX = {"d1": 15, "d2": 8, "d3a": 14, "d3b": 28, "d3c": 15, "d3d": 9, "d3e": 12, "d3f": 6,
       "d4": 12, "d5": 12, "d6": 12, "d7": 7}


def exam(mix):
    out, q = ["# Practice Exam 1", ""], 1
    for tag, n in mix.items():
        for _ in range(n):
            out += [f"**Q{q}.** Stem?", "", "A. a", "B. b", "C. c", "D. d", "", "### Answer key",
                    f"**Q{q}: A** — r.", "", f"<!-- TAG: {tag} | OUTLINE: 1A -->", ""]
            q += 1
    return "\n".join(out)


BACK = ("# Score by domain\n\n<!-- DOMAIN-LOOKUP:17:BEGIN -->\n<!-- DOMAIN-LOOKUP:17:END -->\n\n"
        "<!-- DOMAIN-LOOKUP:18:BEGIN -->\n<!-- DOMAIN-LOOKUP:18:END -->\n")


@pytest.fixture
def mdir(tmp_path, monkeypatch):
    m = tmp_path / "manuscript"
    m.mkdir()
    monkeypatch.setattr(dl, "MANUSCRIPT", m)
    monkeypatch.setattr(dl, "BACK", m / "99-back-matter.md")
    return m


def test_exam_files_and_sections():
    assert dl.EXAMS == {"17": "17-practice-exam-1.md", "18": "18-practice-exam-2.md"}
    assert list(dl.SECTION_NAMES) == list(MIX)


def test_table_lists_items_by_section(mdir):
    (mdir / "17-practice-exam-1.md").write_text(exam(MIX))
    t = dl.table("17")
    assert "| Foundational Knowledge and Basic Science | 15 | 1, 2, 3" in t
    assert "| Medical Law and Ethics | 7 | 144, 145, 146, 147, 148, 149, 150 |" in t
    assert "| **Total** | **150** |" in t


def test_wrong_mix_refuses(mdir):
    (mdir / "17-practice-exam-1.md").write_text(exam(dict(MIX, d1=16, d2=7)))
    with pytest.raises(SystemExit):
        dl.table("17")


def test_write_fills_existing_exam_and_keeps_placeholder(mdir):
    (mdir / "17-practice-exam-1.md").write_text(exam(MIX))
    new = dl.rebuild(BACK)
    exam1 = new.split("DOMAIN-LOOKUP:17:END")[0]
    exam2 = new.split("DOMAIN-LOOKUP:18:BEGIN")[1]
    assert dl.PLACEHOLDER not in exam1 and dl.PLACEHOLDER in exam2
