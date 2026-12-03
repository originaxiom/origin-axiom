"""2026-12-03 (main's M129; register row P-885): a stated dependency is read as the allowed list reads it.

sm3's six sealed verdicts (Q0140, Q0141, Q0157, Q0170, Q0177, Q0181) state their scripts' packages with a leading space
(['mpmath', ' sympy', ' python-flint']) or as "standard library" without the article. Each names an allowed package, and
the form refused them. The card form (card_form.py) and the peer note's form (peer_note.py, which a banking verdict is
checked by) now read each name through card_form.package: stripped, and "standard library" as "the standard library".
Anything else outside the list is refused as before: a near-miss spelling, another case, an empty name. rerun.py reads
no stated name (it reads the script's imports), so it has nothing to read the same way."""
import copy
import importlib.util
import json
import pathlib
import re
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


CF = _load("card_form_for_m129", "scripts/queue/card_form.py")
CARDS = _load("card_tests_for_m129", "tests/test_card_form.py")
PT = _load("peer_tests_for_m129", "tests/test_queue_peer_note.py")
BT = _load("banking_tests_for_m129", "tests/test_queue_banking.py")
PN, BK = PT.PN, BT.BK
LINE = "depends on the standard library\n  and python-flint, run as"
SM3 = (["mpmath", " sympy", " python-flint"], ["standard library"], [" standard library ", "numpy"],
       ["the standard library"])


def _card(depends):
    assert CARDS.TWIN.count(LINE) == 1
    return CF.form_problems(CARDS.TWIN.replace(LINE, "depends on %s, run as" % depends))


def _deps(problems):
    return [b for b in problems if "depends" in b]


def test_the_card_form_reads_each_name_stripped_and_the_standard_library_with_or_without_its_article():
    for depends in ("standard library", "standard library and mpmath", " mpmath,  sympy and  python-flint",
                    "the standard library and python-flint"):
        assert _card(depends) == [], depends
    for depends, outside in (("standard libary", "standard libary"), ("Standard library", "Standard library"),
                             ("the standard library and numpyy", "numpyy"), ("mpmath, pandas", "pandas"),
                             ("a standard library", "a standard library")):
        assert _deps(_card(depends)) == ["decisive script depends on what is not allowed: %s" % outside], depends


@pytest.mark.parametrize("depends", SM3)
def test_a_note_or_a_banking_verdict_states_its_packages_as_sm3_did(depends):
    n = PT._note("Q0140", "0" * 40)
    n["script"]["depends"] = depends
    assert PN.form_problems(n) == [], depends                 # on main's head: "depends on what is not allowed"
    card = PN._as_card(n)                                   # the run written for the rerun names them as the list does
    assert "depends on %s, run as" % " and ".join(CF.package(d) for d in depends) in card
    assert all(CF.package(d) in CF.ALLOWED for d in depends)
    v = json.loads(BT._verdict("Q0140", "0" * 40, "fam1-v1-unset-06"))
    v["script"]["depends"] = depends
    assert not [b for b in BK.form_problems(v) if "depend" in b], depends


@pytest.mark.parametrize("depends, words", [
    (["sympi"], "not allowed: sympi"), ([""], "not allowed: "), (["  "], "not allowed: "),
    (["Mpmath"], "not allowed: Mpmath"), (["the standard library", "standard libray"], "not allowed: standard libray"),
    (["sympy", " sympy"], "each named once"), (["standard library", "the standard library"], "each named once"),
])
def test_anything_else_outside_the_list_is_refused_as_before(depends, words):
    n = PT._note("Q0140", "0" * 40)
    n["script"]["depends"] = depends
    assert any(words in b for b in PN.form_problems(n)), (depends, PN.form_problems(n))
    v = json.loads(BT._verdict("Q0140", "0" * 40, "fam1-v1-unset-06"))
    v["script"]["depends"] = copy.deepcopy(depends)
    assert any(words in b for b in BK.form_problems(v)), depends


def test_one_reader_of_a_stated_name():
    assert CF.package(" sympy ") == "sympy" and CF.package("standard library") == "the standard library"
    assert CF.package("the standard library") == "the standard library" and CF.package("") == ""
    assert CF.not_allowed(["mpmath", " sympy", "standard library", "pandas", ""]) == ["pandas", ""]
    for rel in ("scripts/queue/peer_note.py", "scripts/queue/card_form.py"):
        src = (ROOT / rel).read_text(encoding="utf-8")
        assert not re.search(r"\b\w+ not in (CF\.)?ALLOWED\b", src), rel   # a bare name read against the list
