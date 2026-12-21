from tools.worksheets import SHEETS, sheet_md, sheets_md


def test_each_sheet_has_its_columns_and_blank_rows():
    s = SHEETS["inventory"]
    md = sheet_md(s)
    header = "| " + " | ".join(s["columns"]) + " |"
    assert header in md
    blank = "|" + "|".join(["   "] * len(s["columns"])) + "|"
    assert md.count(blank) == s["rows"]


def test_every_sheet_starts_on_its_own_page():
    md = sheets_md()
    assert md.count("::: {.worksheet}") == len(SHEETS)


def test_the_five_promised_sheets_exist():
    assert set(SHEETS) == {"household", "inventory", "rotation", "shopping", "water"}
