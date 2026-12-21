"""Ready-to-copy jar labels for the back matter (spec §4): one box per recipe,
about 2.5 × 1.5 in, laid out in a grid by the print CSS (.label-sheet)."""
from __future__ import annotations

from html import escape

from tools.schema import JarMeal, Mix


def render_label_sheet(items: list[Mix | JarMeal]) -> str:
    boxes = []
    for r in items:
        boxes.append(
            '<div class="jar-label">'
            f'<div class="jl-name">{escape(r.name)}</div>'
            f'<div class="jl-text">{escape(r.label)}</div>'
            '<div class="jl-date">Made ________ · Use by ________</div>'
            '</div>'
        )
    return '<div class="label-sheet">\n' + "\n".join(boxes) + "\n</div>\n"
