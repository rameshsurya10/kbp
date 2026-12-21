from tools.spill_check import spill_pages

RECIPE = "Header\nSome Recipe\nServes 4 · Prep 5 min\nsteps"


def test_a_chapter_opener_after_a_recipe_is_not_a_spill():
    assert spill_pages([RECIPE, "Header\nSoups, Stews & Chili\nSoup is the most forgiving way\nmore"]) == []


def test_recipe_text_without_a_heading_is_a_spill():
    assert spill_pages([RECIPE, "Header\nstep 6 continues here\nstep 7\nmore"]) == [2]
