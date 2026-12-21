"""Count and structure gates (spec §3, §4; plan Global Constraints)."""
from __future__ import annotations

import re
from pathlib import Path

from tools.render import meal_art_name
from tools.schema import RecipeBook

OAT = re.compile(r"\boats?\b|oatmeal", re.I)


def check_counts(book: RecipeBook, expect_mixes: int = 120, expect_meals: int = 40, max_seasoning: int = 22,
                 min_breakfast_non_oat: int = 6, texts: dict[str, str] | None = None,
                 art_dir: Path | None = None, mix_art_ids: list[str] | None = None) -> list[str]:
    p = []
    if len(book.mixes) != expect_mixes:
        p.append(f"mixes: {len(book.mixes)} (must be exactly {expect_mixes})")
    if len(book.meals) != expect_meals:
        p.append(f"jar meals: {len(book.meals)} (must be exactly {expect_meals})")
    seas = [m for m in book.mixes if m.chapter == "seasoning"]
    if len(seas) > max_seasoning:
        p.append(f"seasoning/gravy/sauce mixes: {len(seas)} (max {max_seasoning})")
    non_oat = [m for m in book.mixes if m.chapter == "breakfast" and not OAT.search(m.main_staple)]
    if len(non_oat) < min_breakfast_non_oat:
        p.append(f"breakfast mixes not based on oats: {len(non_oat)} (need ≥ {min_breakfast_non_oat})")
    seen = {}
    for j in book.meals:
        key = frozenset(j.uses)
        if key and key in seen:
            p.append(f"jar meals '{seen[key]}' and '{j.id}' use the same mixes {sorted(key)}")
        seen.setdefault(key, j.id)
    for src, txt in (texts or {}).items():
        if re.search(r"\b160\s+recipes\b", txt, re.I):
            p.append(f"{src}: says '160 recipes' (always state {expect_mixes} mixes & {expect_meals} jar meals)")
        if not re.search(rf"\b{expect_mixes}\b", txt) or not re.search(rf"\b{expect_meals}\b", txt):
            p.append(f"{src}: does not state both counts ({expect_mixes} mixes, {expect_meals} jar meals)")
    if art_dir is not None:
        for j in book.meals:
            if not (Path(art_dir) / meal_art_name(j.id)).exists():
                p.append(f"art missing: {meal_art_name(j.id)}")
        ids = {m.id for m in book.mixes}
        for mid in mix_art_ids or []:
            if mid not in ids:
                p.append(f"ART-TRACKER mix 'mx-{mid}' has no recipe with id '{mid}'")
            elif not (Path(art_dir) / f"mx-{mid}.png").exists():
                p.append(f"art missing: mx-{mid}.png")
    return p
