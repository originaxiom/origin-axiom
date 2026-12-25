"""2026-12-25 (main's M158 and M161; register row P-885): the queue's tests ask a small record of their own
(tests/queue_small_record.py) and not main's living one. Held here: the small record answers the record check in the living one's
form and finds what is planted in it; a round reads the same two days from its history as from main's; and a test of a round that
goes back to the living record is named."""
import ast
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


SR = _load("small_record_under_test", "tests/queue_small_record.py")
RC = _load("record_check_for_small_record", "scripts/queue/record_check.py")
PN = _load("peer_note_for_small_record", "scripts/queue/peer_note.py")
CARD = """# CLAIM CARD — a small arc, taken back

- card id: new
- seat code: fam2-v5-high-01
- touches: P-885
- effect: supports — P-885
- premises on main: B2, B3
- already on main?: none found
"""


def test_the_small_record_answers_as_a_record_and_finds_what_is_in_it():
    a = RC.check(SR.record(), CARD)
    assert a["topic"]["verdict"].startswith("VERDICT topic-sweep") and "of 4 arcs on main match" in a["topic"]["verdict"]
    assert {"B2", "B3", "P-885"} <= set(a["topic"]["matches"])
    assert a["retracted"]["premises"] == ["B2 is RETRACTED", "B3 is superseded by B4"]
    assert a["banked"]["settled_or_scheduled"] is True and a["deciding"] is True
    # the living record: the same keys all the way down
    b = RC.check(ROOT, CARD)
    form = lambda x: {k: form(v) for k, v in x.items()} if isinstance(x, dict) else type(x)
    assert form(a) == form(b) and b["topic"]["verdict"].startswith("VERDICT topic-sweep")


def test_a_round_reads_the_same_two_days_from_either_history():
    days = [f(SR.record()) for f in (PN.depends_required_from, RC.CF.rule4_required_from)]
    assert days == [day for _, day in SR.RULES]
    live = [f(ROOT) for f in (PN.depends_required_from, RC.CF.rule4_required_from)]
    assert all(l in (None, d) for l, d in zip(live, days)), live        # None in a clone without the history


def _rounds_on_the_living_record(text):
    """the lines of the calls of round_ that give no record_root, and so ask this checkout"""
    return [n.lineno for n in ast.walk(ast.parse(text)) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
            and n.func.attr == "round_" and not any(k.arg in ("record_root", None) for k in n.keywords)]


def test_no_test_of_a_round_asks_the_living_record():
    assert _rounds_on_the_living_record("a = IN.round_(q, root=r)\nb = IN.round_(q, root=r, record_root=r)\n") == [1]
    bad = {f.name: _rounds_on_the_living_record(f.read_text(encoding="utf-8")) for f in sorted((ROOT / "tests").glob("test_*.py"))}
    assert {k: v for k, v in bad.items() if v} == {}, "give the round record_root=SR.record() (tests/queue_small_record.py)"
