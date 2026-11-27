"""Tests for qa/fig_order_check.py (SIE plan Task 2 Step 1; written before the tool).

Rule (plan "Figures"; Phlebotomy ledger line 88: 201 references renumbered at
the end): figures are numbered F1, F2, ... in order of FIRST appearance in the
book (files in filename order, then line order). A first appearance is the
first prose reference "Figure Fn" or the placement `![Figure Fn. ...](path)`,
whichever comes first. The gate FAILS on:
  - a first appearance out of order (F3 before F2), or a gap;
  - a figure file in figures/src/ that no placement uses;
  - a placed figure that no prose sentence refers to;
  - a prose reference to a figure that is never placed;
  - a placement whose image file does not exist, or a figure placed twice.
HTML comments never count.
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "fig_order_check.py"


def place(n, name):
    return (f"![Figure F{n}. Caption {n}](../figures/src/{name}.svg \"Figure F{n}\"){{width=6.5in}}\n\n"
            "*Figure: original illustration by the author.*\n\n")


def ref(n):
    return f"Figure F{n} shows it.\n\n"


def build(tmp_path, files, svgs):
    root = tmp_path / "book"
    m = root / "manuscript"
    src = root / "figures" / "src"
    m.mkdir(parents=True)
    src.mkdir(parents=True)
    for name in svgs:
        (src / f"{name}.svg").write_text("<svg xmlns='http://www.w3.org/2000/svg'/>")
    for name, text in files.items():
        (m / name).write_text(text)
    return m


def run(m, *extra):
    r = subprocess.run([sys.executable, str(TOOL), str(m), *extra], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


def test_first_references_in_book_order_pass(tmp_path):
    m = build(tmp_path, {
        "02-regulators-participants.md": ref(1) + place(1, "regulator-map"),
        "06-debt-1.md": ref(2) + place(2, "seesaw") + "See Figure F1 again.\n\n" + ref(3) + place(3, "ladder"),
    }, ["regulator-map", "seesaw", "ladder"])
    rc, out = run(m)
    assert rc == 0, out
    assert "3 figure" in out


def test_f3_before_f2_fails(tmp_path):
    m = build(tmp_path, {
        "02-regulators-participants.md": ref(1) + place(1, "a"),
        "06-debt-1.md": ref(3) + place(3, "c") + ref(2) + place(2, "b"),
    }, ["a", "b", "c"])
    rc, out = run(m)
    assert rc == 1 and "F3" in out and "06-debt-1.md" in out, out


def test_order_is_by_file_name_then_line(tmp_path):
    # F2 is placed in an earlier-sorting file than F1 -> fail
    m = build(tmp_path, {
        "05-equity.md": ref(2) + place(2, "b"),
        "08-options.md": ref(1) + place(1, "a"),
    }, ["a", "b"])
    rc, out = run(m)
    assert rc == 1, out


def test_figure_file_with_no_reference_fails(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": ref(1) + place(1, "a")}, ["a", "orphan"])
    rc, out = run(m)
    assert rc == 1 and "orphan.svg" in out, out


def test_reference_with_no_figure_fails(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": ref(1) + place(1, "a") + ref(2)}, ["a"])
    rc, out = run(m)
    assert rc == 1 and "F2" in out, out


def test_placed_figure_never_referenced_in_prose_fails(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": place(1, "a")}, ["a"])
    rc, out = run(m)
    assert rc == 1 and "F1" in out and "prose" in out, out


def test_placement_with_missing_file_fails(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": ref(1) + place(1, "a")}, [])
    rc, out = run(m)
    assert rc == 1 and "a.svg" in out, out


def test_figure_placed_twice_fails(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": ref(1) + place(1, "a") + place(1, "a")}, ["a"])
    rc, out = run(m)
    assert rc == 1 and "twice" in out, out


def test_comments_are_ignored(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": "<!-- Figure F9 is planned -->\n\n" + ref(1) + place(1, "a")},
              ["a"])
    rc, out = run(m)
    assert rc == 0, out


def test_no_figures_passes(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": "# Chapter 2\n\nNo figures.\n"}, [])
    rc, out = run(m)
    assert rc == 0 and "0 figure" in out, out


def test_figures_dir_option(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": ref(1) + place(1, "a")}, ["a"])
    other = tmp_path / "elsewhere"
    other.mkdir()
    (other / "stray.svg").write_text("<svg/>")
    rc, out = run(m, "--figures", str(other))
    assert rc == 1 and "stray.svg" in out, out


def test_plural_reference_counts_every_figure_named(tmp_path):
    # "Figures F1 and F3" makes F3 the 2nd new figure -> fail
    m = build(tmp_path, {
        "02-regulators-participants.md": "Figures F1 and F3 compare them.\n\n" + place(1, "a") + ref(2)
        + place(2, "b") + place(3, "c"),
    }, ["a", "b", "c"])
    rc, out = run(m)
    assert rc == 1 and "F3" in out, out


# --- drafting mode (controller 2026-10-13): chapters are drafted out of order, so
# while the book is incomplete the gate allows gaps and unplaced later figures,
# but still fails a figure that appears before a lower-numbered one.

def test_drafting_allows_gap_and_unplaced_files(tmp_path):
    m = build(tmp_path, {
        "02-regulators-participants.md": ref(1) + place(1, "a"),
        "05-equity.md": ref(4) + place(4, "d"),
    }, ["a", "b", "c", "d"])
    rc, out = run(m, "--drafting")
    assert rc == 0, out


def test_drafting_still_fails_out_of_order(tmp_path):
    m = build(tmp_path, {
        "02-regulators-participants.md": ref(4) + place(4, "d"),
        "05-equity.md": ref(2) + place(2, "b"),
    }, ["b", "d"])
    rc, out = run(m, "--drafting")
    assert rc == 1 and "ORDER" in out, out


def test_drafting_still_fails_missing_file_and_unreferenced(tmp_path):
    m = build(tmp_path, {"02-regulators-participants.md": place(1, "missing")}, [])
    rc, out = run(m, "--drafting")
    assert rc == 1, out


def test_strict_mode_still_fails_the_gap(tmp_path):
    m = build(tmp_path, {
        "02-regulators-participants.md": ref(1) + place(1, "a"),
        "05-equity.md": ref(4) + place(4, "d"),
    }, ["a", "d"])
    rc, out = run(m)
    assert rc == 1, out
