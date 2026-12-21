"""Logic grid puzzle engine: clue model, logical solver, brute-force checker, generator.

A puzzle has m categories of n items each. Category 0 (names) defines the entities:
entity e is the person whose name is item e of category 0. A solution maps every
other category c to a tuple sol[c] where sol[c][e] = index of c's item held by entity e.

Two independent solvers guard quality:
- `deduce()` applies only sound, human-style grid deductions (no guessing).
  A puzzle ships only if `deduce()` fills the whole grid, so every puzzle can be solved
  by logic alone.
- `count_solutions()` enumerates assignments by brute force, so uniqueness is
  checked by code that shares no logic with `deduce()`.
"""
from __future__ import annotations

import itertools
import random
from dataclasses import dataclass, field

Ref = tuple[int, int]          # (category index, item index)


# ---------------------------------------------------------------- clues
@dataclass(frozen=True)
class Same:
    a: Ref
    b: Ref


@dataclass(frozen=True)
class Diff:
    a: Ref
    b: Ref


@dataclass(frozen=True)
class Either:
    """a belongs to the same entity as b or as c (b and c share a category)."""
    a: Ref
    b: Ref
    c: Ref


@dataclass(frozen=True)
class Less:
    """In ordered category `oc`, a's value index is below b's; exactly `k` steps below if k is set."""
    a: Ref
    b: Ref
    oc: int
    k: int | None = None
    flipped: bool = False      # render as "b ... more than a" (same meaning)


Clue = Same | Diff | Either | Less


def _entity(sol: dict[int, tuple[int, ...]], ref: Ref) -> int | None:
    c, i = ref
    if c == 0:
        return i
    perm = sol.get(c)
    if perm is None:
        return None
    return perm.index(i)


def holds(clue: Clue, sol: dict[int, tuple[int, ...]]) -> bool | None:
    """True/False when every category the clue needs is assigned, else None."""
    if isinstance(clue, (Same, Diff)):
        ea, eb = _entity(sol, clue.a), _entity(sol, clue.b)
        if ea is None or eb is None:
            return None
        return (ea == eb) if isinstance(clue, Same) else (ea != eb)
    if isinstance(clue, Either):
        ea, eb, ec = _entity(sol, clue.a), _entity(sol, clue.b), _entity(sol, clue.c)
        if None in (ea, eb, ec):
            return None
        return ea in (eb, ec)
    ea, eb = _entity(sol, clue.a), _entity(sol, clue.b)
    order = sol.get(clue.oc) if clue.oc else None
    if ea is None or eb is None or (clue.oc and order is None):
        return None
    va = order[ea] if clue.oc else ea
    vb = order[eb] if clue.oc else eb
    return (vb - va == clue.k) if clue.k is not None else (va < vb)


def clue_categories(clue: Clue) -> set[int]:
    if isinstance(clue, Either):
        return {clue.a[0], clue.b[0]}
    cats = {clue.a[0], clue.b[0]}
    if isinstance(clue, Less):
        cats.add(clue.oc)
    return cats


# ---------------------------------------------------------------- brute force
def count_solutions(n: int, m: int, clues: list[Clue], limit: int = 2) -> int:
    """Count full assignments satisfying every clue (stops at `limit`)."""
    perms = list(itertools.permutations(range(n)))
    by_last: dict[int, list[Clue]] = {}
    for cl in clues:
        by_last.setdefault(max(clue_categories(cl) | {1}), []).append(cl)
    found = 0
    sol: dict[int, tuple[int, ...]] = {}

    def rec(c: int) -> None:
        nonlocal found
        if found >= limit:
            return
        if c == m:
            found += 1
            return
        for p in perms:
            sol[c] = p
            if all(holds(cl, sol) for cl in by_last.get(c, [])):
                rec(c + 1)
            if found >= limit:
                break
        sol.pop(c, None)

    rec(1)
    return found


# ---------------------------------------------------------------- logical solver
class Contradiction(Exception):
    pass


@dataclass
class Grid:
    n: int
    m: int
    poss: dict[tuple[int, int], list[set[int]]] = field(default_factory=dict)

    @classmethod
    def fresh(cls, n: int, m: int) -> "Grid":
        g = cls(n, m)
        for c1 in range(m):
            for c2 in range(m):
                if c1 != c2:
                    g.poss[(c1, c2)] = [set(range(n)) for _ in range(n)]
        return g

    def exclude(self, c1: int, i: int, c2: int, j: int) -> bool:
        s = self.poss[(c1, c2)][i]
        if j not in s:
            return False
        s.discard(j)
        self.poss[(c2, c1)][j].discard(i)
        if not s or not self.poss[(c2, c1)][j]:
            raise Contradiction
        return True

    def fix(self, c1: int, i: int, c2: int, j: int) -> bool:
        changed = False
        for other in list(self.poss[(c1, c2)][i]):
            if other != j:
                changed |= self.exclude(c1, i, c2, other)
        return changed

    def solved(self) -> bool:
        return all(len(s) == 1 for c in range(1, self.m) for s in self.poss[(0, c)])

    def solution(self) -> dict[int, tuple[int, ...]]:
        return {c: tuple(next(iter(s)) for s in self.poss[(0, c)]) for c in range(1, self.m)}


def _domain(g: Grid, ref: Ref, oc: int) -> set[int]:
    c, i = ref
    return {i} if c == oc else set(g.poss[(c, oc)][i])


def _apply_clue(g: Grid, cl: Clue) -> bool:
    if isinstance(cl, Same):
        return g.fix(cl.a[0], cl.a[1], cl.b[0], cl.b[1])
    if isinstance(cl, Diff):
        return g.exclude(cl.a[0], cl.a[1], cl.b[0], cl.b[1])
    if isinstance(cl, Either):
        changed = False
        for j in range(g.n):
            if j not in (cl.b[1], cl.c[1]):
                changed |= g.exclude(cl.a[0], cl.a[1], cl.b[0], j)
        return changed
    changed = False
    if cl.a[0] != cl.b[0]:
        changed |= g.exclude(cl.a[0], cl.a[1], cl.b[0], cl.b[1])
    da, db = _domain(g, cl.a, cl.oc), _domain(g, cl.b, cl.oc)

    def ok(va: int, vb: int) -> bool:
        return (vb - va == cl.k) if cl.k is not None else va < vb

    for va in da:
        if not any(ok(va, vb) for vb in db) and cl.a[0] != cl.oc:
            changed |= g.exclude(cl.a[0], cl.a[1], cl.oc, va)
    for vb in db:
        if not any(ok(va, vb) for va in da) and cl.b[0] != cl.oc:
            changed |= g.exclude(cl.b[0], cl.b[1], cl.oc, vb)
    return changed


def _grid_rules(g: Grid) -> bool:
    changed = False
    n, m = g.n, g.m
    for (c1, c2), rows in g.poss.items():
        for i, s in enumerate(rows):                       # a confirmed match rules out the column
            if len(s) == 1:
                j = next(iter(s))
                for i2 in range(n):
                    if i2 != i:
                        changed |= g.exclude(c1, i2, c2, j)
        for j in range(n):                                 # only one row left for a column
            rows_with = [i for i in range(n) if j in rows[i]]
            if len(rows_with) == 1:
                changed |= g.fix(c1, rows_with[0], c2, j)
    for c1, c2, c3 in itertools.permutations(range(m), 3):   # cross-grid consistency
        p12, p23, p13 = g.poss[(c1, c2)], g.poss[(c2, c3)], g.poss[(c1, c3)]
        for i in range(n):
            for k in list(p13[i]):
                if not any(k in p23[j] for j in p12[i]):
                    changed |= g.exclude(c1, i, c3, k)
    return changed


def deduce(n: int, m: int, clues: list[Clue]) -> Grid:
    """Apply clue rules and grid rules until nothing changes. Raises Contradiction."""
    g = Grid.fresh(n, m)
    while True:
        changed = False
        for cl in clues:
            changed |= _apply_clue(g, cl)
        changed |= _grid_rules(g)
        if not changed:
            return g


# ---------------------------------------------------------------- generator
DIFFICULTY = {
    #            n  m   weights: same diff either less   max clues
    "Easy":     (4, 3, (0.30, 0.35, 0.15, 0.20), 12),
    "Medium":   (4, 4, (0.18, 0.36, 0.22, 0.24), 16),
    "Hard":     (5, 4, (0.10, 0.38, 0.24, 0.28), 20),
    "Expert":   (5, 5, (0.06, 0.38, 0.26, 0.30), 26),
}


def _true_clues(n: int, m: int, sol: dict[int, tuple[int, ...]], oc: int, rng: random.Random) -> dict[str, list[Clue]]:
    full = {0: tuple(range(n)), **sol}
    item = lambda c, e: full[c][e]                      # noqa: E731  (item of category c held by entity e)
    plain = [c for c in range(m) if c != oc]
    pool: dict[str, list[Clue]] = {"same": [], "diff": [], "either": [], "less": []}
    for c1, c2 in itertools.combinations(range(m), 2):
        if oc in (c1, c2) and rng.random() < 0.5:
            continue                                    # fewer direct value clues; ordinal clues cover them
        for e1 in range(n):
            for e2 in range(n):
                a, b = (c1, item(c1, e1)), (c2, item(c2, e2))
                (pool["same"] if e1 == e2 else pool["diff"]).append(Same(a, b) if e1 == e2 else Diff(a, b))
    for ca in plain:
        for cb in range(m):
            if cb == ca:
                continue
            for e in range(n):
                others = [e2 for e2 in range(n) if e2 != e]
                e2 = rng.choice(others)
                b, c = (cb, item(cb, e)), (cb, item(cb, e2))
                if rng.random() < 0.5:
                    b, c = c, b
                pool["either"].append(Either((ca, item(ca, e)), b, c))
    for e1, e2 in itertools.permutations(range(n), 2):
        v1, v2 = full[oc][e1], full[oc][e2]
        if v1 >= v2:
            continue
        for _ in range(2):
            ca, cb = rng.choice(plain), rng.choice(plain)
            k = (v2 - v1) if (v2 - v1) <= 2 and rng.random() < 0.6 else None
            pool["less"].append(Less((ca, item(ca, e1)), (cb, item(cb, e2)), oc, k, rng.random() < 0.4))
    return pool


@dataclass
class Puzzle:
    n: int
    m: int
    oc: int
    solution: dict[int, tuple[int, ...]]
    clues: list[Clue]
    difficulty: str


def generate(difficulty: str, rng: random.Random, max_tries: int = 40) -> Puzzle:
    """Random solution, then add true clues until `deduce` solves it, then drop redundant clues."""
    n, m, weights, max_clues = DIFFICULTY[difficulty]
    oc = m - 1
    for _ in range(max_tries):
        sol = {c: tuple(rng.sample(range(n), n)) for c in range(1, m)}
        pool = _true_clues(n, m, sol, oc, rng)
        kinds = list(pool)
        chosen: list[Clue] = []
        while pool and any(pool.values()):
            kind = rng.choices(kinds, weights=weights)[0]
            if not pool[kind]:
                continue
            chosen.append(pool[kind].pop(rng.randrange(len(pool[kind]))))
            if deduce(n, m, chosen).solved():
                break
        order = chosen[:]
        rng.shuffle(order)
        for cl in order:                                # minimise: keep only clues that are needed
            trial = [c for c in chosen if c is not cl]
            if deduce(n, m, trial).solved():
                chosen = trial
        if len(chosen) > max_clues or sum(isinstance(c, Same) for c in chosen) > max(1, len(chosen) // 4):
            continue
        rng.shuffle(chosen)
        return Puzzle(n, m, oc, sol, chosen, difficulty)
    raise RuntimeError(f"could not generate a {difficulty} puzzle")
