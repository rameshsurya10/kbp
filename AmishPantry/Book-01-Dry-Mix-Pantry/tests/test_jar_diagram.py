import re
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

from tools.jar_diagram import CHAR_W, JAR_RIGHT, LABEL_X, VIEW_W, color_for, draw_jar, jar_svg_path
from tools.labels import render_label_sheet
from tools.schema import Ingredient, load_recipes

FIX = Path(__file__).parent / "fixtures" / "mini.yaml"
BOOK = load_recipes([FIX])
MEAL = BOOK.by_id("chicken-corn-soup")
SVG_NS = "{http://www.w3.org/2000/svg}"


def _root(svg):
    return ET.fromstring(svg)


def test_svg_valid_xml():
    assert _root(draw_jar(MEAL)).tag == SVG_NS + "svg"


def test_one_band_per_layer():
    root = _root(draw_jar(MEAL))
    bands = root.findall(f".//{SVG_NS}rect[@class='band']")
    assert len(bands) == len(MEAL.layers) == 4


def test_labels_sit_outside_the_jar():
    root = _root(draw_jar(MEAL))
    for t in root.findall(f".//{SVG_NS}text[@class='callout']"):
        assert float(t.get("x")) >= JAR_RIGHT


def test_long_name_wraps():
    meal = BOOK.by_id("chicken-corn-soup")
    meal.layers[1] = Ingredient(item="dried sweet corn kernels from the bulk bin, store-bought and dehydrated",
                                qty=Fraction(1), unit="cup")
    root = _root(draw_jar(meal))
    callout = root.findall(f".//{SVG_NS}text[@class='callout']")[1]
    lines = [ts.text for ts in callout.findall(f"{SVG_NS}tspan")]
    assert len(lines) >= 2
    for line in lines:
        assert LABEL_X + len(line) * CHAR_W <= VIEW_W


def test_same_staple_same_color():
    assert color_for("dried sweet corn") == color_for("whole kernel sweet corn")
    assert color_for("wide egg noodles") != color_for("black beans")


def test_jar_svg_path():
    assert jar_svg_path("chicken-corn-soup").as_posix().endswith("figures/jars/chicken-corn-soup.svg")


def test_label_count():
    items = [*BOOK.mixes, *BOOK.meals] * 4   # 12 items
    html = render_label_sheet(items)
    assert len(re.findall(r'class="jar-label"', html)) == 12
