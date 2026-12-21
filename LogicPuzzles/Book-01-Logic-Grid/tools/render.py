"""Turn an abstract `Puzzle` into a story: names and items, clue sentences, and an SVG logic grid."""
from __future__ import annotations

import random
from dataclasses import dataclass
from html import escape

from .model import Clue, Diff, Either, Puzzle, Ref, Same
from .themes import Attr, Ordered, Theme, diff_label, value_label

NAMES: tuple[str, ...] = tuple("""
Abigail Adam Agnes Albert Alice Alma Amos Andrew Anna Arthur Audrey Barbara Beatrice Benjamin Bernard
Betty Beverly Bonnie Calvin Carl Carol Caroline Catherine Cecil Charles Clara Clyde Cora Daisy Daniel
Dale Darlene Dean Delores Diane Dolores Donald Dorothy Douglas Earl Edith Edna Edward Eileen Eleanor
Elmer Eloise Elsie Emma Ernest Esther Ethel Eugene Evelyn Faye Florence Frances Frank Fred Gail
George Georgia Gerald Gladys Gloria Grace Gus Harold Harriet Hazel Helen Henry Herbert Howard Ida
Irene Iris Isaac Ivan Jack Jacob James Jane Janet Jean Joan Joseph Josephine Judith June Karen Kathleen
Kenneth Kent Larry Laura Lawrence Leon Leonard Lillian Lloyd Lois Louise Lucille Mabel Marian Martha
Marvin Mary Maxine Mildred Milton Nancy Naomi Nathan Neil Nora Norma Norman Olive Oliver Opal Oscar
Otis Pansy Patricia Paul Pauline Pearl Peggy Philip Quentin Quincy Ralph Ray Rita Robert Rose Ruby
Ruth Sally Samuel Sarah Shirley Stanley Stella Sylvia Ted Thelma Thomas Ula Una Ursula Vera Vernon
Viola Virginia Walter Wanda Warren Wilma Winifred Yvonne Zelda
""".split())

NUMBER_WORDS = {3: "Three", 4: "Four", 5: "Five", 6: "Six"}
_LEADERS = ("at ", "in ", "on ", "from ", "a ", "an ", "the ")


@dataclass
class Dressed:
    puzzle: Puzzle
    theme: Theme
    cats: list[Attr | Ordered | None]   # None for category 0 (names)
    labels: list[list[str]]             # grid label for each item of each category
    items: list[list[str]]              # text used inside sentences
    values: list[int]                   # ordered-category values, ascending

    @property
    def headers(self) -> list[str]:
        return ["Name"] + [c.header for c in self.cats[1:]]


def _short(item: str) -> str:
    stripped = True
    while stripped:
        stripped = False
        for lead in _LEADERS:
            if item.startswith(lead):
                item, stripped = item[len(lead):], True
    return item


def dress(p: Puzzle, theme: Theme, rng: random.Random) -> Dressed:
    """Pick names (distinct initials), item subsets in theme order, and a window of ordered values."""
    taken = {w.lower() for a in theme.attrs for it in a.items for w in it.split()}   # no "Rose" next to a rose quilt
    names: list[str] = []
    for nm in rng.sample(NAMES, len(NAMES)):
        if nm.lower() not in taken and nm[0] not in {x[0] for x in names}:
            names.append(nm)
        if len(names) == p.n:
            break
    names.sort()
    attrs = rng.sample(theme.attrs, p.m - 2)
    cats: list[Attr | Ordered | None] = [None, *attrs, theme.ordered]
    labels, items = [names], [names]
    for a in attrs:
        picked = sorted(rng.sample(range(len(a.items)), p.n))
        items.append([a.items[i] for i in picked])
        labels.append([_short(a.items[i]) for i in picked])
    o = theme.ordered
    start = rng.randrange(len(o.values) - p.n + 1)
    values = list(o.values[start:start + p.n])
    items.append([value_label(o, v) for v in values])
    labels.append([value_label(o, v) for v in values])
    return Dressed(p, theme, cats, labels, items, values)


# ------------------------------------------------------------ sentences
def _np(d: Dressed, ref: Ref, first: bool) -> str:
    c, i = ref
    if c == 0:
        return d.items[0][i]
    tpl = d.cats[c].ref
    subject = d.theme.subject if first or "{s} of" in tpl else "one"
    return tpl.format(s=subject, item=d.items[c][i])


def _pred(d: Dressed, ref: Ref, negative: bool = False) -> str:
    c, i = ref
    if c == 0:
        return ("is not " if negative else "is ") + d.items[0][i]
    cat = d.cats[c]
    return (cat.neg if negative else cat.pred).format(item=d.items[c][i])


def _cap(s: str) -> str:
    return s[0].upper() + s[1:] + ("" if s.endswith(".") else ".")


def clue_text(cl: Clue, d: Dressed) -> str:
    if isinstance(cl, (Same, Diff)):
        a, b = cl.a, cl.b
        if b[0] == 0 and a[0] != 0:
            a, b = b, a
        return _cap(f"{_np(d, a, True)} {_pred(d, b, isinstance(cl, Diff))}")
    if isinstance(cl, Either):
        if cl.b[0] == 0:
            return _cap(f"either {_np(d, cl.b, True)} or {_np(d, cl.c, False)} {_pred(d, cl.a)}")
        return _cap(f"{_np(d, cl.a, True)} is either {_np(d, cl.b, False)} or {_np(d, cl.c, False)}")
    o: Ordered = d.cats[cl.oc]
    first, second, word = (cl.b, cl.a, "more") if cl.flipped else (cl.a, cl.b, "less")
    if cl.k is None:
        verb = o.more if word == "more" else o.less
    else:
        gap = diff_label(o, (d.values[1] - d.values[0]) * cl.k)
        verb = (o.exact_more if word == "more" else o.exact_less).format(diff=gap)
    return _cap(f"{_np(d, first, True)} {verb} {_np(d, second, False)}")


def intro_text(d: Dressed) -> str:
    lead = d.theme.intro.format(N=NUMBER_WORDS[d.puzzle.n])
    parts = [c.desc for c in d.cats[1:]]
    listed = ", ".join(parts[:-1]) + (", and " if len(parts) > 2 else " and ") + parts[-1]
    return f"{lead} Use the clues to match each {d.theme.subject} with {listed}."


# ------------------------------------------------------------ grid
def _row_cats(m: int) -> list[int]:
    """Staircase layout: top block-row is names, then categories in reverse order."""
    return [0] + list(range(m - 1, 1, -1))


def _holder(d: Dressed, c: int, item: int) -> int:
    """Entity (index into names) that holds `item` of category c in the solution."""
    return item if c == 0 else d.puzzle.solution[c].index(item)


def grid_svg(d: Dressed, width: float = 500.0, solved: bool = False) -> str:
    """Staircase logic grid, at most `width` points wide; `solved` fills in dots and crosses."""
    p = d.puzzle
    n, m = p.n, p.m
    col_cats = list(range(1, m))
    rows = _row_cats(m)
    longest = max(len(x) for c in range(m) for x in d.labels[c])
    font = 9.0
    lab = font * 0.56 * longest + 10                # label band, in points
    head = 14                                      # category header band
    cell = min(30.0, (width - lab - head) / ((m - 1) * n))
    w = head + lab + (m - 1) * n * cell
    h = head + lab + (m - 1) * n * cell
    ox, oy = head + lab, head + lab
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" class="grid" viewBox="0 0 {w:.1f} {h:.1f}" '
           f'width="{w:.1f}pt" height="{h:.1f}pt" font-family="Montserrat, sans-serif">']
    for ci, c in enumerate(col_cats):               # column headers and labels
        x0 = ox + ci * n * cell
        out.append(f'<text x="{x0 + n * cell / 2:.1f}" y="10" font-size="9" font-weight="700" '
                   f'text-anchor="middle">{escape(d.headers[c])}</text>')
        for j, label in enumerate(d.labels[c]):
            x = x0 + (j + 0.5) * cell + font * 0.35
            out.append(f'<text transform="translate({x:.1f},{oy - 4:.1f}) rotate(-90)" font-size="{font}">'
                       f'{escape(label)}</text>')
    for ri, r in enumerate(rows):
        y0 = oy + ri * n * cell
        out.append(f'<text transform="translate(10,{y0 + n * cell / 2:.1f}) rotate(-90)" font-size="9" '
                   f'font-weight="700" text-anchor="middle">{escape(d.headers[r])}</text>')
        for i, label in enumerate(d.labels[r]):
            out.append(f'<text x="{ox - 4:.1f}" y="{y0 + (i + 0.5) * cell + font * 0.35:.1f}" font-size="{font}" '
                       f'text-anchor="end">{escape(label)}</text>')
        for ci, c in enumerate(col_cats[:m - 1 - ri]):
            x0 = ox + ci * n * cell
            for i in range(n):
                for j in range(n):
                    x, y = x0 + j * cell, y0 + i * cell
                    out.append(f'<rect class="cell" x="{x:.1f}" y="{y:.1f}" '
                               f'width="{cell:.1f}" height="{cell:.1f}" fill="none" stroke="#555" stroke-width="0.5"/>')
                    if solved:
                        out.append(_mark(_holder(d, r, i) == _holder(d, c, j), x, y, cell))
            out.append(f'<rect class="block" x="{x0:.1f}" y="{y0:.1f}" width="{n * cell:.1f}" '
                       f'height="{n * cell:.1f}" fill="none" stroke="#000" stroke-width="1.6"/>')
    out.append("</svg>")
    return "\n".join(out)


def _mark(match: bool, x: float, y: float, cell: float) -> str:
    cx, cy = x + cell / 2, y + cell / 2
    if match:
        return f'<circle class="dot" cx="{cx:.1f}" cy="{cy:.1f}" r="{cell * 0.28:.1f}" fill="#000"/>'
    k = cell * 0.22
    return (f'<path class="x" d="M{cx - k:.1f},{cy - k:.1f}L{cx + k:.1f},{cy + k:.1f}M{cx - k:.1f},{cy + k:.1f}'
            f'L{cx + k:.1f},{cy - k:.1f}" stroke="#777" stroke-width="0.8"/>')
