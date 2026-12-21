import random

import pytest

from data.blocklist import BLOCKLIST
from tools.wordsearch import (
    ALL_DIRS, GENTLE_DIRS, Placement, Puzzle, find_occurrences, generate, hidden, substring_conflicts, verify,
)

WORDS = ["GARDEN", "TULIP", "SPADE", "TROWEL", "SOIL", "MULCH", "HOSE", "RAKE", "SEEDS", "PANSY",
         "LILAC", "ROBIN", "FENCE", "SHED", "WREN", "DAISY", "COMPOST", "SPRINKLER"]


def _gen(dirs, seed=7, words=WORDS, size=15):
    return generate([hidden(w) for w in words], size, dirs, random.Random(seed), BLOCKLIST)


def test_hidden_form_drops_spaces():
    assert hidden("Picnic table") == "PICNICTABLE"


@pytest.mark.parametrize("dirs", [GENTLE_DIRS, ALL_DIRS], ids=["gentle", "challenging"])
def test_every_word_placed_in_allowed_direction_and_spelled_in_grid(dirs):
    p = _gen(dirs)
    assert sorted(pl.word for pl in p.placements) == sorted(WORDS)
    for pl in p.placements:
        assert (pl.dr, pl.dc) in dirs
        assert "".join(p.grid[r][c] for r, c in pl.cells()) == pl.word


def test_gentle_never_places_backward_or_upward_only():
    assert set(GENTLE_DIRS) == {(0, 1), (1, 0), (1, 1), (-1, 1)}
    assert len(ALL_DIRS) == 8 and set(GENTLE_DIRS) < set(ALL_DIRS)


@pytest.mark.parametrize("dirs", [GENTLE_DIRS, ALL_DIRS], ids=["gentle", "challenging"])
def test_each_word_occurs_exactly_once_in_all_eight_directions(dirs):
    for seed in range(5):
        p = _gen(dirs, seed)
        for w in WORDS:
            assert len(find_occurrences(p.grid, w)) == 1, (seed, w)
        assert verify(p, WORDS, dirs, BLOCKLIST) == []


def test_grid_is_square_and_only_capital_letters():
    p = _gen(ALL_DIRS)
    assert len(p.grid) == 15 and all(len(row) == 15 for row in p.grid)
    assert all(ch.isascii() and ch.isupper() for row in p.grid for ch in row)


def test_generation_is_deterministic():
    assert _gen(ALL_DIRS, 99).grid == _gen(ALL_DIRS, 99).grid
    assert _gen(ALL_DIRS, 99).grid != _gen(ALL_DIRS, 100).grid


def test_challenging_mode_actually_uses_backward_directions():
    backward = {(0, -1), (-1, 0), (-1, -1), (1, -1)}
    used = {(pl.dr, pl.dc) for s in range(6) for pl in _gen(ALL_DIRS, s).placements}
    assert used & backward


def test_find_occurrences_counts_reversed_and_palindromes_once():
    grid = ["XEVEX", "XXXXX", "XABCX", "XXXXX", "XXXXX"]
    assert len(find_occurrences(grid, "EVE")) == 1            # same cells forward and backward
    assert len(find_occurrences(grid, "CBA")) == 1            # backward still counts
    assert len(find_occurrences(grid, "AXX")) > 1


def test_verify_flags_duplicates_and_blocked_filler():
    grid = ["ARKXX", "XXXXX", "KRAXX", "XXXXX", "BADXX"]
    p = Puzzle(grid, [Placement("ARK", 0, 0, 0, 1)])
    problems = verify(p, ["ARK"], ALL_DIRS, frozenset({"BAD"}))
    assert any("ARK" in m for m in problems)
    assert any("BAD" in m for m in problems)


def test_blocked_word_inside_a_listed_word_is_allowed():
    grid = ["GRASS", "XXXXX", "XXXXX", "XXXXX", "XXXXX"]
    p = Puzzle(grid, [Placement("GRASS", 0, 0, 0, 1)])
    assert verify(p, ["GRASS"], GENTLE_DIRS, frozenset({"ASS"})) == []


def test_verify_flags_placement_in_disallowed_direction():
    grid = ["KRAXX"] + ["XXXXX"] * 4
    p = Puzzle(grid, [Placement("ARK", 0, 2, 0, -1)])
    assert verify(p, ["ARK"], GENTLE_DIRS, frozenset())


def test_filler_never_spells_a_blocked_word():
    for seed in range(8):
        p = _gen(ALL_DIRS, seed)
        assert verify(p, WORDS, ALL_DIRS, BLOCKLIST) == []


def test_substring_conflicts_catch_forward_and_reversed():
    assert substring_conflicts(["ARK", "PARK"]) == [("ARK", "PARK")]
    assert substring_conflicts(["PIT", "TIPTOE"]) == [("PIT", "TIPTOE")]        # TIP reversed
    assert substring_conflicts(["ROBIN", "WREN"]) == []


def test_impossible_puzzle_raises():
    with pytest.raises(ValueError):
        generate(["ABCDEFGHIJKL"], 5, ALL_DIRS, random.Random(1), frozenset())
