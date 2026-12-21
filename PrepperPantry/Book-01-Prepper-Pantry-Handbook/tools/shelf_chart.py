"""Render the Shelf-Life Chart from USDA FoodKeeper records (filled into prose/07 as {{SHELF_CHART}}).

The times are copied from the dataset at build time, so the printed chart cannot drift from its source.

    python3 -m tools.shelf_chart
"""
from __future__ import annotations


import yaml

from tools.foodkeeper import BOOK, load, span

MAP = BOOK / "research" / "shelf_life_map.yaml"
OUT = BOOK / "output" / "shelf-life-chart-preview.md"


def rows() -> list[dict]:
    products, _ = load()
    out = []
    for r in yaml.safe_load(MAP.read_text(encoding="utf-8")):
        rec = products[r["id"]]
        out.append({**r, "unopened": span(rec, "Pantry") or span(rec, "DOP_Pantry"),
                    "opened": span(rec, "Pantry_After_Opening") or "—"})
    return out


def chart_md() -> str:
    lines = ["::: {.shelf-chart}"]
    group = None
    for r in rows():
        if r["group"] != group:
            group = r["group"]
            lines += ["", f"### {group}", "", "| Food | Unopened, in the pantry | After opening |",
                      "|:---|:---|:---|"]
        lines.append(f"| {r['label']} | {r['unopened']} | {r['opened']} |")
    lines += ["", ":::", "",
              "[Times are from the USDA FoodKeeper data (Food Safety and Inspection Service), for a cool, "
              "dry pantry. They are quality guides for food stored as described, not safety dates; "
              "\"—\" means FoodKeeper gives no separate opened time.]{.chart-source}", ""]
    return "\n".join(lines)


def main() -> None:
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(chart_md(), encoding="utf-8")
    print(f"wrote {OUT.name}: {len(rows())} rows")


if __name__ == "__main__":
    main()
