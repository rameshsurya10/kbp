from pathlib import Path

from tools.backmatter import labels_page, mix_finder, shelf_summary
from tools.schema import load_recipes

FIX = Path(__file__).parent / "fixtures" / "mini.yaml"
BOOK = load_recipes([FIX])


def _rows(md):
    return [l for l in md.splitlines() if l.startswith("| ") and "---" not in l][1:]   # skip header


def test_finder_has_every_recipe():
    assert len(_rows(mix_finder(BOOK))) == len(BOOK.mixes) + len(BOOK.meals)


def test_finder_sorted_by_chapter_then_name():
    names = [r.split("|")[1].strip() for r in _rows(mix_finder(BOOK))]
    # chapter order: baking (biscuit) < soup (soup base) < jar meals
    assert names == ["All-Purpose Biscuit & Baking Mix", "Golden Chicken Soup Base",
                     "Pennsylvania-Dutch-Style Chicken Corn Soup Jar"]


def test_finder_page_placeholder_is_fixed_width():
    for r in _rows(mix_finder(BOOK)):
        assert r.rstrip().endswith("| 000 |")


def test_shelf_summary_groups_by_band():
    md = shelf_summary(BOOK)
    std = md.split("Best used within 6 months")[1]
    assert "All-Purpose Biscuit & Baking Mix" in std and "Golden Chicken Soup Base" in std


def test_labels_page_has_one_label_per_recipe():
    assert labels_page(BOOK).count('class="jar-label"') == 3
