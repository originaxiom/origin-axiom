"""A gate has a helper that finds the fault, and then it has to say so itself. Sixteen of the 67 controls asked the helper alone: with their gate made unable to fail they passed all the same
(P-808, found 2026-11-11; counted again 2026-12-27 by scripts/checks/controls_notice.py, the same number). `carries` plants the helper's finding and asks the gate."""
import importlib.util
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORD = "PLANTED_BY_ITS_CONTROL"
FAILED = subprocess.CompletedProcess([], 1, stdout=WORD, stderr="")


def carries(gate, helper, finding, module=None):
    """with `helper` (a name in the gates, or in the checker `module`) giving back `finding`, the gate `gate` fails, and its sentence holds what was found"""
    s = importlib.util.spec_from_file_location("gates_asked_by_a_control", ROOT / "scripts" / "gates" / "gates.py"); g = importlib.util.module_from_spec(s); s.loader.exec_module(g)
    path = str(ROOT / "scripts" / "checks"); sys.path.insert(0, path)
    try:
        where = subprocess if module == "subprocess" else importlib.import_module(module) if module else g
        was = getattr(where, helper); setattr(where, helper, lambda *a, **k: finding)
        try: ok, said = g.GATES[gate]()
        finally: setattr(where, helper, was)
    finally: sys.path.remove(path)
    assert ok is False, "the gate %s was given a fault by its own helper and passed: %s" % (gate, said)
    assert WORD in str(said), "the gate %s fails and does not say what was found: %s" % (gate, said)
