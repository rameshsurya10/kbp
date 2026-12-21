"""SVG drawing for puzzle grids, answer grids and the direction compass on the How to Play page."""
from __future__ import annotations

import math

from .wordsearch import Dir, Puzzle

FONT_FAMILY = "Montserrat, sans-serif"
HIGHLIGHT = "#cfcfcf"      # answer band behind found words (prints as a light grey on B&W)
FILLER_INK = "#a3a3a3"     # unused letters on answer grids


def _open(w: float, h: float, cls: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="0 0 {w:.1f} {h:.1f}" '
            f'width="{w:.1f}pt" height="{h:.1f}pt" font-family="{FONT_FAMILY}">')


def _letters(cells: list[list[tuple[str, str]]], cell: float, font: float, left: float, top: float,
             weight: int) -> str:
    """The letters as an HTML grid laid over the SVG shapes.

    WeasyPrint wraps every SVG glyph in its own form XObject (48,000 made a 16 MB interior, over the upload
    cap); HTML text goes straight into the page stream at ~1 KB a grid. `cells[r][c]` = (letter, span attrs).
    """
    n = len(cells)
    style = (f"position:absolute;left:{left:.1f}pt;top:{top:.1f}pt;display:grid;"
             f"grid-template-columns:repeat({n},{cell:.2f}pt);grid-auto-rows:{cell:.2f}pt;"
             f"line-height:{cell:.2f}pt;text-align:center;font-family:{FONT_FAMILY};"
             f"font-size:{font:.1f}pt;font-weight:{weight};color:#000")
    spans = "".join(f"<span{extra}>{ch}</span>" for row in cells for ch, extra in row)
    return f'<div class="letters" style="{style}">{spans}</div>'


def _box(w: float, svg_body: str, cls: str, letters: str) -> str:
    return (f'<div class="{cls}" style="position:relative;display:inline-block;width:{w:.1f}pt;height:{w:.1f}pt">'
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {w:.1f}" width="{w:.1f}pt" '
            f'height="{w:.1f}pt" style="position:absolute;left:0;top:0">{svg_body}</svg>{letters}</div>')


def puzzle_grid(p: Puzzle, cell: float, font: float, weight: int = 500) -> str:
    """The large-print grid printed on a puzzle page: rounded border (SVG) + letters (HTML)."""
    size = len(p.grid)
    pad = cell * 0.18                                   # keeps edge letters off the border
    w = size * cell + 2 * pad
    border = (f'<rect x="0.8" y="0.8" width="{w - 1.6:.1f}" height="{w - 1.6:.1f}" rx="6" fill="none" '
              f'stroke="#000" stroke-width="1.6"/>')
    return _box(w, border, "grid", _letters([[(ch, "") for ch in row] for row in p.grid], cell, font, pad, pad, weight))


def answer_grid(p: Puzzle, cell: float, font: float) -> str:
    """Solution grid: a grey band through each hidden word, word letters bold black, filler letters light."""
    size = len(p.grid)
    w = size * cell
    body = [f'<rect x="0.5" y="0.5" width="{w - 1:.1f}" height="{w - 1:.1f}" fill="none" stroke="#000" stroke-width="0.8"/>']
    for pl in p.placements:
        (r0, c0), (r1, c1) = pl.cells()[0], pl.cells()[-1]
        body.append(f'<line class="hit" x1="{(c0 + 0.5) * cell:.1f}" y1="{(r0 + 0.5) * cell:.1f}" '
                    f'x2="{(c1 + 0.5) * cell:.1f}" y2="{(r1 + 0.5) * cell:.1f}" stroke="{HIGHLIGHT}" '
                    f'stroke-width="{cell * 0.78:.1f}" stroke-linecap="round"/>')
    used = {rc for pl in p.placements for rc in pl.cells()}
    word = ' class="w" style="font-weight:700;color:#000"'
    filler = f' class="f" style="font-weight:400;color:{FILLER_INK}"'
    cells = [[(ch, word if (r, c) in used else filler) for c, ch in enumerate(row)] for r, row in enumerate(p.grid)]
    return _box(w, "".join(body), "solution", _letters(cells, cell, font, 0, 0, 400))


def compass_svg(dirs: tuple[Dir, ...], size: float = 200.0) -> str:
    """Arrows from a center dot, one per direction a word may run."""
    cx = cy = size / 2
    r0, r1, head = size * 0.08, size * 0.36, size * 0.07
    out = [_open(size, size, "compass"), f'<circle cx="{cx}" cy="{cy}" r="{size * 0.035:.1f}" fill="#000"/>']
    for dr, dc in dirs:
        ang = math.atan2(dr, dc)
        ux, uy = math.cos(ang), math.sin(ang)
        x0, y0, x1, y1 = cx + ux * r0, cy + uy * r0, cx + ux * r1, cy + uy * r1
        px, py = -uy, ux
        tip = (x1 + ux * head, y1 + uy * head)
        left = (x1 + px * head * 0.6, y1 + py * head * 0.6)
        right = (x1 - px * head * 0.6, y1 - py * head * 0.6)
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (tip, left, right))
        out.append(f'<g class="arrow"><line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" '
                   f'stroke="#000" stroke-width="{size * 0.025:.1f}"/><polygon points="{pts}" fill="#000"/></g>')
    out.append("</svg>")
    return "\n".join(out)
