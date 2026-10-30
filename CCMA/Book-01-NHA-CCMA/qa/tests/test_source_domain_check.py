"""Tests for qa/source_domain_check.py (CCMA Book 1; ported 2026-10-28 from
SIE): no vendor, competitor, consumer-health or Wikipedia source in printed text
or the Sources list, and no trademark misuse ("CCMA®", "NHA®", or the CCMA
presented as the AAMA's "Certified Medical Assistant"). The name list mirrors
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


def test_wikipedia_and_consumer_health_urls_fail(tmp_path):
    assert run(tmp_path, "- Glossary. <https://en.wikipedia.org/wiki/Pulse>\n").returncode == 1
    r = run(tmp_path, "see https://www.HEALTHLINE.com/health/normal-pulse\n")
    assert r.returncode == 1 and "SOURCE" in r.stdout


@pytest.mark.parametrize("text", ["the CCMA® exam", "NHA® certification",
                                  "the Certified Medical Assistant (CCMA) exam"])
def test_trademark_misuse_fails(tmp_path, text):
    assert run(tmp_path, f"Prepare for {text}.\n").returncode == 1, text


def test_correct_credential_name_passes(tmp_path):
    r = run(tmp_path, "the Certified Clinical Medical Assistant (CCMA) exam from NHA\n"
                      "National Healthcareer Association® is a registered trademark of Assessment Technologies Institute, L.L.C.\n")
    assert r.returncode == 0, r.stdout


def test_primary_sources_pass(tmp_path):
    r = run(tmp_path, "- 29 CFR 1910.1030. <https://www.ecfr.gov/current/title-29/section-1910.1030>\n"
                      "- CDC, Standard Precautions. <https://www.cdc.gov/infection-control/hcp/basics/standard-precautions.html>\n")
    assert r.returncode == 0, r.stdout


def test_html_comment_ignored(tmp_path):
    assert run(tmp_path, "<!-- checked against wikipedia first -->\nplain text\n").returncode == 0


COMPETITORS = [
    "Mometrix", "Kaplan Medical Assisting", "Newstone", "MED PREP", "Clinical Prep Academy",
    "Test Prep Books", "TPB Publishing", "Apex Test Prep", "Union Test Prep", "Smart Edition",
    "Ascencia", "Medical Assisting For Dummies", "GoCert", "Practice Test Geeks",
]
SECONDARY_DOMAINS = [
    "https://www.webmd.com/x", "https://www.verywellhealth.com/x", "https://www.medicalnewstoday.com/x",
    "https://nurseslabs.com/x", "https://www.registerednursern.com/x", "https://quizlet.com/x",
    "https://study.com/x", "https://www.chegg.com/x", "https://www.mometrix.com/academy/x",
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
        "www.nhanow.com", "www.ecfr.gov", "www.cdc.gov", "www.osha.gov", "www.cms.gov", "www.hhs.gov",
        "www.fda.gov", "www.dea.gov", "medlineplus.gov", "www.nhlbi.nih.gov", "www.nimh.nih.gov",
        "www.ncbi.nlm.nih.gov", "www.ahrq.gov", "www.ada.gov", "www.healthit.gov", "vaers.hhs.gov"])]
    r = run(tmp_path, "\n".join(lines) + "\n")
    assert r.returncode == 0, r.stdout


def test_ordinary_words_do_not_trip_the_gate(tmp_path):
    # words that contain a listed name's letters must not match
    r = run(tmp_path, "A dummy pad, a med cart, a smart patient, a mountain of test prep, the CMA? no -- a clinical medical assistant.\n")
    assert r.returncode == 0, r.stdout
