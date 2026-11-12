"""tools/domain_lookup.py builds the score-by-domain worksheet tables for the
two CRCST practice exams (15-, 16-) from their section tags (ported from CCMA)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import domain_lookup as dl  # noqa: E402

MIX = {"s1": 22, "s2": 32, "s3": 32, "s4": 32, "s5": 13, "s6": 7, "s7": 12}


def exam(mix):
    out, q = ["# Practice Exam 1", ""], 1
    for tag, n in mix.items():
        for _ in range(n):
            out += [f"**Q{q}.** Stem?", "", "A. a", "B. b", "C. c", "D. d", "", "### Answer key",
                    f"**Q{q}: A** — r.", "", f"<!-- TAG: {tag} | OUTLINE: 1.I.A -->", ""]
            q += 1
    return "\n".join(out)


BACK = ("# Score by domain\n\n<!-- DOMAIN-LOOKUP:15:BEGIN -->\n<!-- DOMAIN-LOOKUP:15:END -->\n\n"
        "<!-- DOMAIN-LOOKUP:16:BEGIN -->\n<!-- DOMAIN-LOOKUP:16:END -->\n")


@pytest.fixture
def mdir(tmp_path, monkeypatch):
    m = tmp_path / "manuscript"
    m.mkdir()
    monkeypatch.setattr(dl, "MANUSCRIPT", m)
    monkeypatch.setattr(dl, "BACK", m / "99-back-matter.md")
    return m


def test_exam_files_and_sections():
    assert dl.EXAMS == {"15": "15-practice-exam-1.md", "16": "16-practice-exam-2.md"}
    assert list(dl.SECTION_NAMES) == list(MIX)


def test_table_lists_items_by_section(mdir):
    (mdir / "15-practice-exam-1.md").write_text(exam(MIX))
    t = dl.table("15")
    assert "| Departmental Considerations | 22 | 1, 2, 3" in t
    assert "| Professional Development and Human Relation Skills | 12 | 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150 |" in t
    assert "| **Total** | **150** |" in t


def test_wrong_mix_refuses(mdir):
    (mdir / "15-practice-exam-1.md").write_text(exam(dict(MIX, s1=23, s2=31)))
    with pytest.raises(SystemExit):
        dl.table("15")


def test_write_fills_existing_exam_and_keeps_placeholder(mdir):
    (mdir / "15-practice-exam-1.md").write_text(exam(MIX))
    new = dl.rebuild(BACK)
    exam1 = new.split("DOMAIN-LOOKUP:15:END")[0]
    exam2 = new.split("DOMAIN-LOOKUP:16:BEGIN")[1]
    assert dl.PLACEHOLDER not in exam1 and dl.PLACEHOLDER in exam2


def test_zero_item_stub_keeps_placeholder(mdir):
    (mdir / "15-practice-exam-1.md").write_text("# Practice Exam 1\n\n<!-- drafting-notes: stub -->\n")
    new = dl.rebuild(BACK)
    assert new.count(dl.PLACEHOLDER) == 2 * len(dl.SECTION_NAMES)
