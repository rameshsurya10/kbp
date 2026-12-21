"""Colour jar-layer diagrams for the jar meals (spec §4, plan Task 4).

    python3 -m tools.jar_diagram      # writes figures/jars/<id>.svg for every jar meal
"""
from __future__ import annotations

import re
import sys
import textwrap
from fractions import Fraction
from html import escape
from pathlib import Path

from tools.render import BOOK_DIR, JAR_DIR, fmt_amount
from tools.schema import Ingredient, JarMeal, load_recipes

VIEW_W, VIEW_H = 440, 420
JAR_LEFT, JAR_RIGHT = 46, 214
FILL_TOP, FILL_BOTTOM = 112, 392          # usable inside height of a quart jar
LABEL_X = 256
CHAR_W = 7.2                              # conservative width per character at 12 px bold
WRAP = int((VIEW_W - LABEL_X) // CHAR_W)
INK = "#4a3426"                           # walnut-brown outlines

# Art palette (ART-TRACKER STYLE block); first match wins.
PALETTE = [
    (r"black bean", "#3e3431"),
    (r"kidney|red bean|small red|pinto", "#a8432f"),
    (r"\bcorn\b|cornmeal|grits|polenta", "#f2cf6b"),
    (r"split pea|green lentil|green pea|\bpeas?\b", "#9db28a"),
    (r"red lentil|orange lentil|carrot", "#d98c4a"),
    (r"lentil", "#b08a5c"),
    (r"noodle|macaroni|pasta|spaghetti|penne|rotini|shells|orzo|ditalini", "#e9c98e"),
    (r"\brice\b|barley", "#f6efe0"),
    (r"\boats?\b|oatmeal|granola", "#e7d5b1"),
    (r"flour|biscuit|baking mix|pancake", "#f8f1e4"),
    (r"bouillon|soup base|gravy|seasoning|spice|pepper|paprika|turmeric|chili powder", "#9b7550"),
    (r"onion|celery|parsley|herb|basil|oregano|dill|chive", "#c9d5b5"),
    (r"sugar|cocoa|chocolate|brown sugar", "#7a5236"),
    (r"potato", "#f1e2b8"),
    (r"bean", "#d8c9a8"),
]
DEFAULT = "#efe3c8"


def color_for(item: str) -> str:
    for pat, col in PALETTE:
        if re.search(pat, item, re.I):
            return col
    return DEFAULT


def jar_svg_path(meal_id: str, book_dir: Path = BOOK_DIR) -> Path:
    return book_dir / JAR_DIR / f"{meal_id}.svg"


def _cups(i: Ingredient) -> Fraction:
    per = {"cup": Fraction(1), "tbsp": Fraction(1, 16), "tsp": Fraction(1, 48), "pinch": Fraction(1, 768)}
    return i.qty * per.get(i.unit, Fraction(1, 2))


def _heights(layers: list[Ingredient]) -> list[float]:
    """Band heights proportional to volume, each at least 22 px, scaled to fit the jar."""
    avail = FILL_BOTTOM - FILL_TOP
    vols = [float(_cups(i)) for i in layers]
    px = [max(22.0, v / 4.0 * avail) for v in vols]     # a quart = 4 cups fills the jar
    total = sum(px)
    if total > avail:
        px = [h * avail / total for h in px]
    return px


def draw_jar(meal: JarMeal) -> str:
    heights = _heights(meal.layers)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VIEW_W} {VIEW_H}" width="{VIEW_W}" height="{VIEW_H}" '
           f'font-family="Montserrat, DejaVu Sans, sans-serif">',
           '<defs><clipPath id="inside"><path d="M58 92 Q46 100 46 118 L46 372 Q46 394 68 394 L192 394 '
           'Q214 394 214 372 L214 118 Q214 100 202 92 Z"/></clipPath></defs>',
           # lid, band ridges, neck
           f'<rect x="64" y="40" width="132" height="22" rx="4" fill="#d9d4cb" stroke="{INK}" stroke-width="2.5"/>',
           f'<path d="M70 62 L70 80 Q70 88 58 92 M190 62 L190 80 Q190 88 202 92" fill="none" stroke="{INK}" stroke-width="2.5"/>',
           '<g clip-path="url(#inside)">']
    y = FILL_BOTTOM
    centers = []
    for n, (ing, h) in enumerate(zip(meal.layers, heights), 1):
        y -= h
        out.append(f'<rect class="band" x="{JAR_LEFT}" y="{y:.1f}" width="{JAR_RIGHT - JAR_LEFT}" height="{h:.1f}" '
                   f'fill="{color_for(ing.item)}"/>')
        out.append(f'<line x1="{JAR_LEFT}" y1="{y:.1f}" x2="{JAR_RIGHT}" y2="{y:.1f}" stroke="{INK}" '
                   f'stroke-width="1" stroke-dasharray="4 3"/>')
        centers.append(y + h / 2)
    out.append('</g>')
    out.append(f'<path d="M58 92 Q46 100 46 118 L46 372 Q46 394 68 394 L192 394 Q214 394 214 372 L214 118 '
               f'Q214 100 202 92 Z" fill="none" stroke="{INK}" stroke-width="3"/>')

    # callouts: wrap, then push labels apart bottom-up so they never overlap
    blocks = []
    for n, ing in enumerate(meal.layers, 1):
        lines = textwrap.wrap(f"{n}  {ing.item}", WRAP) + [fmt_amount(ing)]
        blocks.append(lines)
    label_y, prev_top = [], VIEW_H - 14
    for c, lines in zip(centers, blocks):
        need = 15 * len(lines)
        top = min(c - need / 2 + 10, prev_top - need)
        label_y.append(top)
        prev_top = top - 6
    for c, top, lines in zip(centers, label_y, blocks):
        out.append(f'<line x1="{JAR_RIGHT}" y1="{c:.1f}" x2="{LABEL_X - 6}" y2="{top + 4:.1f}" stroke="{INK}" stroke-width="1"/>')
        out.append(f'<circle cx="{JAR_RIGHT}" cy="{c:.1f}" r="2.5" fill="{INK}"/>')
        spans = []
        for k, line in enumerate(lines):
            last = k == len(lines) - 1
            weight = "normal" if last else "bold"
            size = 11 if last else 12
            spans.append(f'<tspan x="{LABEL_X}" dy="{0 if k == 0 else 15}" font-weight="{weight}" '
                         f'font-size="{size}">{escape(line)}</tspan>')
        out.append(f'<text class="callout" x="{LABEL_X}" y="{top + 8:.1f}" fill="{INK}">{"".join(spans)}</text>')
    out.append(f'<text x="130" y="{VIEW_H - 6}" text-anchor="middle" font-size="12" fill="{INK}">Quart jar · fill bottom to top</text>')
    out.append('</svg>')
    return "\n".join(out)


def main(book_dir: Path = BOOK_DIR) -> int:
    book = load_recipes(sorted((book_dir / "recipes").glob("*.yaml")))
    (book_dir / JAR_DIR).mkdir(parents=True, exist_ok=True)
    for j in book.meals:
        jar_svg_path(j.id, book_dir).write_text(draw_jar(j), encoding="utf-8")
    print(f"drew {len(book.meals)} jar diagrams")
    return 0


if __name__ == "__main__":
    sys.exit(main())
