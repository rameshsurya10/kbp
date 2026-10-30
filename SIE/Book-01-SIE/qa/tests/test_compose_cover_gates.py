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


# ---- SIE book constants and the final (Task 23) cover --------------------

EXAM_FACTS_DISCLAIMER = (
    "SIE®, Securities Industry Essentials® and FINRA® are registered trademarks of "
    "the Financial Industry Regulatory Authority, Inc. (FINRA), which is not "
    "affiliated with, and does not sponsor or endorse, this book. This book is an "
    "independent study aid for exam preparation only and does not provide "
    "investment, legal or tax advice.")


def test_cover_constants_match_the_interior():
    import generate_book as gb
    assert cc.SLUG == gb.SLUG == "SIE2027"
    assert cc.SUBTITLE == gb.SUBTITLE
    assert f"{cc.SUB1} {cc.SUB2}" == cc.SUBTITLE
    assert " ".join(cc.TITLE).title().replace("Sie", "SIE") == gb.TITLE
    assert cc.AUTHOR == gb.AUTHOR.upper()
    assert cc.PAGE_COUNT == gb.PAGE_COUNT == 328      # pdfinfo of the final interior
    assert cc.interior_pages() in (None, 328)


def test_disclaimer_is_exam_facts_verbatim():
    assert cc.TRADEMARK == EXAM_FACTS_DISCLAIMER
    assert cc.BACK_DISCLAIMER == cc.TRADEMARK


def test_spine_uses_bw_white_paper_rate():
    assert cc.IN_PER_PAGE_WHITE == 0.002252
    assert cc.KDP_SPINE_IN == round(328 * 0.002252, 3)


def test_final_cover_is_real_and_passes_the_audit():
    # Task 23 Step 4 (2026-10-22): concept E (the user's editorial-split
    # reference, replacing B) is final, so no copy string, badge or palette
    # name may still be a placeholder, and the persisted full audit of the
    # built wrap + eBook cover (cover_editorial.py) must be ALL PASS, be for
    # concept E, and be newer than every script that draws or audits it.
    import json
    assert cc.placeholder_hits() == []
    assert "placeholder" not in cc.T["name"].lower()
    assert cc.DEFAULT_PALETTE == "e" and cc.T["name"].startswith("E ")
    assert cc.BADGE == ("750", "PRACTICE", "QUESTIONS")
    assert "Follows FINRA's published content outline (October 2025)." in cc.BACK_AUDIENCE
    audit = ROOT / "output" / "cover-audit-final.json"
    assert audit.is_file(), "run: python3 cover_editorial.py"
    r = json.loads(audit.read_text())
    assert r["AUDIT"] == "ALL PASS", r["AUDIT"]
    assert r["style"].startswith("E.")
    assert r["placeholder_hits"] == [] and r["badge"]["ok"]
    assert min(r["spine_ends_in_pixels"]) >= cc.SPINE_END_CLEAR_IN
    for src in ("compose_cover.py", "compose_cover_v2.py", "cover_concepts.py", "cover_editorial.py"):
        assert audit.stat().st_mtime >= (ROOT / src).stat().st_mtime, f"audit older than {src}; rebuild"


def test_no_smart_sie_or_official_claims_in_cover_copy():
    text = " ".join(cc.copy_strings()).lower()
    for bad in ("smart sie", "official", "finra-approved", "guarantee", "pass rate"):
        assert bad not in text, bad
