"""cover_wrap.py constants agree with the built book and KDP's geometry (no rendering)."""
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK))

import cover_concepts as cc  # noqa: E402
import cover_wrap as cw  # noqa: E402
import generate_book as gb  # noqa: E402


def test_page_count_and_spine():
    assert cw.PAGE_COUNT == gb.PAGE_COUNT
    assert cw.SPINE_IN == round(cw.PAGE_COUNT * 0.002252, 3)
    assert abs(cw.W / cw.DPI - (2 * 8.5 + cw.SPINE_IN + 0.25)) < 0.005
    assert abs(cw.H / cw.DPI - 11.25) < 0.005


def test_front_copy_is_concept_b():
    assert cw.SUB_LINES == cc.SUB_LINES
    assert (cw.N_ITEMS, cw.EXAM_LEN) == (cc.N_ITEMS, cc.EXAM_LEN) == (800, 100)


def test_back_copy_has_no_banned_claims():
    text = " ".join(cw.INSIDE_L + cw.INSIDE_R + cw.WHO + cw.CHECKLIST + [cw.BACK_BODY]
                    + [" ".join(lbl) for _, lbl in cw.ICONS]).lower()
    for bad in ("official", "approved", "actual exam", "question bank", "percent", "%", "guarantee"):
        assert bad not in text, bad
    assert "500 chapter questions" in text and "3 full-length 100-question exams" in text
