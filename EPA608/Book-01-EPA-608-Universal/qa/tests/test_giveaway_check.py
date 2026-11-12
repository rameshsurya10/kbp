"""Tests for qa/giveaway_check.py, re-pointed to the SIE book (Task 1), then CCMA, CRCST and EPA608.

Calibration ruling (clone source, kept; Task 2 re-calibrates): every item in
this book is a knowledge item, so a section item's key phrase ("current
yield", "T+1") is NOT probed on its own -- it must appear in the teaching that
explains it. What IS probed for every section:
  - SCENARIO: an exam stem that shares a run of >= SCENARIO_RUN words with a
    chapter teaching paragraph, rationale or chapter item, where that same
    source unit also contains the exam key -> BLOCKING (GIVEAWAY);
    the run without the key -> advisory WARN (scenario echo, hand check);
  - TARGET terms declared in the item (<!-- TARGET: ... -->);
  - untagged items get the full probe set (key, stem term).
Chapter items vs their own chapter stay ADVISORY (WARN, exit 0).
Teaching files are chapters 02-11; the exam files (12-, 13-, 14-) are probed (EPA608
2026-11-12; fixture content is the generic SIE text, kept).
Tags use the extended form <!-- TAG: sN | OUTLINE: x.y | TEACH: anchor -->.
"""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "giveaway_check.py"


def item(q, stem, opts, key, tag=None, extra="", rat="rationale."):
    out = (f"**Q{q}.** {stem}\n\n" + "\n".join(f"{L}. {o}" for L, o in zip("ABCD", opts))
           + f"\n\n### Answer key\n**Q{q}: {key}** — {rat}\n{extra}\n")
    if tag:
        out += f"<!-- TAG: {tag} | OUTLINE: 3.1.1 -->\n"
    return out + "\n"


def run(m):
    r = subprocess.run([sys.executable, str(TOOL), str(m)], capture_output=True, text=True)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout


ORDER_OPTS = ["Market order", "Buy stop order", "Sell limit order", "Sell stop order"]
SCENARIO = ("A customer holds 300 shares of Harbor Ridge Corp. bought well below today's price and wants "
            "to protect the gain if the stock falls. Which order should be entered?")


def build(tmp_path, teaching, ch_items="", exam=None, exam2=None, glossary="| Term | Meaning |",
          chapter="10-trading-settlement.md"):
    m = tmp_path / "m"
    m.mkdir()
    (m / chapter).write_text(
        "# Chapter 12\n\n" + teaching + "\n\n"
        + (ch_items or item(1, "Which date settles a regular-way trade?", ["w", "x", "y", "z"], "A", "s3")))
    (m / "99-back-matter.md").write_text("# Glossary\n\n" + glossary + "\n\n# Sources\n")
    if exam is not None:
        (m / "12-practice-exam-1.md").write_text(exam)
    if exam2 is not None:
        (m / "13-practice-exam-2.md").write_text(exam2)
    return m


def test_section_key_in_teaching_is_not_a_giveaway(tmp_path):
    ex = item(7, "Which order protects a long stock position against a fall in price?", ORDER_OPTS, "D", "s3")
    rc, out = run(build(tmp_path, "A sell stop order protects a gain on a long position.", exam=ex))
    assert rc == 0, out


def test_exam_scenario_and_key_in_teaching_example_blocks(tmp_path):
    teach = "Worked example. " + SCENARIO + " The answer is a sell stop order placed below the market."
    ex = item(12, SCENARIO, ORDER_OPTS, "D", "s3")
    rc, out = run(build(tmp_path, teach, exam=ex))
    assert rc == 1 and "GIVEAWAY 12-practice-exam-1.md Q12" in out and "scenario" in out, out


def test_teaching_in_a_teen_numbered_chapter_is_in_the_haystack(tmp_path):
    teach = "Worked example. " + SCENARIO + " The answer is a sell stop order placed below the market."
    ex = item(12, SCENARIO, ORDER_OPTS, "D", "s3")
    rc, out = run(build(tmp_path, teach, exam=ex, chapter="11-prohibited-activities.md"))
    assert rc == 1 and "11-prohibited-activities.md" in out, out


def test_exam_scenario_and_key_in_chapter_rationale_blocks(tmp_path):
    ch = item(3, "Which order fits?", ORDER_OPTS, "D", "s3",
              rat=SCENARIO + " Sell stop order is the right choice here.")
    ex = item(40, SCENARIO, ORDER_OPTS, "D", "s3")
    rc, out = run(build(tmp_path, "Plain teaching about order types.", ch_items=ch, exam=ex))
    assert rc == 1 and "GIVEAWAY 12-practice-exam-1.md Q40" in out, out


def test_exam_reusing_a_chapter_item_scenario_with_same_key_blocks(tmp_path):
    ch = item(3, SCENARIO, ORDER_OPTS, "D", "s3")
    ex = item(41, SCENARIO, ORDER_OPTS, "D", "s3")
    rc, out = run(build(tmp_path, "Plain teaching about order types.", ch_items=ch, exam=ex))
    assert rc == 1 and "Q41" in out, out


def test_scenario_echo_without_key_is_advisory(tmp_path):
    teach = "Worked example. " + SCENARIO + " Think about which order triggers on a falling price."
    ex = item(13, SCENARIO, ORDER_OPTS, "D", "s3")
    rc, out = run(build(tmp_path, teach, exam=ex))
    assert rc == 0 and "WARN" in out and "Q13" in out, out


def test_stock_stem_phrase_alone_is_not_a_scenario(tmp_path):
    teach = "Ask yourself: which of the following is true? Then read every option."
    ex = item(14, "A registered representative receives a customer complaint by email. Which of the following is true?",
              ["It must be reported to the firm", "It may be ignored", "It is settled by the customer",
               "It goes to the issuer"], "A", "s4")
    rc, out = run(build(tmp_path, teach, exam=ex))
    assert rc == 0 and "Q14" not in out, out


def test_second_exam_file_is_probed(tmp_path):
    teach = "Worked example. " + SCENARIO + " The answer is a sell stop order."
    ex2 = item(5, SCENARIO, ORDER_OPTS, "D", "s3")
    rc, out = run(build(tmp_path, teach, exam2=ex2))
    assert rc == 1 and "GIVEAWAY 13-practice-exam-2.md Q5" in out, out


def test_exam_target_marker_fails(tmp_path):
    ex = item(75, "What does the term hypothecation describe?",
              ["a", "b", "c", "d"], "B", "s3", extra="<!-- TARGET: hypothecation -->")
    rc, out = run(build(tmp_path, "Hypothecation is pledging securities as collateral for a margin loan.", exam=ex))
    assert rc == 1 and "GIVEAWAY 12-practice-exam-1.md Q75" in out, out


def test_exam_key_in_glossary_for_untagged_item_fails(tmp_path):
    ex = item(9, "Which term names the price at which an option holder may buy or sell?",
              ["premium", "strike price", "parity", "basis"], "B")   # untagged: full probe set
    rc, out = run(build(tmp_path, "plain text", exam=ex,
                        glossary="| strike price | the price at which an option is exercised |"))
    assert rc == 1, out


def test_chapter_target_marker_is_advisory(tmp_path):
    ch = item(4, "Which term fits?", ["churning", "front running", "freeriding", "marking the close"], "B", "s3",
              extra="<!-- TARGET: front running -->")
    rc, out = run(build(tmp_path, "Front running means trading ahead of a block order.", ch_items=ch))
    assert rc == 0 and "WARN" in out and "front running" in out, out


def test_missing_exam_files_do_not_crash(tmp_path):
    rc, out = run(build(tmp_path, "plain text"))
    assert rc == 0 and "0 exam test items" in out, out


def test_empty_manuscript_passes(tmp_path):
    m = tmp_path / "m"
    m.mkdir()
    (m / "01-sie-decoded.md").write_text("# Chapter 1\n\nNo items here.\n")
    rc, out = run(m)
    assert rc == 0 and "0 test items" in out


def test_quick_reference_scenario_with_key_is_a_giveaway(tmp_path):
    """The back-matter "Key Dates and Numbers" section is in the exam haystack."""
    ex = item(12, "A customer buys shares on a Monday that is a normal business day with no holiday. "
              "On which day does the trade settle?", ["Monday", "Tuesday settlement day", "Wednesday", "Friday"],
              "B", "s3")
    m = build(tmp_path, "plain teaching text", exam=ex)
    qr = ("# Key Dates and Numbers\n\n"
          "A customer buys shares on a Monday that is a normal business day with no holiday: "
          "Tuesday settlement day.\n\n")
    back = m / "99-back-matter.md"
    back.write_text(qr + back.read_text())
    rc, out = run(m)
    assert rc == 1 and "quick reference" in out, out


def test_quick_reference_without_key_passes(tmp_path):
    ex = item(13, "How many business days after trade date does a regular-way trade settle?",
              ["One", "Two", "Three", "Five"], "A", "s3")
    m = build(tmp_path, "plain teaching text", exam=ex)
    back = m / "99-back-matter.md"
    back.write_text("# Key Dates and Numbers\n\nDates are counted in business days.\n\n" + back.read_text())
    rc, out = run(m)
    assert rc == 0, out


# ---- Task 2 Step 4 calibration fixtures (ruling recorded in CONVENTIONS) ----
# Two SIE-shaped cases fix where the gate draws its line:
#   (1) an EXAM stem whose scenario AND key appear verbatim in a chapter
#       rationale -> BLOCKING (exit 1, "GIVEAWAY");
#   (2) a CHAPTER item that practices a fact its own chapter teaches, even with
#       the same scenario and key in the teaching -> ADVISORY (exit 0, "WARN").
# The gate matches exact forms only; a paraphrased giveaway passes it, which
# is why every exam brief and review carries a hand synonym-check.

MUNI_SCENARIO = ("An investor in the 24 percent federal bracket compares a municipal bond yielding 3.5 percent "
                 "with a taxable corporate bond. Which taxable yield gives the same after-tax return?")
MUNI_OPTS = ["2.66%", "3.50%", "4.34%", "4.61%"]


def test_calibration_exam_scenario_and_key_in_chapter_rationale_is_blocking(tmp_path):
    ch = item(5, "Which taxable yield matches a 3% municipal yield at a 30% bracket?",
              ["2.10%", "3.00%", "3.90%", "4.29%"], "D", "s2",
              rat="Correct: " + MUNI_SCENARIO + " The answer is 4.61% because 3.5 / 0.76 = 4.61.")
    ex = item(30, MUNI_SCENARIO, MUNI_OPTS, "D", "s2")
    rc, out = run(build(tmp_path, "Plain teaching on tax-equivalent yield.", ch_items=ch, exam=ex,
                        chapter="07-municipal.md"))
    assert rc == 1 and "GIVEAWAY 12-practice-exam-1.md Q30" in out and "07-municipal.md rationale" in out, out


def test_calibration_chapter_item_practicing_its_own_teaching_is_advisory(tmp_path):
    teach = "Worked example. " + MUNI_SCENARIO + " Divide 3.5 by 0.76 to get 4.61%."
    ch = item(6, MUNI_SCENARIO, MUNI_OPTS, "D", "s2")
    rc, out = run(build(tmp_path, teach, ch_items=ch, chapter="07-municipal.md"))
    assert rc == 0 and "WARN 07-municipal.md Q6" in out and "GIVEAWAY" not in out, out


def test_calibration_paraphrased_giveaway_is_not_seen(tmp_path):
    # Documents the known limit: same fact, reworded scenario -> the gate passes.
    teach = "Worked example. A buyer taxed at 24% weighs a 3.5% tax-free bond; the taxable match is 4.61%."
    ex = item(31, MUNI_SCENARIO, MUNI_OPTS, "D", "s2")
    rc, out = run(build(tmp_path, teach, exam=ex, chapter="07-municipal.md"))
    assert rc == 0, out
