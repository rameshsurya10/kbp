"""Copy the generated illustrations into art/raw/ under their ART-TRACKER names.

The image tool saves files under its own titles ("Rustic Skillet Lasagna Still Life.png"),
so ART_MAP records which picture is which tracker slot — matched by eye against each
card's scene on 2026-12-01. Originals are copied untouched; generate_book.print_art()
makes the 300-DPI print copies.

    python3 tools/import_art.py [SOURCE_DIR]     # default: kbp/image/
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
DEFAULT_SRC = BOOK.parent.parent / "image"

ART_MAP = {
    # chapter openers (portrait)
    "Sunlit Rustic Farmhouse Pantry.png": "ch01-plain-pantry",
    "Cozy Farmhouse Pantry Storage Scene.png": "ch02-storing-safely",
    "Rustic Farmhouse Baking Spread.png": "ch03-baking-mixes",
    "Sunlit Farmhouse Pancake Breakfast.png": "ch04-breakfast-mixes",
    "Sunlit Farmhouse Soup Kitchen.png": "ch05-soup-bases",
    "Rustic Farmhouse Comfort Food Feast.png": "ch06-main-dish-mixes",
    "Rustic Kitchen Gravy and Spice Display.png": "ch07-seasonings-gravies",
    "Cozy Winter Apple Crumble Spread.png": "ch08-drinks-desserts",
    "Sunlit Farmhouse Pantry Window.png": "ch09-jar-meals",
    "Rustic Holiday Mason Jar Gift Basket.png": "ch10-gift-jars",
    # jar meals
    "Rustic Pancake Breakfast by the Window.png": "jm-pancake-breakfast",
    "Cozy Farmhouse Apple Oatmeal Breakfast.png": "jm-apple-cinnamon-oatmeal",
    "Cozy Farmhouse Oatmeal Breakfast.png": "jm-baked-oatmeal",
    "Maple-Glazed Cornmeal Squares by the Farmhouse Window.png": "jm-cornmeal-mush-maple",
    "Cranberry Scones in a Cozy Farmhouse Kitchen.png": "jm-farmhouse-scones",
    "Rustic Farmhouse Waffle Breakfast.png": "jm-waffles",
    "Rustic Cinnamon Porridge Breakfast.png": "jm-cinnamon-wheat-cereal",
    "Rustic Raisin Muffins and Baking Mix.png": "jm-morning-muffins",
    "Country Breakfast Oatmeal Still Life.png": "jm-hot-multigrain",
    "Cozy Farmhouse Biscuits and Gravy.png": "jm-breakfast-biscuits-gravy",
    "Cozy Farmhouse Soup Still Life.png": "jm-chicken-corn-soup",
    "Cozy Farmhouse Bean Soup Still Life.png": "jm-ham-bean-soup",
    "Rustic Split Pea Soup Still Life.png": "jm-split-pea-soup",
    "Cozy Farmhouse Lentil Soup Still Life.png": "jm-lentil-rice-soup",
    "Rustic Bean Soup Kitchen Table.png": "jm-friendship-bean-soup",
    "Cozy Farmhouse Chicken Noodle Soup.png": "jm-chicken-noodle-soup",
    "Cozy Country Kitchen Chowder Still Life.png": "jm-corn-chowder",
    "Cozy Cheddar Potato Soup Kitchen.png": "jm-cheesy-potato-soup",
    "Cozy Farmhouse Minestrone Still Life.png": "jm-minestrone-pasta",
    "Rustic Black Bean Soup Tabletop.png": "jm-black-bean-soup",
    "Cozy Rustic Taco Soup Kitchen Still Life.png": "jm-taco-soup",
    "Rustic Beef Barley Soup Kitchen Scene.png": "jm-beef-barley-soup",
    "Cozy Farmhouse Chicken and Dumplings.png": "jm-chicken-dumplings",
    "Rustic Biscuits and Sausage Gravy.png": "jm-biscuits-sausage-gravy",
    "Cozy Farmhouse Skillet Supper.png": "jm-pot-pie-skillet",
    "Cozy Farmhouse Noodles and Gravy.png": "jm-stroganoff-noodles",
    "Rustic Skillet Lasagna Still Life.png": "jm-skillet-lasagna",
    "Rustic Kitchen Chili Feast.png": "jm-farmhouse-chili",
    "Rustic Red Beans and Rice Still Life.png": "jm-red-beans-rice",
    "Rustic Tomato Rice and Beans Still Life.png": "jm-spanish-style-rice-beans",
    "Rustic Chicken and Rice Farmhouse Kitchen.png": "jm-chicken-rice-casserole",
    "Rustic Skillet Mac and Cheese.png": "jm-cheesy-macaroni",
    "Cozy Country Tuna Noodle Skillet.png": "jm-tuna-noodle-skillet",
    "Watercolor Chicken Fried Rice Kitchen Scene.png": "jm-chicken-fried-rice",
    "Rustic Skillet Macaroni Kitchen Still Life.png": "jm-beefy-noodle-skillet",
    "Cozy Watercolor Sweet-and-Sour Chicken Feast.png": "jm-sweet-sour-rice",
    "Cozy Farmhouse Potato Gratin Scene.png": "jm-ham-potato-scallop",
    "Cozy Farmhouse Chili Cornbread Bake.png": "jm-chili-cornbread-pie",
    "Cozy Watercolor Shepherd\u2019s Pie Scene.png": "jm-shepherds-pie-skillet",
    "Rustic Beef Stew Noodle Table Setting.png": "jm-pot-roast-noodles",
    # headline mixes
    "Homestyle Biscuits and Flour by the Window.png": "mx-biscuit",
    "Rustic Watercolor Pancake Breakfast.png": "mx-pancake",
    "Cozy Country Waffle Breakfast.png": "mx-waffle",
    "Rustic Cornbread in a Sunlit Farmhouse Kitchen.png": "mx-cornbread",
    "Cozy Watercolor Blueberry Muffin Kitchen.png": "mx-muffin",
    "Cozy Farmhouse Bread Still Life.png": "mx-quick-bread",
    "Golden Dinner Rolls in a Cozy Kitchen.png": "mx-dinner-roll",
    "Cozy Country Kitchen Pizza Feast.png": "mx-pizza-crust",
    "Cozy Country Apple Pie Still Life.png": "mx-pie-crust",
    "Sunlit Country Kitchen Cookie Spread.png": "mx-chocolate-chip-cookie",
    "Cozy Farmhouse Oatmeal Cookies.png": "mx-oatmeal-cookie",
    "Rustic Sugar Cookie Kitchen Still Life.png": "mx-sugar-cookie",
    "Cozy Watercolor Brownie Baking Scene.png": "mx-brownie",
    "Cozy Farmhouse Chocolate Cake Still Life.png": "mx-yellow-cake",
    "Cozy Watercolor Chocolate Cake Scene.png": "mx-chocolate-cake",
    "Rustic Gingerbread Baking Scene.png": "mx-gingerbread",
    "Cozy Farmhouse Whoopie Pie Baking Scene.png": "mx-whoopie-pie",
    "Warm Rustic Shoofly Pie Still Life.png": "mx-shoofly-crumb",
    "Golden Scones by the Sunlit Window.png": "mx-scone",
    "Cozy Watercolor Granola Breakfast.png": "mx-granola",
    "Rustic Oatmeal Cookie Kitchen Still Life.png": "mx-breakfast-cookie",
    "Cozy Hot Cocoa Kitchen Still Life.png": "mx-hot-cocoa",
    "Cozy Spiced Cider Kitchen Still Life.png": "mx-spiced-cider",
    "Rustic Vanilla Pudding Kitchen Still Life.png": "mx-vanilla-pudding",
    "Rustic Berry Crisp Kitchen Table.png": "mx-crisp-topping",
    "Rustic Peach Cobbler Kitchen Scene.png": "mx-cobbler",
    "Cozy Farmhouse Taco Table.png": "mx-taco-seasoning",
    "Rustic Kitchen Dip and Veggie Platter.png": "mx-ranch-style",
    "Rustic Country Gravy Kitchen Still Life.png": "mx-country-gravy",
    "Golden Mac and Cheese Kitchen Still Life.png": "mx-cheese-sauce",
    # how-to
    "Watercolor Flour Measuring Setup.png": "how-weigh-flour",
    "Whisking Flour in a Red-Rimmed Bowl.png": "how-whisk-big-batch",
    "Watercolor Flour Pour into Mason Jar.png": "how-funnel-fill",
    "Layered Rice and Beans Jar.png": "how-layer-jar",
    "Layered Mason Jar on Kitchen Towel.png": "how-tap-settle",
    "Layered Legume Jar with Sachet.png": "how-oxygen-absorber",
    "Watercolor Rice Bucket with Foil Liner.png": "how-bucket-storage",
    "Watercolor Hands Labeling Layered Jar.png": "how-label-lid",
    "Pantry Jar Rotation Watercolor Scene.png": "how-rotation-shelf",
    "Watercolor Powder Fizzing in Glass.png": "how-baking-powder-test",
    "Watercolor Pastry Mixing Scene.png": "how-cut-in-butter",
    "Watercolor Mason Jar Gift Bow.png": "how-gift-topper",
    # A+ banners
    "Watercolor Farmhouse Pantry Shelves.png": "aplus-pantry-shelf",
    "Rustic Layered Mason Jar Pantry Display.png": "aplus-jar-meals-row",
    "Rustic Kitchen Baking Spread.png": "aplus-baking-spread",
    "Rustic Farmhouse Supper at Sunset.png": "aplus-cozy-supper",
}


# Not a tracker slot: the front-cover art goes to cover/front-art.png (see cover/cover_concepts.py).
COVER_ART = "Farmhouse Soup with Garden Harvest.png"


def import_art(src: Path, dst: Path) -> tuple[list[str], list[str]]:
    """Copy every mapped file; return (copied ids, unmapped source files)."""
    dst.mkdir(parents=True, exist_ok=True)
    copied = []
    for name, key in ART_MAP.items():
        if (src / name).exists():
            shutil.copy2(src / name, dst / f"{key}.png")
            copied.append(key)
    if (src / COVER_ART).exists():
        shutil.copy2(src / COVER_ART, BOOK / "cover" / "front-art.png")
    unmapped = sorted(p.name for p in src.glob("*.png") if p.name not in ART_MAP and p.name != COVER_ART)
    return copied, unmapped


def main() -> int:
    sys.path.insert(0, str(BOOK / "tools"))
    from make_art_tracker import items
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SRC
    copied, unmapped = import_art(src, BOOK / "art" / "raw")
    have = {p.stem for p in (BOOK / "art" / "raw").glob("*.png")}
    missing = [i["key"] for i in items() if i["key"] not in have]
    print(f"copied {len(copied)}; unmapped in source: {unmapped or 'none'}")
    print(f"still missing ({len(missing)}): {', '.join(missing) or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
