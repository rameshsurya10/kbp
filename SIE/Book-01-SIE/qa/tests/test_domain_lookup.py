"""tools/domain_lookup.py builds the score-by-section worksheet tables for the
two SIE practice exams (18-, 19-) from their s1..s4 tags (SIE plan Task 1)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import domain_lookup as dl  # noqa: E402

MIX = {"s1": 12, "s2": 33, "s3": 23, "s4": 7}


def exam(mix):
    out, q = ["# Practice Exam 1", ""], 1
    for tag, n in mix.items():
        for _ in range(n):
            out += [f"**Q{q}.** Stem?", "", "A. a", "B. b", "C. c", "D. d", "", "### Answer key",
                    f"**Q{q}: A** — r.", "", f"<!-- TAG: {tag} | OUTLINE: 1.1 -->", ""]
            q += 1
    return "\n".join(out)


BACK = ("# Score by section\n\n<!-- DOMAIN-LOOKUP:18:BEGIN -->\n<!-- DOMAIN-LOOKUP:18:END -->\n\n"
        "<!-- DOMAIN-LOOKUP:19:BEGIN -->\n<!-- DOMAIN-LOOKUP:19:END -->\n")


@pytest.fixture
def mdir(tmp_path, monkeypatch):
    m = tmp_path / "manuscript"
    m.mkdir()
    monkeypatch.setattr(dl, "MANUSCRIPT", m)
    monkeypatch.setattr(dl, "BACK", m / "99-back-matter.md")
    return m


def test_exam_files_and_sections():
    assert dl.EXAMS == {"18": "18-practice-exam-1.md", "19": "19-practice-exam-2.md"}
    assert list(dl.SECTION_NAMES) == ["s1", "s2", "s3", "s4"]


def test_table_lists_items_by_section(mdir):
    (mdir / "18-practice-exam-1.md").write_text(exam(MIX))
    t = dl.table("18")
    assert "| Capital Markets | 12 | 1, 2, 3" in t
    assert "| Regulatory Framework | 7 | 69, 70, 71, 72, 73, 74, 75 |" in t
    assert "| **Total** | **75** |" in t


def test_wrong_mix_refuses(mdir):
    (mdir / "18-practice-exam-1.md").write_text(exam(dict(MIX, s1=13, s2=32)))
    with pytest.raises(SystemExit):
        dl.table("18")


def test_write_fills_existing_exam_and_keeps_placeholder(mdir):
    (mdir / "18-practice-exam-1.md").write_text(exam(MIX))
    new = dl.rebuild(BACK)
    exam1 = new.split("DOMAIN-LOOKUP:18:END")[0]
    exam2 = new.split("DOMAIN-LOOKUP:19:BEGIN")[1]
    assert dl.PLACEHOLDER not in exam1 and dl.PLACEHOLDER in exam2
