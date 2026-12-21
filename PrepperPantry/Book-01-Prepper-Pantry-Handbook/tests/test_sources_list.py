import yaml

from tools.sources_list import CLAIMS, TITLES, sources_md

REG = yaml.safe_load(CLAIMS.read_text(encoding="utf-8"))


def test_every_cited_source_has_a_printed_title():
    assert set(REG["sources"]) <= set(TITLES)


def test_list_prints_every_url_and_the_datasets():
    md = sources_md()
    for url in REG["sources"].values():
        assert url in md
    assert "FoodKeeper" in md and "SR Legacy" in md
