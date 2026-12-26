"""2026-12-26 (main's M176): a page that is retired says so at its head, points to what took its place, and is asked to be current by nothing."""
import importlib.util
import pathlib
import re
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
RETIRED = ("docs/THE_FRAMEWORK.md", "docs/THE_SM_VERDICT.md", "docs/THE_LADDER.md", "docs/THE_CAMPAIGN.md", "docs/THE_CLAIM.md", "docs/RECOGNITION.md", "ROADMAP.md",
           "docs/ROADMAP.md", "docs/MASTERPLAN.md", "docs/GUT_REQUIREMENTS_LEDGER.md")


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def head_problems(text, exists):
    """what is missing at the head of a retired page"""
    head = "\n".join(text.split("\n")[:8])
    bad = [] if re.search(r"^<!-- doc-currency: frozen -->$", head, re.M) else ["it is not marked frozen"]
    m = re.search(r"^> \*\*RETIRED \d{4}-\d{2}-\d{2}, and kept as written:\*\* .*?Today: (.*)$", head, re.M)
    if not m:
        return bad + ["it does not say that it is retired, since when, and what holds today"]
    to = re.findall(r"`([^`]+\.md)`", m.group(1))
    return bad + (["it points to nothing"] if not to else ["it points to %s, which is not there" % p for p in to if not exists(p)] + ["it points to a retired page" for p in to if p in RETIRED])


@pytest.mark.parametrize("rel", RETIRED)
def test_a_retired_page_says_so_and_points_on(rel):
    assert head_problems((ROOT / rel).read_text(encoding="utf-8"), lambda p: (ROOT / p).is_file()) == []


def test_the_check_can_fail():
    good = "# A page\n\n<!-- doc-currency: frozen -->\n> **RETIRED 2026-12-26, and kept as written:** old. Today: `docs/THE_PATH.md`.\n"
    assert head_problems(good, lambda p: True) == []
    assert "which is not there" in head_problems(good, lambda p: False)[0]
    assert head_problems(good.replace("frozen", "living"), lambda p: True) == ["it is not marked frozen"]
    assert "since when" in head_problems("# A page\n\n<!-- doc-currency: frozen -->\n", lambda p: True)[0]
    assert head_problems(good.replace("THE_PATH", "THE_LADDER"), lambda p: True) == ["it points to a retired page"]


def test_nothing_asks_a_retired_page_to_be_current():
    G, D, C, F = _load("g_retired", "scripts/gates/gates.py"), _load("d_retired", "scripts/review/documents.py"), _load("c_retired", "scripts/checks/doc_currency.py"), _load(
        "f_retired", "scripts/checks/doc_facts.py")
    asked = set(G.VIEWS) | set(C.DECLARED_DEBT) | set(F.FRONT) | {d for docs in D.ROOMS.values() for d in docs}
    assert asked & set(RETIRED) == set()
    assert "docs/THE_PATH.md" in G.VIEWS and "docs/THE_PATH.md" in F.FRONT
