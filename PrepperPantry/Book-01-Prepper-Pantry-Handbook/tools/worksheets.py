"""Printable worksheets for Chapter 10, generated so row counts and columns live in one place.

Filled into prose/10-worksheets.md at build time via {{WORKSHEETS}}.
"""
from __future__ import annotations

SHEETS: dict[str, dict] = {
    "household": {
        "title": "Household Needs",
        "note": "One row per person. Use the How Much to Store table in Chapter 2 for the daily figures.",
        "columns": ["Name", "Age", "Allergies or diet", "Daily calories", "Water (gal/day)"],
        "rows": 8,
    },
    "inventory": {
        "title": "Pantry Inventory",
        "note": "One row per food. Update it on cook-down day (Chapter 9).",
        "columns": ["Food", "Goal", "On hand", "Oldest date", "Where stored"],
        "rows": 24,
    },
    "rotation": {
        "title": "Rotation Calendar",
        "note": "Write the items to use up this month and the meals you will make from them.",
        "columns": ["Month", "Use first", "Meals planned", "Done"],
        "rows": 12,
    },
    "shopping": {
        "title": "Shopping Plan",
        "note": "Add every item you use. Buy it back on the next trip, plus one more while you are still building.",
        "columns": ["Item", "Used", "To buy", "Bought"],
        "rows": 24,
    },
    "water": {
        "title": "Water Log",
        "note": "Record each container and when you filled it. Chapter 4 explains when to replace stored water.",
        "columns": ["Container", "Gallons", "Filled on", "Replace by", "Replaced"],
        "rows": 16,
    },
}


def sheet_md(sheet: dict) -> str:
    cols = sheet["columns"]
    lines = [
        "::: {.worksheet}",
        f"## Worksheet: {sheet['title']}",
        "",
        sheet["note"],
        "",
        "| " + " | ".join(cols) + " |",
        "|" + "|".join(["---"] * len(cols)) + "|",
    ]
    lines += ["|" + "|".join(["   "] * len(cols)) + "|"] * sheet["rows"]
    lines += [":::", ""]
    return "\n".join(lines)


def sheets_md() -> str:
    return "\n".join(sheet_md(s) for s in SHEETS.values())
