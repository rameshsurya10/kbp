from tools.kindle_assets import kindle_markdown

MD = """# Contents

| | |
|---|---:|
| Water | 15 |

# Water

Text.

# Recipes at a Glance {.backmatter}

| Recipe | Uses up | Water | Calories | Protein | Page |
|:---|:---|---:|---:|---:|---:|
| Pantry Pancakes | flour | 1¾ cups | 475 | 11 g | 54 |

# Index {.backmatter}

- Pantry Pancakes, 54
    - Black Bean Chili, 62
"""


def test_print_contents_page_is_dropped(tmp_path):
    out = kindle_markdown(MD, tmp_path)
    assert "# Contents" not in out and "| Water | 15 |" not in out and "# Water" in out


def test_glance_table_loses_its_page_column(tmp_path):
    out = kindle_markdown(MD, tmp_path)
    assert "| Recipe | Uses up | Water | Calories | Protein |" in out
    assert "| Pantry Pancakes | flour | 1¾ cups | 475 | 11 g |" in out and "| 54 |" not in out


def test_index_entries_lose_page_numbers(tmp_path):
    out = kindle_markdown(MD, tmp_path)
    assert "- Pantry Pancakes\n" in out and "- Black Bean Chili\n" in out


def test_diagrams_become_small_kindle_images(tmp_path):
    from PIL import Image
    (tmp_path / "art" / "diagrams").mkdir(parents=True)
    Image.new("L", (2175, 900), 255).save(tmp_path / "art" / "diagrams" / "ladder.png")
    out = kindle_markdown("![x](art/diagrams/ladder.png){width=100%}", tmp_path)
    assert "](output/kindle/ladder.jpg)" in out
    with Image.open(tmp_path / "output" / "kindle" / "ladder.jpg") as im:
        assert im.width <= 1000
