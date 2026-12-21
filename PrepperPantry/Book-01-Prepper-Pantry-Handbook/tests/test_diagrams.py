from PIL import Image

from tools.diagrams import DIAGRAMS, DPI, build_all, image_md


def test_every_diagram_is_grayscale_at_print_resolution(tmp_path):
    paths = build_all(tmp_path)
    assert set(paths) == set(DIAGRAMS)
    for key, p in paths.items():
        with Image.open(p) as im:
            assert im.mode == "L", key
            assert round(im.info["dpi"][0]) == DPI  # PNG stores px per meter and im.width >= DIAGRAMS[key]["width_in"] * DPI


def test_image_md_points_at_the_png_with_alt_text(tmp_path):
    md = image_md("ladder", tmp_path)
    assert "ladder.png" in md and "![" in md and "]()" not in md
