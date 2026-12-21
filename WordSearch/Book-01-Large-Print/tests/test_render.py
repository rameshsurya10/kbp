import random
import re

from data.blocklist import BLOCKLIST
from tools.render import answer_grid, compass_svg, puzzle_grid
from tools.wordsearch import ALL_DIRS, GENTLE_DIRS, generate

WORDS = ["GARDEN", "TULIP", "SPADE", "TROWEL", "SOIL", "MULCH", "HOSE", "RAKE", "SEEDS", "PANSY",
         "LILAC", "ROBIN", "FENCE", "SHED", "WREN", "DAISY", "COMPOST", "SPRINKLER"]


def _p():
    return generate(WORDS, 15, ALL_DIRS, random.Random(3), BLOCKLIST)


def test_puzzle_grid_prints_every_letter_large():
    p = _p()
    svg = puzzle_grid(p, cell=28.0, font=21.0)
    letters = re.findall(r"<span[^>]*>([A-Z])</span>", svg)
    assert letters == [ch for row in p.grid for ch in row]
    sizes = {float(s) for s in re.findall(r"font-size:\s*([\d.]+)pt", svg)}
    assert min(sizes) >= 20
    assert "<line" not in svg                               # no answers on the puzzle page


def test_answer_grid_marks_every_hidden_word_and_dims_filler():
    p = _p()
    svg = answer_grid(p, cell=16.0, font=10.0)
    assert svg.count('class="hit"') == len(p.placements)
    word_cells = {rc for pl in p.placements for rc in pl.cells()}
    assert svg.count('class="w"') == len(word_cells)
    assert svg.count('class="f"') == 15 * 15 - len(word_cells)


def test_compass_shows_four_or_eight_arrows():
    assert compass_svg(GENTLE_DIRS).count('class="arrow"') == 4
    assert compass_svg(ALL_DIRS).count('class="arrow"') == 8


def test_grid_letters_are_html_not_svg_text():
    """WeasyPrint wraps every SVG glyph in its own form XObject: 48,000 of them made a 16 MB interior,
    over the 10 MB upload cap. Letters laid out as HTML cost ~1 KB a grid; the SVG keeps only shapes."""
    p = _p()
    for html in (puzzle_grid(p, cell=28.0, font=21.0), answer_grid(p, cell=16.0, font=10.0)):
        assert "<text" not in html and "<tspan" not in html
        assert len(re.findall(r"<span[^>]*>[A-Z]</span>", html)) == 15 * 15
