"""The printed Sources chapter, built from research/CLAIMS.yaml so it always matches what the book cites."""
from __future__ import annotations

from pathlib import Path

import yaml

from tools.foodkeeper import version as foodkeeper_version

BOOK = Path(__file__).resolve().parent.parent
CLAIMS = BOOK / "research" / "CLAIMS.yaml"
CHECKED = "December 2026"

# Printed title for every source id used in CLAIMS.yaml.
TITLES = {
    "readygov-water": "Ready.gov (FEMA). Water.",
    "readygov-food": "Ready.gov (FEMA). Food.",
    "epa-disinfect": "U.S. Environmental Protection Agency. Emergency Disinfection of Drinking Water.",
    "fsis-shelf-stable": "USDA Food Safety and Inspection Service. Shelf-Stable Food Safety.",
    "fsis-food-product-dating": "USDA Food Safety and Inspection Service. Food Product Dating.",
    "cdc-co": "Centers for Disease Control and Prevention. Carbon Monoxide Poisoning Basics.",
    "fda-label": "U.S. Food and Drug Administration. How to Understand and Use the Nutrition Facts Label.",
    "usu-most-of-storage": "Utah State University Extension. Get the Most of Your Food Storage.",
    "usu-packaging": "Utah State University Extension. Food Storage Packaging.",
    "uaex-long-term": "University of Arkansas System Division of Agriculture, Cooperative Extension Service. Long-Term Food Storage.",
}

DATASETS = [
    "USDA Food Safety and Inspection Service, with Cornell University and the Food Marketing Institute. "
    "FoodKeeper data, {ver}, the current release when downloaded in " + CHECKED + ". https://www.foodsafety.gov/keep-food-safe/foodkeeper-app. "
    "Source of every time in the Shelf-Life Chart (Chapter 7).",
    "USDA Agricultural Research Service. FoodData Central, SR Legacy (April 2018). https://fdc.nal.usda.gov. "
    "Source of the calorie figures in Chapter 2 and every recipe nutrition box.",
]


def sources_md() -> str:
    reg = yaml.safe_load(CLAIMS.read_text(encoding="utf-8"))
    lines = ["## Data Sets", ""]
    lines += [f"- {d.format(ver=foodkeeper_version())}" for d in DATASETS]
    lines += ["", "## Agency and Extension Guidance", "",
              f"All pages were read in {CHECKED}. Agencies update their pages; check the current version before relying on any figure.", ""]
    rows = sorted(reg["sources"].items(), key=lambda kv: TITLES[kv[0]])
    lines += [f"- {TITLES[sid]} {url}" for sid, url in rows]
    return "\n".join(lines) + "\n"
