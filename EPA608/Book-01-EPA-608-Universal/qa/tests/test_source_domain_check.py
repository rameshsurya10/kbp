"""Tests for qa/source_domain_check.py (EPA608 Book 1; ported 2026-11-12 from
CRCST): no vendor, competitor, HVAC trade/blog or Wikipedia source in printed text
or the Sources list, and no claim misuse ("EPA-approved study guide", "actual exam
questions", "official EPA 608 study guide"; EXAM-FACTS section 6). The book MAY
say EPA approves certifying programs (40 CFR 82.161). The name list mirrors
CONVENTIONS section 5; add a name there and here together."""
import pathlib
import subprocess
import sys

import pytest

TOOL = pathlib.Path(__file__).resolve().parents[1] / "source_domain_check.py"


def run(tmp_path, text):
    p = tmp_path / "99-x.md"
    p.write_text(text)
    return subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)


def test_wikipedia_and_trade_blog_urls_fail(tmp_path):
    assert run(tmp_path, "- Glossary. <https://en.wikipedia.org/wiki/Refrigerant>\n").returncode == 1
    r = run(tmp_path, "see https://www.ACHRNEWS.com/articles/166686\n")
    assert r.returncode == 1 and "SOURCE" in r.stdout


@pytest.mark.parametrize("text", ["this EPA-approved study guide", "EPA approved practice questions",
                                  "actual exam questions", "real EPA exam questions",
                                  "the official EPA 608 study guide"])
def test_claim_misuse_fails(tmp_path, text):
    assert run(tmp_path, f"Prepare with {text}.\n").returncode == 1, text


def test_correct_program_wording_passes(tmp_path):
    r = run(tmp_path, "You test with an EPA-approved certifying program (40 CFR 82.161). "
                      "The certifying organizations report a revised question bank for 2027.\n")
    assert r.returncode == 0, r.stdout


def test_primary_sources_pass(tmp_path):
    r = run(tmp_path, "- 40 CFR 82.157. <https://www.law.cornell.edu/cfr/text/40/82.157>\n"
                      "- EPA, Section 608 Test Topics. <https://www.epa.gov/section608/test-topics>\n")
    assert r.returncode == 0, r.stdout


def test_html_comment_ignored(tmp_path):
    assert run(tmp_path, "<!-- checked against wikipedia first -->\nplain text\n").returncode == 0


COMPETITORS = [
    "Mometrix", "Kaplan", "Newstone", "Test Prep Books", "TPB Publishing", "Apex Test Prep",
    "Union Test Prep", "Smart Edition", "Ascencia", "HVAC For Dummies", "Practice Test Geeks",
]
SECONDARY_DOMAINS = [
    "https://quizlet.com/x", "https://study.com/x", "https://www.chegg.com/x",
    "https://www.mometrix.com/academy/x", "https://hvacrschool.com/x", "https://www.pass608.com/x",
    "https://blog.supplyhouse.com/x", "https://www.escogroup.org/x", "https://www.skillcat.app/x",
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
        "www.epa.gov", "www.law.cornell.edu", "www.ecfr.gov", "www.osha.gov", "www.cdc.gov",
        "www.phmsa.dot.gov", "www.federalregister.gov", "www.ashrae.org", "www.ahrinet.org", "www.ul.com"])]
    r = run(tmp_path, "\n".join(lines) + "\n")
    assert r.returncode == 0, r.stdout


def test_ordinary_words_do_not_trip_the_gate(tmp_path):
    # words that contain a listed name's letters must not match
    r = run(tmp_path, "A dummy load, a smart thermostat, a mountain of test prep, the official ASHRAE 15 title, "
                      "EPA-approved recovery equipment testing organizations, and ESCO-style wording.\n")
    assert r.returncode == 0, r.stdout
