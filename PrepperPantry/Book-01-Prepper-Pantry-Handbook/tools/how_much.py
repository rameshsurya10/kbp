"""'How Much to Store' table: pounds of each staple per adult, computed from USDA calories.

Method (printed with the table): plan on KCAL_PER_DAY per adult (FDA's general guide, CLAIMS.yaml
calories-basis), split the day's calories across staples by MIX, and convert calories to pounds with
each staple's USDA SR Legacy calories per 100 g (data/nutrients.yaml). This is a planning example,
not a diet: the shares are our own choice, stated openly so readers can change them.
"""
from __future__ import annotations

import math

from tools.nutrition import load_nutrients

KCAL_PER_DAY = 2000
LB = 453.592           # grams per pound
# (label, food key, share of daily calories)
MIX = [
    ("White rice", "white_rice_dry", 0.20),
    ("All-purpose flour", "flour_ap", 0.13),
    ("Dry pasta", "pasta_dry", 0.09),
    ("Rolled oats", "rolled_oats", 0.08),
    ("Dried beans, lentils and split peas", "pinto_beans_dry", 0.15),
    ("Canned meat and fish", "chicken_canned", 0.08),
    ("Peanut butter", "peanut_butter", 0.06),
    ("Cooking oil", "vegetable_oil", 0.07),
    ("Sugar and honey", "sugar", 0.05),
    ("Nonfat dry milk", "nonfat_dry_milk", 0.05),
    ("Canned vegetables", "mixed_veg_canned", 0.02),
    ("Canned fruit", "peaches_canned", 0.02),
]


def table(nutrients: dict) -> list[dict]:
    out = []
    for label, key, share in MIX:
        grams = share * KCAL_PER_DAY * 30 / (nutrients[key]["kcal"] / 100)
        lb = grams / LB
        out.append({"label": label, "key": key, "share": share, "month_lb": lb,
                    "quarter_lb": lb * 3, "year_lb": lb * 12})
    return out


def table_md(nutrients: dict) -> str:
    lines = ["::: {.how-much}", "",
             "| Staple | Share of calories | 1 month | 3 months | 1 year |",
             "|:---|---:|---:|---:|---:|"]
    for r in table(nutrients):
        up = math.ceil          # the note promises "round up, never down"
        lines.append(f"| {r['label']} | {r['share']:.0%} | {up(r['month_lb'])} lb | "
                     f"{up(r['quarter_lb'])} lb | {up(r['year_lb'])} lb |")
    lines += ["", ":::", "",
              f"[Pounds per adult, planned on {KCAL_PER_DAY:,} calories a day. Each staple's share of the "
              "day's calories is turned into pounds using its calories per 100 grams from USDA FoodData "
              "Central (SR Legacy). Canned meat, vegetables and fruit are weighed drained. Round up, "
              "never down.]{.table-note}", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    print(table_md(load_nutrients()))
