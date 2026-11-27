"""tools/build_sources.py: EA1-2026 primary-source groups (IRC, public law, regulations,
Rev. Procs/notices, IRS publications, forms and instructions, irs.gov pages, other
agencies, the PSI bulletin); a secondary/vendor URL cited in a VERIFY tag stops the
build (CONVENTIONS section 4)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import build_sources as bs  # noqa: E402


@pytest.fixture
def book(tmp_path, monkeypatch):
    m = tmp_path / "manuscript"
    m.mkdir()
    monkeypatch.setattr(bs, "MANUSCRIPT", m)
    monkeypatch.setattr(bs, "INDEX", tmp_path / "index.json")
    return tmp_path


def index(book, rows):
    (book / "index.json").write_text(json.dumps(rows))


def test_cited_rows_grouped(book):
    index(book, [{"file": "usc26_24.txt",
                  "title": "26 U.S.C. 24, Child tax credit (Cornell LII) [honest-UA fetch]",
                  "url": "https://www.law.cornell.edu/uscode/text/26/24"},
                 {"file": "rp_2025_32.txt", "title": "IRS, Rev. Proc. 2025-32",
                  "url": "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"},
                 {"file": "p501.txt", "title": "IRS, Publication 501",
                  "url": "https://www.irs.gov/pub/irs-pdf/p501.pdf"},
                 {"file": "f1040s1a_2026_draft.txt", "title": "IRS, Schedule 1-A (Form 1040), 2026 draft",
                  "url": "https://www.irs.gov/pub/irs-dft/f1040s1a--dft.pdf"},
                 {"file": "p596.txt", "title": "IRS, Publication 596",
                  "url": "https://www.irs.gov/pub/irs-pdf/p596.pdf"}])
    (book / "manuscript" / "09-x.md").write_text(
        "The credit [VERIFY: usc26_24 (h)(2)] is $2,200 [VERIFY: rp_2025_32 (sec. 4.05)] "
        "and dependents [VERIFY: p501 (Dependents)] and Schedule 1-A [VERIFY: f1040s1a_2026_draft (line 1)].")
    block = bs.build_block()
    assert "#### Internal Revenue Code (Title 26, United States Code)" in block
    assert "#### Revenue procedures, notices and announcements" in block
    assert "#### IRS publications" in block
    assert "#### IRS forms and instructions" in block
    assert ("- 26 U.S.C. 24, Child tax credit (Cornell LII). "
            "<https://www.law.cornell.edu/uscode/text/26/24>") in block   # working note stripped
    assert "Publication 596" not in block          # never cited, so never printed


def test_secondary_source_refused(book):
    index(book, [{"file": "wiki_ea.txt", "title": "EA", "url": "https://en.wikipedia.org/wiki/Enrolled_agent"}])
    (book / "manuscript" / "06-x.md").write_text("An EA [VERIFY: wiki_ea].")
    with pytest.raises(SystemExit):
        bs.build_block()


def test_cache_working_notes_never_print(book):
    """Fetch-time notes that name the internal cache are stripped from printed titles (2026-11-26)."""
    index(book, [{"file": "p5.txt",
                  "title": "IRS Pub 5, Your Appeal Rights - edition read from the cached text",
                  "url": "https://www.irs.gov/pub/irs-pdf/p5.pdf"},
                 {"file": "f9423.txt",
                  "title": "IRS Form 9423, Collection Appeal Request - revision read from the cached text",
                  "url": "https://www.irs.gov/pub/irs-pdf/f9423.pdf"},
                 {"file": "irm_8_6_1.txt",
                  "title": "IRM 8.6.1, Appeals: conference (title as listed; section heading read in the cached text)",
                  "url": "https://www.irs.gov/irm/part8/irm_08-006-001r"}])
    (book / "manuscript" / "11-x.md").write_text(
        "A protest [VERIFY: p5 (Protest)], a CAP request [VERIFY: f9423] and Appeals [VERIFY: irm_8_6_1].")
    block = bs.build_block()
    assert "cached" not in block
    assert "- IRS Pub 5, Your Appeal Rights. <https://www.irs.gov/pub/irs-pdf/p5.pdf>" in block
    assert "- IRS Form 9423, Collection Appeal Request. <https://www.irs.gov/pub/irs-pdf/f9423.pdf>" in block
    assert "- IRM 8.6.1, Appeals: conference. <https://www.irs.gov/irm/part8/irm_08-006-001r>" in block
