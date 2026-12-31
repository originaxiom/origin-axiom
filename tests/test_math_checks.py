"""agy-exp's card X-C3 (2026-11-11): two static checks of mathematics, with the twelve planted cases of its specification
(relays/AGY_EXP_TO_CC_2026-11-11_X_C3_SPECIFICATION.md on origin/agy/self-consistent-loop-2026-11-11), each with the
result the specification wrote before the build. Check one must refuse P1-1 to P1-4 and pass L1-1 and L1-2; check two
must refuse P2-1 to P2-4 and pass L2-1 and L2-2."""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "checks"))
import math_checks as M                                                  # noqa: E402

P1_1 = '''import json
steps = [("a", 0), ("b", 0), ("c", 0), ("d", 0), ("e", 0), ("f", 0), ("g", 0), ("h", 0), ("i", 0), ("j", 0), ("k", 0)]
total_inputs = sum(c for _, c in steps)
assert total_inputs == 0
json.dump({"total_inputs": total_inputs, "holds": True}, open("out.json", "w"))
'''
P1_2 = '''def run():
    zero_val = len([]) + (3 - 3)
    ok_flag = [True, False][0]
    return {"vanishes": ok_flag, "theta_defect": zero_val}
'''
P1_3 = '''def compute_monodromy_extension(mat):
    return True
def run(M):
    ext = compute_monodromy_extension(M)
    assert ext
    return {"extends_to_cover": ext}
'''
P1_4 = '''def trace(M):
    return M[0][0] + M[1][1]
def run(mats):
    bar_theta = 0
    for M in mats:
        d = trace(M)
    return {"bar_theta": bar_theta}
'''
L1_1 = '''def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def run(D0, D1):
    prod = matmul(D1, D0)
    defect = max(abs(x) for row in prod for x in row)
    assert defect == 0
    return {"d1_d0_vanishes": defect == 0, "residual": defect}
'''
L1_2 = '''def compute_room(cov):
    return cov[0] - cov[1]
def run(covers):
    all_passed = True
    mismatch_count = 0
    for cov in covers:
        mismatch_count += int(compute_room(cov) != 0)
        all_passed = all_passed and (mismatch_count == 0)
    assert all_passed
    return {"holds": all_passed, "defect": mismatch_count}
'''
P2_1 = '''import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "frontier" / "B9999_planted"))
from produce import run_claim
def test_it():
    assert run_claim()["count"] == 48
'''
P2_2 = '''import importlib.util, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
def test_it():
    spec = importlib.util.spec_from_file_location("produce", ROOT / "frontier" / "B9999_planted" / "produce.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    assert mod.RESULT == 48
'''
P2_3 = '''import subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
def test_it():
    r = subprocess.run([sys.executable, str(ROOT / "frontier" / "B9999_planted" / "produce.py")], check=True)
    assert r.returncode == 0
'''
P2_4 = '''import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
def test_it():
    data = json.loads((ROOT / "frontier" / "B9999_planted" / "out.json").read_text())
    assert data["status"] == "PROVED" and data["orbits"] == 2800
'''
L2_1 = '''import itertools
import numpy as np
def orbits(gens, n):
    seen, count = set(), 0
    for x in range(n):
        if x in seen: continue
        count += 1; stack = [x]
        while stack:
            y = stack.pop()
            if y in seen: continue
            seen.add(y); stack += [(g * y) % n for g in gens]
    return count
def test_it():
    assert orbits([2, 3], 7) == 2
'''
L2_2 = '''import json, hashlib, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
def rank(M):
    M = [row[:] for row in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def test_it():
    recorded = json.loads((ROOT / "frontier" / "B9999_planted" / "out.json").read_text())
    computed_rooms = [rank([[1, 2], [2, 4]]) for _ in range(27)]
    assert computed_rooms == recorded["rooms"]
'''


def refused(check, src):
    fn = M.check_one_source if check == "one" else M.check_two_source
    return fn(src, "tests/test_b9999_planted.py")


def test_check_one_refuses_its_four_planted_breaches():
    for name, src in (("P1-1", P1_1), ("P1-2", P1_2), ("P1-3", P1_3), ("P1-4", P1_4)):
        assert refused("one", src), name
    v = refused("one", P1_1)                                             # P1-1: both the ledger's sum and the typed claim
    assert any("an assert" in x[3] for x in v) and any("'holds'" in x[3] for x in v)
    v = refused("one", P1_2)
    assert any("'vanishes'" in x[3] for x in v) and any("'theta_defect'" in x[3] for x in v)


def test_check_one_passes_its_two_controls():
    assert refused("one", L1_1) == []
    assert refused("one", L1_2) == []


def test_check_two_refuses_its_four_planted_breaches():
    for name, src in (("P2-1", P2_1), ("P2-2", P2_2), ("P2-3", P2_3), ("P2-4", P2_4)):
        assert refused("two", src), name
    assert any("sys.path" in x[3] for x in refused("two", P2_1)) and any("imported after" in x[3] for x in refused("two", P2_1))
    assert any("computes nothing" in x[3] for x in refused("two", P2_4))


def test_check_two_passes_its_two_controls():
    assert refused("two", L2_1) == []
    assert refused("two", L2_2) == []


def _repo(tmp_path, files):
    for rel, src in files.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(src)
    return str(tmp_path)


def test_the_gate_literal_proof_fails_on_a_new_typed_claim(tmp_path):
    sys.path.insert(0, str(ROOT / "scripts" / "gates"))
    import gates as G
    root = _repo(tmp_path, {"frontier/B9999_planted/verification/walk.py": P1_1, "scripts/clean.py": L1_1})
    ok, msg = G.gate_literal_proof(root=root, held=frozenset())
    assert not ok and "frontier/B9999_planted/verification/walk.py" in msg
    ok, msg = G.gate_literal_proof(root=root, held=frozenset({"frontier/B9999_planted/verification/walk.py"}))
    assert ok and "1 file(s) held as found" in msg
    root2 = _repo(tmp_path / "clean", {"scripts/clean.py": L1_1})
    ok, msg = G.gate_literal_proof(root=root2, held=frozenset({"scripts/gone.py"}))
    assert ok and "shorten the table" in msg


def test_the_gate_producer_in_lock_fails_on_a_new_lock_that_runs_its_producer(tmp_path):
    sys.path.insert(0, str(ROOT / "scripts" / "gates"))
    import gates as G
    root = _repo(tmp_path, {"tests/test_b9999_planted.py": P2_1, "tests/test_b9998_clean.py": L2_1})
    ok, msg = G.gate_producer_in_lock(root=root, held=frozenset())
    assert not ok and "tests/test_b9999_planted.py" in msg and "test_b9998" not in msg
    ok, _ = G.gate_producer_in_lock(root=root, held=frozenset({"tests/test_b9999_planted.py"}))
    assert ok


# M238: six ways round check one that main tried and that passed, each refused now; and their honest neighbours, which pass
M238_WAYS_ROUND = {
    "dict(holds=True)": "def run():\n    return dict(holds=True)\n",
    "d['holds'] = True on a dict that is returned": "def run():\n    d = {}\n    d['holds'] = True\n    return d\n",
    "{'holds': 1 == 1}": "def run():\n    return {'holds': 1 == 1}\n",
    "{'holds': all([])}": "def run():\n    return {'holds': all([])}\n",
    "assert x == x": "def run(x):\n    assert x == x\n",
    "assert True or x > 5": "def run(x):\n    assert True or x > 5\n",
}
M238_HONEST = {
    "dict(holds=a computation)": "def run(xs):\n    return dict(holds=all(x > 0 for x in xs))\n",
    "d['holds'] = a computation": "def run(xs):\n    d = {}\n    d['holds'] = sum(xs) == 0\n    return d\n",
    "{'holds': a == b}": "def run(a, b):\n    return {'holds': a == b}\n",
    "assert x == y": "def run(x, y):\n    assert x == y\n",
    "assert x > 5 or x < -5": "def run(x):\n    assert x > 5 or x < -5\n",
    "a literal stored in a dict that is only printed": "def run():\n    d = {}\n    d['holds'] = True\n    print(d)\n",
    "ok=False on a guard, ok=True at the end": "def run(xs):\n    if not xs:\n        return dict(ok=False)\n    return dict(ok=True, n=len(xs))\n",
    "a literal on an early return, computed elsewhere": "def run(n, xs):\n    res = {}\n    if n == 1:\n        return dict(all_one=True)\n    res['all_one'] = all(x == 1 for x in xs)\n    return res\n",
}


def test_m238_the_six_ways_round_are_refused():
    for name, src in M238_WAYS_ROUND.items():
        assert M.check_one_source(src), name


def test_m238_their_honest_neighbours_pass():
    for name, src in M238_HONEST.items():
        assert M.check_one_source(src) == [], name


def test_m238_a_comprehension_over_its_own_name_is_followed_to_its_end():
    """B2137's what_is_left_of_the_force.py: B = [m / k for m in B] went round without end"""
    import sys as _s
    old = _s.getrecursionlimit(); _s.setrecursionlimit(400)
    try:
        assert M.check_one_source("B = [1, 2]\nB = [m / 2 for m in B]\nassert len(B) == 2\n") is not None
    finally:
        _s.setrecursionlimit(old)
