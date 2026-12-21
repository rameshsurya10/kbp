import random

import pytest

from tools.model import (DIFFICULTY, Contradiction, Diff, Either, Less, Same, count_solutions,
                         deduce, generate, holds)


def test_holds_same_and_diff():
    sol = {1: (2, 0, 1)}                       # entity 0 holds item 2 of category 1
    assert holds(Same((0, 0), (1, 2)), sol)
    assert not holds(Same((0, 0), (1, 0)), sol)
    assert holds(Diff((0, 1), (1, 2)), sol)


def test_holds_unknown_category_is_none():
    assert holds(Same((1, 0), (2, 0)), {1: (0, 1)}) is None


def test_less_exact_and_loose():
    sol = {1: (0, 1, 2), 2: (0, 1, 2)}        # category 2 is the ordered one
    assert holds(Less((0, 0), (0, 2), 2), sol)
    assert holds(Less((0, 0), (0, 2), 2, k=2), sol)
    assert not holds(Less((0, 0), (0, 2), 2, k=1), sol)
    assert not holds(Less((0, 2), (0, 0), 2), sol)


def test_either():
    sol = {1: (1, 0, 2)}
    assert holds(Either((0, 0), (1, 1), (1, 2)), sol)
    assert not holds(Either((0, 0), (1, 0), (1, 2)), sol)


def test_deduce_solves_fully_specified_puzzle():
    clues = [Same((0, 0), (1, 1)), Same((0, 1), (1, 0)), Same((0, 0), (2, 2)), Same((0, 1), (2, 0))]
    g = deduce(3, 3, clues)
    assert g.solved()
    assert g.solution() == {1: (1, 0, 2), 2: (2, 0, 1)}


def test_deduce_raises_on_contradiction():
    with pytest.raises(Contradiction):
        deduce(2, 2, [Same((0, 0), (1, 0)), Same((0, 1), (1, 0))])


def test_deduce_does_not_guess():
    assert not deduce(3, 3, [Diff((0, 0), (1, 0))]).solved()


@pytest.mark.parametrize("level", list(DIFFICULTY))
def test_generated_puzzles_unique_and_true(level):
    rng = random.Random(1234)
    for _ in range(3):
        p = generate(level, rng)
        assert all(holds(c, p.solution) for c in p.clues)
        assert deduce(p.n, p.m, p.clues).solution() == p.solution
        assert count_solutions(p.n, p.m, p.clues) == 1
        assert len(p.clues) <= DIFFICULTY[level][3]


def test_generated_clues_are_all_needed():
    p = generate("Medium", random.Random(7))
    for cl in p.clues:
        rest = [c for c in p.clues if c is not cl]
        assert not deduce(p.n, p.m, rest).solved()
