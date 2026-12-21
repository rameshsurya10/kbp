import shutil
import subprocess
from pathlib import Path

import pytest
from PIL import Image

from tools.index_build import IndexBuildError, build_index, norm

FIX = Path(__file__).parent / "fixtures" / "mini.yaml"
ORDER = ["33-baking-mixes.md", "35-soup-bases.md", "39-jar-meals.md", "90-mix-finder.md", "95-index.md"]
NAMES = ["All-Purpose Biscuit & Baking Mix", "Golden Chicken Soup Base", "Pennsylvania-Dutch-Style Chicken Corn Soup Jar"]


@pytest.fixture()
def book(tmp_path):
    (tmp_path / "recipes").mkdir()
    shutil.copy(FIX, tmp_path / "recipes" / "mini.yaml")
    p = tmp_path / "art" / "raw" / "jm-chicken-corn-soup.png"
    p.parent.mkdir(parents=True)
    Image.new("RGB", (2400, 1600), (240, 220, 180)).save(p)
    return tmp_path


def _page_text(pdf, n):
    return subprocess.run(["pdftotext", "-f", str(n), "-l", str(n), "-layout", str(pdf), "-"],
                          capture_output=True, text=True).stdout


def test_index_pass_stability(book):
    res = build_index(book, order=ORDER)
    assert res["pages_pass1"] == res["pages_pass2"]


def test_every_entry_resolves(book):
    build_index(book, order=ORDER)
    idx = (book / "manuscript" / "95-index.md").read_text(encoding="utf-8")
    finder = (book / "manuscript" / "90-mix-finder.md").read_text(encoding="utf-8")
    assert "000" not in idx and "| 000 |" not in finder
    for n in NAMES:
        assert n in idx


def test_page_matches_heading(book):
    res = build_index(book, order=ORDER)
    for name in NAMES:
        page = res["pages"][name]
        assert norm(name) in norm(_page_text(res["pdf"], page))


def test_missing_heading_fails(book):
    order = [o for o in ORDER if o != "35-soup-bases.md"]      # soup base heading never printed
    with pytest.raises(IndexBuildError, match="Golden Chicken Soup Base"):
        build_index(book, order=order)


def test_label_sheet_page_is_not_a_recipe_heading():
    from tools.index_build import is_recipe_heading
    name = "Spiced Cider Mix"
    assert is_recipe_heading(norm("Spiced Cider Mix Makes about 1¾ cups of mix · Shelf Standard"), name)
    assert is_recipe_heading(norm("Chicken Corn Soup Jar Meal Lunch · Jar 1 quart"), "Chicken Corn Soup Jar")
    assert not is_recipe_heading(norm("Spiced Cider Mix   Spiced Tea Mix  SPICED CIDER MIX · ¼ c mix"), name)
