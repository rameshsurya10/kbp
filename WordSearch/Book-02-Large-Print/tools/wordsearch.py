"""Word search generator and its quality gates.

Directions are (row step, column step). A puzzle is accepted only when `verify()` returns no
problems: every listed word appears exactly once counting all 8 directions, every placement uses a
direction allowed for its part of the book, and no blocked word appears outside a listed word.
"""
from __future__ import annotations

import random
from dataclasses import dataclass

Dir = tuple[int, int]
Cell = tuple[int, int]

GENTLE_DIRS: tuple[Dir, ...] = ((0, 1), (1, 0), (1, 1), (-1, 1))      # right, down, down-right, up-right
ALL_DIRS: tuple[Dir, ...] = GENTLE_DIRS + ((0, -1), (-1, 0), (-1, -1), (1, -1))

# English letter frequencies (percent): filler that looks like real text hides the words better.
LETTER_WEIGHTS = {
    "A": 8.2, "B": 1.5, "C": 2.8, "D": 4.3, "E": 12.7, "F": 2.2, "G": 2.0, "H": 6.1, "I": 7.0, "J": 0.4,
    "K": 0.8, "L": 4.0, "M": 2.4, "N": 6.7, "O": 7.5, "P": 1.9, "Q": 0.2, "R": 6.0, "S": 6.3, "T": 9.1,
    "U": 2.8, "V": 1.0, "W": 2.4, "X": 0.4, "Y": 2.0, "Z": 0.2,
}
_LETTERS, _WEIGHTS = zip(*LETTER_WEIGHTS.items())
PLACE_ATTEMPTS = 400        # fresh layouts tried before giving up on a word list
REPAIR_ROUNDS = 300         # filler re-rolls per layout before trying a fresh layout


@dataclass(frozen=True)
class Placement:
    word: str
    row: int
    col: int
    dr: int
    dc: int

    def cells(self) -> list[Cell]:
        return [(self.row + i * self.dr, self.col + i * self.dc) for i in range(len(self.word))]


@dataclass
class Puzzle:
    grid: list[str]
    placements: list[Placement]


def hidden(word: str) -> str:
    """The form a listed word takes inside the grid: uppercase, no spaces."""
    return word.replace(" ", "").upper()


def substring_conflicts(words: list[str]) -> list[tuple[str, str]]:
    """Pairs (a, b) where a, read forward or backward, sits inside b. Such a pair would put a twice in the grid."""
    return [(a, b) for a in words for b in words if a != b and (a in b or a[::-1] in b)]


def find_occurrences(grid: list[str], word: str) -> set[frozenset[Cell]]:
    """Every distinct run of cells spelling `word` in any of the 8 directions (a palindrome counts once)."""
    n, size = len(word), len(grid)
    found: set[frozenset[Cell]] = set()
    for r in range(size):
        for c in range(len(grid[r])):
            if grid[r][c] != word[0]:
                continue
            for dr, dc in ALL_DIRS:
                er, ec = r + dr * (n - 1), c + dc * (n - 1)
                if not (0 <= er < size and 0 <= ec < len(grid[r])):
                    continue
                if all(grid[r + i * dr][c + i * dc] == word[i] for i in range(n)):
                    found.add(frozenset((r + i * dr, c + i * dc) for i in range(n)))
    return found


def _problems(grid: list[str], placements: list[Placement], words: list[str],
              blocklist: frozenset[str]) -> list[tuple[str, frozenset[Cell]]]:
    """Unwanted runs of letters: extra copies of listed words, and blocked words outside a listed word."""
    own = {pl.word: frozenset(pl.cells()) for pl in placements}
    bad = []
    for w in words:
        bad += [(f"{w} appears more than once", occ) for occ in find_occurrences(grid, w) if occ != own.get(w)]
    for b in blocklist:
        bad += [(f"blocked word {b} in filler", occ) for occ in find_occurrences(grid, b)
                if not any(occ <= cells for cells in own.values())]
    return bad


def verify(p: Puzzle, words: list[str], dirs: tuple[Dir, ...], blocklist: frozenset[str]) -> list[str]:
    """Every quality gate for one puzzle; returns human-readable problems (empty list = pass)."""
    size = len(p.grid)
    msgs = []
    if any(len(row) != size or not all("A" <= ch <= "Z" for ch in row) for row in p.grid):
        msgs.append("grid must be square and contain only the letters A-Z")
        return msgs
    placed = {pl.word: pl for pl in p.placements}
    for w in words:
        pl = placed.get(w)
        if pl is None:
            msgs.append(f"{w} was not placed")
            continue
        if (pl.dr, pl.dc) not in dirs:
            msgs.append(f"{w} uses a direction not allowed in this part")
        if "".join(p.grid[r][c] for r, c in pl.cells()) != w:
            msgs.append(f"{w} is not spelled where it was placed")
        if not find_occurrences(p.grid, w):
            msgs.append(f"{w} not found in grid")
    msgs += sorted({m for m, _ in _problems(p.grid, p.placements, words, blocklist)})
    return msgs


def _fits(grid: list[list[str | None]], word: str, r: int, c: int, dr: int, dc: int) -> bool:
    size = len(grid)
    er, ec = r + dr * (len(word) - 1), c + dc * (len(word) - 1)
    if not (0 <= er < size and 0 <= ec < size):
        return False
    return all(grid[r + i * dr][c + i * dc] in (None, ch) for i, ch in enumerate(word))


def _place_word(grid: list[list[str | None]], word: str, dirs: tuple[Dir, ...],
                rng: random.Random) -> Placement | None:
    """Pick a random allowed direction that has room, then a random spot along it."""
    size = len(grid)
    for dr, dc in rng.sample(dirs, len(dirs)):
        spots = [(r, c) for r in range(size) for c in range(size) if _fits(grid, word, r, c, dr, dc)]
        if spots:
            r, c = rng.choice(spots)
            pl = Placement(word, r, c, dr, dc)
            for (rr, cc), ch in zip(pl.cells(), word):
                grid[rr][cc] = ch
            return pl
    return None


def _fill(grid: list[list[str | None]], placements: list[Placement], words: list[str],
          blocklist: frozenset[str], rng: random.Random) -> list[str] | None:
    """Fill empty cells, then re-roll only the filler cells inside any unwanted run until the grid is clean."""
    filler = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch is None}
    cells = {rc: rng.choices(_LETTERS, _WEIGHTS)[0] for rc in sorted(filler)}

    def as_rows() -> list[str]:
        return ["".join(cells.get((r, c)) or grid[r][c] for c in range(len(grid))) for r in range(len(grid))]

    for _ in range(REPAIR_ROUNDS):
        rows = as_rows()
        bad = _problems(rows, placements, words, blocklist)
        if not bad:
            return rows
        reroll: set[Cell] = set()
        for _, occ in bad:
            free = sorted(occ & filler)
            if not free:
                return None                    # spelled by placed letters alone: needs a new layout
            reroll.add(rng.choice(free))
        for rc in sorted(reroll):
            cells[rc] = rng.choices(_LETTERS, _WEIGHTS)[0]
    return None


def generate(words: list[str], size: int, dirs: tuple[Dir, ...], rng: random.Random,
             blocklist: frozenset[str]) -> Puzzle:
    """Hide every word (already in hidden form) in a size x size grid; deterministic for a given rng state."""
    for _ in range(PLACE_ATTEMPTS):
        grid: list[list[str | None]] = [[None] * size for _ in range(size)]
        placements = []
        for w in sorted(words, key=lambda w: (-len(w), rng.random())):
            pl = _place_word(grid, w, dirs, rng)
            if pl is None:
                break
            placements.append(pl)
        else:
            rows = _fill(grid, placements, words, blocklist, rng)
            if rows is not None:
                return Puzzle(rows, placements)
    raise ValueError(f"could not build a clean {size}x{size} grid for {len(words)} words")
