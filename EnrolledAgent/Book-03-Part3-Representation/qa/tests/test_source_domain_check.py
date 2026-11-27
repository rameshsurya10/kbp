"""Tests for qa/source_domain_check.py (EA1-2026; cloned 2026-11-17 from EPA608):
no vendor, competitor, tax blog, paid tax service or Wikipedia source in printed
text or the Sources list, and no claim misuse ("official study guide",
"IRS-approved", "actual / recalled exam questions", "guarantee", IRS seal
language) and never the obsolete Prometric scale (EXAM-FACTS sections 1, 10).
"IRS", "Enrolled Agent" and "Special Enrollment Examination (SEE)" stay allowed
as descriptive exam identifiers. The name list mirrors CONVENTIONS section 5;
add a name there and here together."""
import pathlib
import subprocess
import sys

import pytest

TOOL = pathlib.Path(__file__).resolve().parents[1] / "source_domain_check.py"


def run(tmp_path, text):
    p = tmp_path / "99-x.md"
    p.write_text(text)
    return subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)


def test_wikipedia_and_tax_blog_urls_fail(tmp_path):
    assert run(tmp_path, "- Glossary. <https://en.wikipedia.org/wiki/Enrolled_agent>\n").returncode == 1
    r = run(tmp_path, "see https://www.INVESTOPEDIA.com/terms/e/enrolledagent.asp\n")
    assert r.returncode == 1 and "SOURCE" in r.stdout


@pytest.mark.parametrize("text", [
    "this IRS-approved study guide", "the official study guide", "official IRS practice questions",
    "the official EA review", "actual exam questions", "real SEE exam questions", "recalled exam questions",
    "a pass guarantee", "guaranteed results", "the IRS seal", "a Treasury emblem",
    "a book endorsed by the IRS", "Treasury-approved", "officially approved",
])
def test_claim_misuse_fails(tmp_path, text):
    assert run(tmp_path, f"Prepare with {text}.\n").returncode == 1, text


@pytest.mark.parametrize("text", ["a scaled score of 40-130", "scores run 40 to 130",
                                  "the passing score is 105", "a passing score of 105"])
def test_obsolete_prometric_scale_fails(tmp_path, text):
    assert run(tmp_path, f"Under Prometric, {text}.\n").returncode == 1, text


def test_descriptive_exam_identifiers_pass(tmp_path):
    r = run(tmp_path, "The IRS Special Enrollment Examination (SEE) is the Enrolled Agent exam. "
                      "PSI Services LLC administers it; scores run from 200 to 800 and 500 passes. "
                      "File Form 23 with the IRS within one year.\n")
    assert r.returncode == 0, r.stdout


def test_primary_sources_pass(tmp_path):
    r = run(tmp_path, "- 26 U.S.C. 24. <https://www.law.cornell.edu/uscode/text/26/24>\n"
                      "- IRS, Rev. Proc. 2025-32. <https://www.irs.gov/pub/irs-drop/rp-25-32.pdf>\n")
    assert r.returncode == 0, r.stdout


def test_html_comment_ignored(tmp_path):
    assert run(tmp_path, "<!-- checked against wikipedia first -->\nplain text\n").returncode == 0


COMPETITORS = [
    "HOCK", "PassKey", "Gleim", "Fast Forward Academy", "Surgent", "Lambers", "Becker", "NATP",
    "Mometrix", "Kaplan", "Newstone", "Test Prep Books", "TPB Publishing", "Apex Test Prep",
    "Union Test Prep", "Smart Edition", "Ascencia", "Taxes For Dummies", "Practice Test Geeks",
    "TurboTax", "H&R Block", "TaxAct", "CCH", "Checkpoint RIA", "Tax Notes", "Bloomberg Tax",
]
SECONDARY_DOMAINS = [
    "https://quizlet.com/x", "https://study.com/x", "https://www.chegg.com/x",
    "https://www.mometrix.com/academy/x", "https://www.nerdwallet.com/x", "https://www.kiplinger.com/x",
    "https://www.bankrate.com/x", "https://www.forbes.com/x", "https://www.gleim.com/x",
]


@pytest.mark.parametrize("name", COMPETITORS)
def test_competitor_names_fail(tmp_path, name):
    r = run(tmp_path, f"Unlike {name}, this book explains the rule.\n")
    assert r.returncode == 1 and "SOURCE" in r.stdout, (name, r.stdout)


@pytest.mark.parametrize("url", SECONDARY_DOMAINS)
def test_secondary_domains_fail(tmp_path, url):
    r = run(tmp_path, f"- A secondary page. <{url}>\n")
    assert r.returncode == 1, (url, r.stdout)


def test_every_primary_issuer_passes(tmp_path):
    lines = [f"- Source {i}. <https://{d}/x>" for i, d in enumerate([
        "www.irs.gov", "www.law.cornell.edu", "uscode.house.gov", "www.ecfr.gov", "www.congress.gov",
        "www.govinfo.gov", "www.ssa.gov", "www.fincen.gov", "www.federalregister.gov", "www.treasury.gov"])]
    r = run(tmp_path, "\n".join(lines) + "\n")
    assert r.returncode == 0, r.stdout


def test_ordinary_words_do_not_trip_the_gate(tmp_path):
    # words that contain a listed name's letters must not match
    r = run(tmp_path, "A dummy return, smart planning, a mountain of test prep, the official name of Form 709, "
                      "a shocking surgeon, hockey tickets, a beckoning refund, and IRS Publication 17.\n")
    assert r.returncode == 0, r.stdout
