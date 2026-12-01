"""B618 lock: the conductor-unification third-object prediction.

CHANGED 2026-12-01 (main's M103 point 2): the whole scan, kappa = 4 to 45, runs in the slow lane (OA_SLOW=1); it took more
than 15 minutes in one subprocess on main's machine (2 min 33 s on the builder's), which every landing paid. Always on in
its place: the script's own definitions (everything above its first top-level print, read from the script and not
copied), run on kappa = 4 to 21, which hold the first two sqrt(21)-bearing levels and none other. The test as it stood is
test_b618_conductor_prediction, unchanged but for its marker.
"""
import ast
import os
import subprocess
import sys
from fractions import Fraction

import pytest

_SCRIPT = os.path.join(os.path.dirname(__file__), "..", "frontier",
                       "B618_conductor_test", "conductor_test.py")


def _definitions():
    """the script's namespace up to its first top-level print: its imports, the B238 module and its two functions"""
    with open(_SCRIPT, encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), _SCRIPT)
    body = []
    for node in tree.body:
        if (isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)
                and getattr(node.value.func, "id", None) == "print"):
            break
        body.append(node)
    ns = {"__file__": os.path.abspath(_SCRIPT), "__name__": "b618_definitions"}
    exec(compile(ast.Module(body=body, type_ignores=[]), _SCRIPT, "exec"), ns)
    return ns


def test_b618_low_levels():
    ns = _definitions()
    assert {"odd_trace", "fit_sqrt"} <= set(ns)
    bearing, fits = [], {}
    for kap in range(4, 22):
        tr = ns["odd_trace"](kap - 3, "RRRL")
        for part, val in (("Re", tr.real), ("Im", tr.imag)):
            if abs(val) < 1e-9:
                continue
            f = ns["fit_sqrt"](val, 21)
            if f and f[1] != 0:
                bearing.append(kap)
                fits[(kap, part)] = f
    assert sorted(set(bearing)) == [14, 21]
    assert fits[(14, "Re")] == (Fraction(-1, 4), Fraction(-1, 4))
    assert fits[(21, "Re")] == (Fraction(1, 4), Fraction(-1, 4))
    # the control: a value with sqrt(3), not sqrt(21), is not read as sqrt(21)-bearing
    f = ns["fit_sqrt"](-1.7320508075688772, 21)
    assert not (f and f[1] != 0)


@pytest.mark.skipif(os.environ.get("OA_SLOW") != "1",
                    reason="the whole scan, kappa = 4 to 45: over 15 minutes on main's machine; under OA_SLOW=1")
def test_b618_conductor_prediction():
    r = subprocess.run([sys.executable, _SCRIPT], capture_output=True,
                       text=True, timeout=3600)
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
    out = r.stdout
    assert "sqrt(21)-bearing levels: [14, 21, 35, 42]" in out
    assert "PREDICTION VERDICT (content at d|21 levels only, d>1): PASS" in out
