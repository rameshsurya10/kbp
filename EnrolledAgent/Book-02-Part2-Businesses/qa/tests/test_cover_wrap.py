"""edit_cover_wrap.py constants agree with the built book and KDP's geometry (no rendering)."""
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK))

import edit_cover_wrap as cw  # noqa: E402
import generate_book as gb  # noqa: E402


def test_page_count_and_spine():
    assert cw.PAGE_COUNT == gb.PAGE_COUNT
    assert abs(cw.SPINE_IN - cw.PAGE_COUNT * 0.002252) < 1e-9
    assert abs(cw.W / cw.DPI - (2 * 8.5 + cw.SPINE_IN + 0.25)) < 0.005
    assert abs(cw.H / cw.DPI - 11.25) < 0.005


def test_panels_partition_the_wrap():
    assert cw.SPINE_X0 - cw.BACK_X0 == cw.FRONT_X1 - cw.SPINE_X1 == round(8.5 * cw.DPI)
    assert cw.SW == cw.SPINE_X1 - cw.SPINE_X0 > 0


def test_cover_counts():
    assert (cw.N_ITEMS, cw.EXAM_LEN, cw.N_EXAMS, cw.N_CHAPTER) == (800, 100, 3, 500)
    assert cw.N_CHAPTER + cw.N_EXAMS * cw.EXAM_LEN == cw.N_ITEMS
