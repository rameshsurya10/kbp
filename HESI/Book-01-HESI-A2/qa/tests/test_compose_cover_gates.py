import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import compose_cover as cc


def test_placeholder_copy_is_flagged_case_insensitively():
    assert cc.placeholder_hits(["fine", "a PlaceHolder (Task 14)"]) == ["a PlaceHolder (Task 14)"]
    assert cc.placeholder_hits(["all real copy"]) == []


def test_audit_wiring_uses_placeholder_gate():
    src = (ROOT / "compose_cover.py").read_text()
    assert 'fails.append("placeholder copy")' in src and 'fails.append("page count")' in src


def test_pagecount_mismatch_flagged(tmp_path):
    pdf = tmp_path / "book.pdf"
    subprocess.run(["weasyprint", "-", str(pdf)], input=b"<p>x</p>", check=True)
    assert cc.interior_pages(pdf) == 1
    assert cc.pagecount_mismatch(1, pdf) is None
    assert "pdfinfo reports 1" in cc.pagecount_mismatch(300, pdf)


def test_missing_interior_pdf_fails_closed(tmp_path):
    assert "not found" in cc.pagecount_mismatch(300, tmp_path / "nope.pdf")


def test_skip_flag_exists_and_warns():
    src = (ROOT / "compose_cover.py").read_text()
    assert "--skip-pagecount-check" in src and "WARNING" in src
