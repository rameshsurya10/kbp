import itertools
import re
import random

import pytest

from tools.model import DIFFICULTY, Diff, Either, Less, Same, generate
from tools.render import NAMES, clue_text, dress, grid_svg
from tools.themes import THEMES, Ordered, diff_label, value_label


def _dressed(level="Hard", seed=1, theme=0):
    rng = random.Random(seed)
    p = generate(level, rng)
    return p, dress(p, THEMES[theme], rng)


# ------------------------------------------------------------ theme data
@pytest.mark.parametrize("t", THEMES, ids=lambda t: t.key)
def test_theme_has_enough_items_for_the_largest_puzzle(t):
    n_max = max(n for n, *_ in DIFFICULTY.values())
    m_max = max(m for _, m, *_ in DIFFICULTY.values())
    assert len(t.attrs) >= m_max - 2
    for a in t.attrs:
        assert len(a.items) >= n_max and len(set(a.items)) == len(a.items)
    assert len(t.ordered.values) >= n_max + 2
    steps = {b - a for a, b in itertools.pairwise(t.ordered.values)}
    assert len(steps) == 1, "ordered values must be evenly spaced so 'exactly X more' is unambiguous"


def test_theme_keys_unique():
    assert len({t.key for t in THEMES}) == len(THEMES)


def test_value_and_diff_labels_singular_and_plural():
    o = Ordered("H", "d", (1, 2, 3), "count:grandchildren", "", "", "", "", "", "", "")
    assert value_label(o, 1) == "1 grandchild"
    assert value_label(o, 3) == "3 grandchildren"
    m = Ordered("M", "d", (2, 3), "count:miles", "", "", "", "", "", "", "")
    assert diff_label(m, 1) == "1 mile" and diff_label(m, 2) == "2 miles"
    d = Ordered("D", "d", (1, 2), "number:decks", "", "", "", "", "", "", "")
    assert value_label(d, 3) == "3" and diff_label(d, 2) == "2 decks"
    t = Ordered("T", "d", (420,), "minutes", "", "", "", "", "", "", "")
    assert value_label(t, 420) == "7:00 a.m." and value_label(t, 1170) == "7:30 p.m." and value_label(t, 720) == "12:00 p.m."
    assert diff_label(t, 30) == "30 minutes" and diff_label(t, 60) == "1 hour"


# ------------------------------------------------------------ dressing
def test_dress_picks_distinct_initials_and_right_sizes():
    for seed in range(30):
        p, d = _dressed("Expert", seed, seed % len(THEMES))
        names = d.labels[0]
        assert len(names) == p.n and len({x[0] for x in names}) == p.n
        assert all(len(d.labels[c]) == p.n for c in range(p.m))
        vals = d.values
        assert vals == sorted(vals) and len(set(vals)) == p.n


def test_names_pool_large_and_unique():
    assert len(NAMES) >= 100 and len(set(NAMES)) == len(NAMES)


# ------------------------------------------------------------ clue English
def test_same_with_name_reads_as_a_plain_statement():
    p, d = _dressed()
    who = d.labels[0][2]
    item = d.items[1][0]
    text = clue_text(Same((0, 2), (1, 0)), d)
    assert text.startswith(who) and item in text and text.endswith(".")


def test_diff_uses_negative_phrase():
    p, d = _dressed()
    text = clue_text(Diff((0, 1), (1, 3)), d)
    assert " not " in text


def test_either_with_two_names():
    p, d = _dressed()
    text = clue_text(Either((1, 0), (0, 1), (0, 3)), d)
    assert text.startswith("Either " + d.labels[0][1] + " or " + d.labels[0][3])


def test_less_exact_mentions_the_gap():
    p, d = _dressed()
    o = d.theme.ordered
    gap = diff_label(o, (d.values[1] - d.values[0]) * 2)
    text = clue_text(Less((0, 0), (0, 1), p.oc, k=2), d)
    assert gap in text


def test_flipped_less_puts_b_first():
    p, d = _dressed()
    text = clue_text(Less((0, 0), (0, 1), p.oc, flipped=True), d)
    assert text.startswith(d.labels[0][1])


@pytest.mark.parametrize("level", list(DIFFICULTY))
def test_every_generated_clue_renders_cleanly_in_every_theme(level):
    rng = random.Random(99)
    for t in THEMES:
        p = generate(level, rng)
        d = dress(p, t, rng)
        for cl in p.clues:
            s = clue_text(cl, d)
            assert "{" not in s and "}" not in s, s
            assert s[0].isupper() and s.endswith("."), s
            assert "  " not in s and " ." not in s, s


# ------------------------------------------------------------ grid
@pytest.mark.parametrize("level", list(DIFFICULTY))
def test_grid_has_one_block_per_category_pair(level):
    p, d = _dressed(level, 3, 4)
    svg = grid_svg(d)
    assert svg.startswith("<svg") and svg.rstrip().endswith("</svg>")
    assert svg.count('class="block"') == p.m * (p.m - 1) // 2
    assert svg.count('class="cell"') == (p.m * (p.m - 1) // 2) * p.n * p.n


@pytest.mark.parametrize("level", list(DIFFICULTY))
def test_solved_grid_marks_one_dot_per_row_of_each_block(level):
    p, d = _dressed(level, 5, 2)
    svg = grid_svg(d, solved=True)
    blocks = p.m * (p.m - 1) // 2
    assert svg.count('class="dot"') == blocks * p.n
    assert svg.count('class="x"') == blocks * p.n * (p.n - 1)


def test_grid_width_is_respected():
    p, d = _dressed("Expert", 2, 9)
    for width in (380.0, 520.0):
        svg = grid_svg(d, width=width)
        w = float(re.search(r'viewBox="0 0 ([\d.]+)', svg).group(1))
        assert w <= width + 0.5


def test_no_name_matches_a_word_in_the_theme_items():
    for seed in range(40):
        for t in THEMES:
            p, d = _dressed("Expert", seed, THEMES.index(t))
            words = {w.lower() for c in d.cats[1:] for it in (c.items if hasattr(c, "items") else ()) for w in it.split()}
            assert not {nm.lower() for nm in d.labels[0]} & words
