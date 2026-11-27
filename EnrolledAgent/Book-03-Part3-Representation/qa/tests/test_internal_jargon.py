"""Tests for qa/internal_jargon.py (EA3-2026, 2026-11-26): pipeline vocabulary
(the source cache, KEY-FACTS, GAP rows, drafting notes, lanes, SME ledgers,
TODO, VERIFY, FACT-CHECK, ESCALATE, the controller) never prints; comments and
[VERIFY: ...] tags are not printed text; ordinary English uses of "ledger",
"drafting", "verify", "gap" and "key facts" stay allowed."""
import pathlib
import subprocess
import sys

import pytest

QA = pathlib.Path(__file__).resolve().parents[1]
TOOL = QA / "internal_jargon.py"
RUN_ALL = QA / "run_all.sh"


def run(tmp_path, text):
    p = tmp_path / "14-x.md"
    p.write_text(text)
    return subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)


@pytest.mark.parametrize("text", [
    "**Q61.** Based on the IRS payment-plan page as cached, which option fits her best?\n",   # the real leak
    "- IRS Pub 5, Your Appeal Rights - edition read from the cached text. <https://x>\n",
    "Rates come from the refcache.\n",
    "See KEY-FACTS-2026-PROCEDURE for the amount.\n",
    "This row is a GAP and is never keyed.\n",
    "TODO: confirm the fee.\n",
    "The fee is $140 (VERIFY in the form).\n",
    "FACT-CHECK the dates before approval.\n",
    "Open rows go to ESCALATE.\n",
    "The controller re-computes the dates.\n",
    "The d3 lane wrote this chapter.\n",
    "Record it in the SME ledger.\n",
    "Each ledger row quotes the source.\n",
    "See the drafting notes for the source list.\n",
])
def test_jargon_in_printed_text_fails(tmp_path, text):
    r = run(tmp_path, text)
    assert r.returncode == 1 and "JARGON" in r.stdout, r.stdout


@pytest.mark.parametrize("text", [
    "<!-- drafting-notes: every rule was read in tools/refcache; KEY-FACTS GAP rows are never keyed -->\n",
    "<!-- FACT-CHECK: dates | irs_keep_records l.4 -->\n",
    "The fee is $140 [VERIFY: f23 (fee)] and is paid online.\n",
    "The agent asks for the client's general ledger.\n",
    "D. Recording a client's cash receipts in her own ledger\n",
    "A contractor has been drafting protest letters for the firm.\n",
    "Drafting a will is the practice of law.\n",
    "Revenue officers verify the statement against IRS records.\n",
    "D reads the gap as a shield.\n",
    "Parents may enroll dependents. Key facts: the PIN changes every year.\n",
    "A taxpayer who changes lanes on the highway.\n",
])
def test_ordinary_text_passes(tmp_path, text):
    r = run(tmp_path, text)
    assert r.returncode == 0, r.stdout


def test_line_numbers_survive_multiline_comments(tmp_path):
    r = run(tmp_path, "<!-- one\ntwo\nthree -->\nclean line\nthe controller decides\n")
    assert r.returncode == 1 and ":5: [controller]" in r.stdout


def test_wired_into_run_all():
    assert "gate internal_jargon.py manuscript/*.md" in RUN_ALL.read_text()
