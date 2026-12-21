import yaml

from tools.foodkeeper import load, span
from tools.shelf_chart import MAP, chart_md, rows


def test_every_row_points_at_a_real_foodkeeper_product_with_a_pantry_time():
    products, _ = load()
    for r in yaml.safe_load(MAP.read_text()):
        assert r["id"] in products, r
        rec = products[r["id"]]
        assert span(rec, "Pantry") or span(rec, "DOP_Pantry"), r


def test_printed_times_equal_the_usda_record():
    products, _ = load()
    for row in rows():
        rec = products[row["id"]]
        assert row["unopened"] == (span(rec, "Pantry") or span(rec, "DOP_Pantry"))
        assert row["opened"] == (span(rec, "Pantry_After_Opening") or "—")


def test_indefinitely_is_printed_as_a_word():
    products, _ = load()
    assert span(products[468], "Pantry") == "Indefinitely"      # salt


def test_chart_markdown_has_groups_and_citation():
    md = chart_md()
    assert "### Grains & Starches" in md and "| White rice |" in md
    assert "FoodKeeper" in md and "ID 338" not in md           # IDs go to the sources page, not the chart


def test_units_read_naturally():
    products, _ = load()
    t = {r["id"]: r["unopened"] for r in rows()}
    assert t[339] == "1 year"            # brown rice: USDA writes "1 Years"
    assert t[338] == "2 years"
    assert t[393] == "10–15 months"
