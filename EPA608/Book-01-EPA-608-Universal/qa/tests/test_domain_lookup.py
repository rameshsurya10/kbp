"""tools/domain_lookup.py builds the score-by-section worksheet tables for the
three EPA 608 Universal practice exams (12-, 13-, 14-) from their section tags
(EPA608 Book 1; ported 2026-11-12 from CRCST)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import domain_lookup as dl  # noqa: E402

MIX = {"core": 25, "t1": 25, "t2": 25, "t3": 25}


def exam(mix):
    out, q = ["# Universal Practice Exam 1", ""], 1
    for tag, n in mix.items():
        for _ in range(n):
            out += [f"**Q{q}.** Stem?", "", "A. a", "B. b", "C. c", "D. d", "", "### Answer key",
                    f"**Q{q}: A** — r.", "", f"<!-- TAG: {tag} | OUTLINE: C.1 -->", ""]
            q += 1
    return "\n".join(out)


BACK = ("# Scoring Worksheets\n\n<!-- DOMAIN-LOOKUP:12:BEGIN -->\n<!-- DOMAIN-LOOKUP:12:END -->\n\n"
        "<!-- DOMAIN-LOOKUP:13:BEGIN -->\n<!-- DOMAIN-LOOKUP:13:END -->\n\n"
        "<!-- DOMAIN-LOOKUP:14:BEGIN -->\n<!-- DOMAIN-LOOKUP:14:END -->\n")


@pytest.fixture
def mdir(tmp_path, monkeypatch):
    m = tmp_path / "manuscript"
    m.mkdir()
    monkeypatch.setattr(dl, "MANUSCRIPT", m)
    monkeypatch.setattr(dl, "BACK", m / "99-back-matter.md")
    return m


def test_exam_files_and_sections():
    assert dl.EXAMS == {"12": "12-practice-exam-1.md", "13": "13-practice-exam-2.md", "14": "14-practice-exam-3.md"}
    assert list(dl.SECTION_NAMES) == list(MIX)


def test_table_lists_items_by_section(mdir):
    (mdir / "12-practice-exam-1.md").write_text(exam(MIX))
    t = dl.table("12")
    assert "| Core | 25 | 1, 2, 3" in t
    assert "| Type III | 25 | " + ", ".join(str(n) for n in range(76, 101)) + " |" in t
    assert "| **Total** | **100** |" in t


def test_wrong_mix_refuses(mdir):
    (mdir / "12-practice-exam-1.md").write_text(exam(dict(MIX, core=26, t1=24)))
    with pytest.raises(SystemExit):
        dl.table("12")


def test_write_fills_existing_exam_and_keeps_placeholder(mdir):
    (mdir / "12-practice-exam-1.md").write_text(exam(MIX))
    new = dl.rebuild(BACK)
    exam1 = new.split("DOMAIN-LOOKUP:12:END")[0]
    exam2 = new.split("DOMAIN-LOOKUP:13:BEGIN")[1].split("DOMAIN-LOOKUP:13:END")[0]
    exam3 = new.split("DOMAIN-LOOKUP:14:BEGIN")[1]
    assert dl.PLACEHOLDER not in exam1 and dl.PLACEHOLDER in exam2 and dl.PLACEHOLDER in exam3


def test_zero_item_stub_keeps_placeholder(mdir):
    (mdir / "12-practice-exam-1.md").write_text("# Universal Practice Exam 1\n\n<!-- drafting-notes: stub -->\n")
    new = dl.rebuild(BACK)
    assert new.count(dl.PLACEHOLDER) == 3 * len(dl.SECTION_NAMES)
