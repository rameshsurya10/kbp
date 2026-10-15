"""Tests for qa/source_domain_check.py (renamed from brand_domain_check.py in
SIE Task 2; plan "Gates": no vendor, competitor, law-firm or Wikipedia source
in printed text or the Sources list, and no other company's mark such as
"Smart SIE"). The name list mirrors CONVENTIONS section 5 ("secondary never
clears"); add a name there and here together."""
import pathlib
import subprocess
import sys

TOOL = pathlib.Path(__file__).resolve().parents[1] / "source_domain_check.py"


def run(tmp_path, text):
    p = tmp_path / "99-x.md"
    p.write_text(text)
    return subprocess.run([sys.executable, str(TOOL), str(p)], capture_output=True, text=True)


def test_wikipedia_and_investopedia_urls_fail(tmp_path):
    assert run(tmp_path, "- Glossary. <https://en.wikipedia.org/wiki/Bond>\n").returncode == 1
    r = run(tmp_path, "see https://www.INVESTOPEDIA.com/terms/c/currentyield.asp\n")
    assert r.returncode == 1 and "SOURCE" in r.stdout


def test_other_company_mark_fails(tmp_path):
    assert run(tmp_path, "Unlike Smart SIE, this book ...\n").returncode == 1


def test_primary_sources_pass(tmp_path):
    r = run(tmp_path, "- FINRA Rule 3220. <https://www.finra.org/rules-guidance/rulebooks/finra-rules/3220>\n"
                      "- 17 CFR 240.15c6-1. <https://www.ecfr.gov/current/title-17/section-240.15c6-1>\n")
    assert r.returncode == 0, r.stdout


def test_html_comment_ignored(tmp_path):
    assert run(tmp_path, "<!-- checked against wikipedia first -->\nplain text\n").returncode == 0


import pytest  # noqa: E402

COMPETITORS = [
    "Kaplan's SIE License Exam Manual", "the SIE Exam For Dummies", "Achievable SIE", "ExamFX",
    "Securities Training Corporation", "Knopman Marks", "PassPerfect", "Solomon Exam Prep",
    "Series 7 Guru", "Test Prep Books", "Mometrix", "NS Publications", "Milestone EdSuccess",
    "Northgate Test Prep", "ExamCore Publishing", "Test Ace Academy",
]
SECONDARY_DOMAINS = [
    "https://www.examfx.com/resources/x", "https://blog.achievable.me/finra/x",
    "https://www.davispolk.com/insights/x", "https://www.morganlewis.com/pubs/2026/03/x",
    "https://www.willkie.com/publications/x", "https://www.aarp.org/money/x",
    "https://www.kaplanfinancial.com/x", "https://www.stcusa.com/x",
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
        "www.finra.org", "www.ecfr.gov", "www.sec.gov", "www.investor.gov", "www.msrb.org", "www.irs.gov",
        "www.federalreserve.gov", "home.treasury.gov", "www.treasurydirect.gov", "ofac.treasury.gov",
        "www.fincen.gov", "www.sipc.org", "www.bea.gov", "www.bls.gov", "www.nasaa.org", "www.theocc.com"])]
    r = run(tmp_path, "\n".join(lines) + "\n")
    assert r.returncode == 0, r.stdout


def test_ordinary_words_do_not_trip_the_gate(tmp_path):
    # words that contain a listed name's letters must not match
    r = run(tmp_path, "A dummy variable, a guru of nothing, a mountain of test prep and a book of practice.\n")
    assert r.returncode == 0, r.stdout
