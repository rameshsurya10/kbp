import subprocess, sys, pathlib, textwrap
QA = pathlib.Path(__file__).resolve().parents[1]

def run(tmp_path, md, sources):
    (tmp_path / "SOURCES.md").write_text(textwrap.dedent(sources))
    p = tmp_path / "04-x.md"; p.write_text(textwrap.dedent(md))
    r = subprocess.run([sys.executable, str(QA / "fig_credit_check.py"), str(p),
                        "--sources", str(tmp_path / "SOURCES.md")], capture_output=True, text=True)
    return r.returncode, r.stdout

SRC = "| heart.png | OpenStax Anatomy and Physiology 2e | CC BY 4.0 | https://openstax.org/x |\n"

# Controller ruling, 2026-09-28 (progress.md): NO OpenStax figures in this
# commercial book -- A&P/Biology/Chemistry 2e are CC BY-NC-SA 4.0
# (NonCommercial), confirmed in EXAM-FACTS.md. Figures now come from Servier
# Medical Art (CC BY 4.0, commercial use and modification allowed) or
# original code-drawn SVG. An OpenStax credit line must therefore be
# REJECTED, not accepted, regardless of what it claims about its own license.
def test_openstax_credited_listed_figure_rejected(tmp_path):
    rc, out = run(tmp_path, """
    ![The heart](figures/heart.png)

    *Figure: OpenStax, Anatomy and Physiology 2e, CC BY 4.0, openstax.org*
    """, SRC)
    assert rc == 1 and "OpenStax figures are NC-licensed" in out

def test_missing_credit_flagged(tmp_path):
    rc, out = run(tmp_path, """
    ![The heart](figures/heart.png)

    The heart has four chambers.
    """, SRC)
    assert rc == 1 and "credit" in out

def test_missing_sources_entry_flagged(tmp_path):
    rc, out = run(tmp_path, """
    ![Lungs](figures/lungs.png)
    *Figure: OpenStax, Anatomy and Physiology 2e, CC BY 4.0, openstax.org*
    """, SRC)
    assert rc == 1 and "SOURCES" in out

def test_original_svg_needs_original_credit(tmp_path):
    rc, _ = run(tmp_path, """
    ![Graph](figures/graph.svg)
    *Figure: original illustration by the author.*
    """, SRC + "| graph.svg | original | author | n/a |\n")
    assert rc == 0

# Probe finding (Task 2): generate_book.py runs pandoc with the raw_html
# extension enabled, so a drafter can size a figure with a raw HTML <img> tag
# instead of markdown ![]() syntax (markdown has no width attribute). The
# original IMG regex only matched ![]() and let an <img> figure through with
# NO credit-line check and NO SOURCES.md check at all -- a silent false
# negative on exactly the license-breach risk this gate exists to catch.
def test_html_img_tag_missing_credit_flagged(tmp_path):
    rc, out = run(tmp_path, """
    <img src="figures/heart.png" width="300" alt="The heart">

    Some unrelated prose that is not a credit line.
    """, SRC)
    assert rc == 1 and "credit" in out

def test_html_img_tag_openstax_credit_rejected(tmp_path):
    rc, out = run(tmp_path, """
    <img src="figures/heart.png" width="300" alt="The heart">

    *Figure: OpenStax, Anatomy and Physiology 2e, CC BY 4.0, openstax.org*
    """, SRC)
    assert rc == 1 and "OpenStax figures are NC-licensed" in out

# Fix round 1, finding 1 [Important] (reviewer, task-2-review.md): the IMG
# regex captures everything inside the parens as the path, including an
# optional Markdown title attribute -- ![x](figures/a.png "title") is
# perfectly legal Markdown, but the extracted "name" was the literal string
# 'a.png "title"', which never matches the real filename in SOURCES.md even
# when the row exists, so a validly credited, correctly-listed figure was
# wrongly flagged as "not listed in SOURCES.md". Uses a Servier credit line
# (not OpenStax) so this test exercises only the title-parsing fix, not the
# separate OpenStax-rejection behaviour covered above.
SRC_SERVIER = "| heart.png | Servier Medical Art | CC BY 4.0 | https://smart.servier.com |\n"

def test_markdown_title_syntax_not_captured_as_filename(tmp_path):
    rc, _ = run(tmp_path, '''
    ![The heart](figures/heart.png "The heart, cropped")

    *Figure: Servier Medical Art (smart.servier.com), CC BY 4.0*
    ''', SRC_SERVIER)
    assert rc == 0

# Fix round 1, finding 2 [Important] (controller ruling + reviewer,
# task-2-review.md): Servier Medical Art (CC BY 4.0, commercial use and
# modification allowed) is the new default figure source. A Servier credit
# line naming both "Servier Medical Art" and "CC BY 4.0" must pass.
def test_servier_credited_listed_figure_passes(tmp_path):
    rc, _ = run(tmp_path, """
    ![The heart](figures/heart.png)

    *Figure: Servier Medical Art (smart.servier.com), CC BY 4.0*
    """, SRC_SERVIER)
    assert rc == 0

# Fix round 1, findings 2 + 3 [Important/Minor]: a credit line that names
# Servier but omits the license (or gets it wrong) must be REJECTED -- and,
# per finding 3, reported as "wrong license" (the line is present, just
# non-conforming), not the misleading "missing credit line".
def test_servier_without_license_fails(tmp_path):
    rc, out = run(tmp_path, """
    ![The heart](figures/heart.png)

    *Figure: Servier Medical Art (smart.servier.com)*
    """, SRC_SERVIER)
    assert rc == 1 and "wrong license" in out and "missing credit line" not in out
