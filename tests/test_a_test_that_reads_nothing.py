"""P-820, 2026-12-27: a test that reads nothing from outside itself and works nothing out; a clause that is always true; a phrase over a line break; and a table of what
is held by name, which grows only by a recorded act."""
import ast
import importlib.util
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "checks"))
import check_test_vacuity as v
import retraction_sweep as rs


def _gates():
    s = importlib.util.spec_from_file_location("gates_for_p820", ROOT / "scripts" / "gates" / "gates.py"); g = importlib.util.module_from_spec(s); s.loader.exec_module(g); return g


def _kind(body, top=""):
    tree = ast.parse(top + "\ndef test_x():\n" + "\n".join("    " + l for l in body.split("\n")) + "\n"); return v.reads_nothing(tree.body[-1], v.pure_imports(tree))


@pytest.mark.parametrize("body", ["assert len([1, 2]) == 2", "if False:\n    assert 1 == 2", "x, y = 3, 3\nassert x == y", "x = 3\nx = 3\nassert x == 3", "a, b = 0.98, 0.98\nassert abs(a - b) < 1e-9",
                                  "with pytest.raises(ZeroDivisionError):\n    1 / 0", "N, c = 2, 1\nassert N - c == 1", "d = {'a': 1}\nassert isinstance(d['a'], int)"])
def test_a_test_that_had_its_answer_when_it_was_written(body):
    assert _kind(body) == "straight"


@pytest.mark.parametrize("body", ["for n in range(2, 50):\n    assert (n * n - n) % 2 == 0", "assert all(k * k >= 0 for k in range(-9, 9))", "f = lambda x: x * x\nassert f(3) == 9", "import math\nassert abs(math.cos(math.pi) + 1) < 1e-12",
                                  "a, b, c = 3, 5, 7\nassert (a * b - c) * (a + b) + c * c - a * b * c == 8"])
def test_honest_work_in_a_test_is_let_be(body):
    assert _kind(body) == "works out"


@pytest.mark.parametrize("body", ["assert len(ROWS) == 7", "assert open('x').read()", "import json\nassert json.loads('1') == 1", "snappy = pytest.importorskip('snappy')\nassert snappy.Manifold('m004').num_cusps() == 1"])
def test_what_reads_something_is_no_such_test(body):
    assert _kind(body) is None


def test_a_function_of_the_file_is_something_read():
    assert _kind("assert f(2) == 4", "def f(x): return x + 2") is None and _kind("assert F(1, 2) + F(1, 2) == 1", "from fractions import Fraction as F") == "works out"


def test_a_clause_that_is_true_whatever_was_found():
    sure = lambda s: v.always_true(ast.parse(s, mode="eval").body)
    assert all(map(sure, ("len(xs) >= 0", "abs(d) >= 0", "len(xs) > -1", "'seen'", "x == 1 or True")))
    assert not any(map(sure, ("len(xs) >= 1", "len(xs) > 0", "abs(d) < 1e-9", "xs", "x == 1 and True", "''")))


def test_a_phrase_is_read_over_a_line_break_and_an_honest_mention_is_let_be():
    import re
    live = [("the lamp is always green", re.compile("the lamp is always green", re.I))]; read = lambda t: rs.over_a_line_break(t.split("\n"), live)
    assert read("# x\n\nWe find that the lamp is\nalways green, as before.") == [(3, "the lamp is always green")]
    assert read("> We find that the lamp\n> is always\n> green.") == [(1, "the lamp is always green")] and read("x = 1\n# the lamp is always\n# green") == [(2, "the lamp is always green")]
    for t in ("It was formerly said that the lamp is\nalways green.", "The lamp is\nalways green.\nThat was wrong, and it is withdrawn.", "We lit the lamp is\n\nalways green was the paint.", "| the lamp is |\n| always green |",
              "- the lamp is\n- always green", "The lamp is always green."): assert read(t) == [], t


def test_a_table_of_what_is_held_grows_only_by_a_recorded_act(tmp_path):
    g = _gates(); run = lambda *a: subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], capture_output=True, text=True, check=True).stdout.strip()
    p = tmp_path / "t.py"; save = lambda s, m: (p.write_text(s), run("add", "-A"), run("commit", "-qm", m), run("rev-parse", "HEAD"))[-1]
    run("init", "-q"); first = save("X = 1\nHELD = frozenset(('a', 'b'))\n", "one"); T = {"HELD": "t.py"}; ask = lambda **n: g.held_tables_growth(first, tmp_path, T, n)[0]
    assert ask() is None; save("HELD = frozenset(('a',))\n", "shorter"); assert ask() is None
    save("HELD = frozenset(('a', 'c'))\n", "longer"); assert "1 name(s) entered HELD with no record: c" in ask() and ask(HELD={"c": ""}) and ask(HELD={"c": "2026-12-27 -- why"}) is None
    save("HELD = frozenset(('a',)) | {'c'}\n", "hidden"); assert "cannot be read" in ask()
    save("HELD = {'a': 1}\nNEW = {('k', 'l'): 'why'}\n", "a new table"); T["NEW"] = "t.py"; assert ask() is None; p.write_text("HELD = {'a': 1}\nNEW = {('k', 'l'): 'why', ('m', 'n'): 'x'}\n"); assert "m :: n" in ask()


def test_the_tables_of_this_record():
    g = _gates(); why, note = g.held_tables_growth(); assert why is None, why
    r = v.read_locks(); assert set(r["READS-NOTHING"]) <= g.READS_NOTHING_AS_FOUND and len(r["WORKS-OUT"]) > 100
