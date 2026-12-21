"""Flatten the USDA FSIS FoodKeeper dataset (public domain, CC0) into plain records.

Source: https://catalog.data.gov/dataset/fsis-foodkeeper-data
(file http://www.fsis.usda.gov/shared/data/EN/foodkeeper.json, saved as research/foodkeeper-2025.json).
Every shelf-life figure printed in the book must come from a record returned here.
"""
from __future__ import annotations

import json
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
SRC = BOOK / "research" / "foodkeeper-2025.json"


def _rows(sheet: dict) -> list[dict]:
    out = []
    for row in sheet["data"]:
        rec = {}
        for cell in row:
            rec.update(cell)
        out.append(rec)
    return out


def load(path: Path = SRC) -> tuple[dict[int, dict], dict[int, dict]]:
    """Return (products by ID, categories by ID)."""
    sheets = {s["name"]: s for s in json.loads(Path(path).read_text(encoding="utf-8"))["sheets"]}
    products = {int(r["ID"]): r for r in _rows(sheets["Product"])}
    cats = {int(r["ID"]): r for r in _rows(sheets["Category"])}
    return products, cats


def span(rec: dict, prefix: str) -> str | None:
    """'1-2 Years' style text for a FoodKeeper field group (e.g. prefix 'DOP_Pantry'), or None."""
    lo, hi, unit = rec.get(f"{prefix}_Min"), rec.get(f"{prefix}_Max"), rec.get(f"{prefix}_Metric")
    if lo is None and hi is None:
        return "Indefinitely" if unit == "Indefinitely" else None
    lo_s, hi_s = (f"{v:g}" if v is not None else None for v in (lo, hi))
    rng = lo_s if hi_s in (None, lo_s) else f"{lo_s}–{hi_s}"
    unit = (unit or "").lower()
    if rng == "1" and unit.endswith("s"):
        unit = unit[:-1]                    # USDA writes "1 Years"
    return f"{rng} {unit}".strip()


def version(path: Path = SRC) -> str:
    sheets = {s["name"]: s for s in json.loads(Path(path).read_text(encoding="utf-8"))["sheets"]}
    v = {}
    for row in sheets["Version"]["data"][-1:]:
        for c in row:
            v.update(c)
    return f"v{v.get('Data_Version_Number', '?'):g} ({v.get('Modified_Date')})"
