"""P-806 (the advisor seat's audit of 2026-11-11; built 2026-12-26, main's M177): the block of an overdue review is not switched off by a variable in the shell,
and not by a sentence that holds the words of an anchor."""
import importlib.util
import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("gates_for_the_block", ROOT / "scripts/gates/gates.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
A, B, C = "a" * 9, "b" * 9, "c" * 9
PAGE = "# Reviews\n\n## Review 7 (entered 2026-01-01; B7)\n\ntext\n\n**anchor-commit: `%s`**\n\n## Review 8 (entered 2026-02-01; B8)\n\ntext\n\n**anchor-commit: `%s`**\n" % (A, B)


def shas(text):
    return [s for s, _ in G.review_anchors(text)]


@pytest.mark.parametrize("more", [
    "\nThe next will stand at anchor-commit: `%s` or later.\n" % C,                          # a sentence
    "\n**anchor-commit: `%s`**\n" % C,                                                       # a second anchor in a review that has one
    "\n## Review 9 (opened 2026-03-01)\n\n**anchor-commit: `%s`**\n" % C,                    # a review that is open has none
])
def test_what_is_no_anchor(more):
    assert shas(PAGE + more) == [A, B]


def test_what_is_an_anchor():
    assert shas(PAGE + "\n## Review 9 (entered 2026-03-01; B9)\n\nanchor-commit: %s\n" % C) == [A, B, C]
    assert shas("## Review 32 — 2026-07-29 (a review; anchor-commit: `%s`)\n\ntext\n" % A) == [A]          # five of the summer have it in the heading
    assert shas("") == []


def test_the_record_has_the_anchor_it_had():
    import re
    t = (ROOT / "docs/progress/REVIEWS.md").read_text(encoding="utf-8")
    assert shas(t)[-1] == re.findall(r"^\*\*anchor-commit: `([0-9a-f]+)`\*\*$", t, re.M)[-1]


@pytest.mark.parametrize("var, call", [
    ("OA_REVIEW_MERGES", "import gates as g; ok, said = g.gate_review_fires(); ok2, said2 = g.gate_review_opened(); print(said, said2); sys.exit(0 if ok or ok2 else 1)"),
    ("OA_HARVEST_PIN_OVERRIDE", "import gates as g; ok, said = g.gate_harvest_debt(); print(said); sys.exit(0 if ok else 1)"),
    ("OA_POINT_REGISTER", "import gates as g; ok, said = g.gate_point_debt(); print(said); sys.exit(0 if ok else 1)")])
def test_a_variable_in_the_shell_stands_in_for_nothing(var, call):
    env = {k: v for k, v in os.environ.items() if k != "PYTEST_CURRENT_TEST"}
    value = {"OA_REVIEW_MERGES": "1", "OA_HARVEST_PIN_OVERRIDE": "agy=abc", "OA_POINT_REGISTER": str(ROOT / "docs/POINT_REGISTER.md")}[var]
    run = lambda e: subprocess.run([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, 'scripts/gates'); " + call], cwd=ROOT, env=e, capture_output=True, text=True, timeout=300)
    r = run({**env, var: value})
    assert r.returncode == 1 and "%s is set outside a test" % var in r.stdout, r.stdout + r.stderr


def test_a_test_may_still_use_it(monkeypatch):
    monkeypatch.setenv("OA_REVIEW_MERGES", "7")
    assert G.stand_in("OA_REVIEW_MERGES") == ("7", None)
    monkeypatch.delenv("PYTEST_CURRENT_TEST")
    assert G.stand_in("OA_REVIEW_MERGES")[0] is None and "outside a test" in G.stand_in("OA_REVIEW_MERGES")[1]
