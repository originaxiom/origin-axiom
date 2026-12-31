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


def test_m242_what_is_kept_and_what_is_read_at_once_find_the_same(tmp_path, monkeypatch):
    """main's M242: check one took nearly two minutes. A file's findings are kept under its bytes, this program and
    the Python, and the files that must be read are read by several processes at once. Neither may change what is
    found: here one process with nothing kept, several with nothing kept, and then what was kept, all agree; and a file
    that changes is read again."""
    monkeypatch.setattr(M, "CACHE", str(tmp_path / "keep.json"))
    files = []
    for i in range(130):                                   # more than the hundred at which the work is split
        f = tmp_path / ("f%03d.py" % i)
        f.write_text(P1_1 if i % 3 == 0 else (P1_2 if i % 3 == 1 else L1_1))
        files.append(str(f))
    monkeypatch.setenv("MATH_CHECKS_NO_CACHE", "1")
    alone = sorted(M.scan("one", files, root=str(tmp_path), workers=1))
    monkeypatch.delenv("MATH_CHECKS_NO_CACHE")
    split = sorted(M.scan("one", files, root=str(tmp_path), workers=2))
    kept = sorted(M.scan("one", files, root=str(tmp_path), workers=2))
    assert alone == split == kept and len({v[0] for v in alone}) == 87      # P1_1 and P1_2 are found, L1_1 is not
    assert (tmp_path / "keep.json").exists()
    (tmp_path / "f002.py").write_text(P1_1)                                   # an honest file becomes a planted one
    again = M.scan("one", files, root=str(tmp_path), workers=1)
    assert "f002.py" in {v[0] for v in again} and len({v[0] for v in again}) == 88


def test_a_caller_without_a_main_guard_can_split_the_work(tmp_path):
    """main, 2026-12-31: with a pool of processes a plain script that calls scan() broke on macOS, where a new process
    starts the caller's script again. Here such a script is run, on more files than the hundred at which the work is split."""
    import os, subprocess, sys
    for i in range(130):
        (tmp_path / ("f%03d.py" % i)).write_text(P1_1 if i % 3 == 0 else L1_1)
    caller = tmp_path / "caller.txt"
    caller.write_text("import sys, glob\nsys.path.insert(0, %r)\nimport math_checks as M\nv = M.scan('one', sorted(glob.glob(%r)), root=%r, workers=3)\nprint(len({a[0] for a in v}))\n"
                      % (os.path.dirname(os.path.abspath(M.__file__)), str(tmp_path / "f*.py"), str(tmp_path)))
    o = subprocess.run([sys.executable, "-B", str(caller)], capture_output=True, text=True, timeout=120, env=dict(os.environ, MATH_CHECKS_NO_CACHE="1"))
    assert o.returncode == 0 and o.stdout.strip() == "44", o.stderr[-400:]


# Review 105, R105-3: seven ways round the checks of mathematics, each tried by a reader of the code; each refused now
R105_WAYS_ROUND = {
    "a returned dict that was assigned first": ("one", "def run():\n    d = {'holds': True}\n    return d\n"),
    "/ of literals": ("one", "def run():\n    return {'defect': 4 / 2 - 2}\n"),
    "// % and ** of literals": ("one", "def run():\n    return {'defect': 7 // 2 - 3 + 9 % 3 + 2 ** 3 - 8}\n"),
    "a literal handed to any call": ("one", "def run():\n    holds = True\n    print(holds)\n    return {'holds': holds}\n"),
    "another dict with the same key": ("one", "def run(x):\n    other = {'holds': x > 0}\n    return {'holds': True}\n"),
    "a path made inside the test": ("two", "import subprocess, sys, pathlib\ndef test_it():\n"
                                           "    p = pathlib.Path(__file__).parents[1] / 'frontier' / 'B9999_planted' / 'produce.py'\n"
                                           "    subprocess.run([sys.executable, str(p)], check=True)\n"),
    "from subprocess import run": ("two", "import sys\nfrom subprocess import run\ndef test_it():\n"
                                          "    run([sys.executable, 'frontier/B9999_planted/produce.py'], check=True)\n"),
    "a file that does not parse, one": ("one", "def run(:\n    return {'holds': True}\n"),
    "a file that does not parse, two": ("two", "def test_it(:\n    pass\n"),
}
R105_HONEST = {
    "a returned dict whose claim is computed": ("one", "def run(x):\n    d = {'holds': x > 0}\n    return d\n"),
    "a division that is computed": ("one", "def run(a, b):\n    return {'defect': a / b - 2}\n"),
    "a list handed to a call that fills it": ("one", "def fill(xs):\n    xs.append(1)\ndef run():\n    xs = []\n    fill(xs)\n    return {'holds': len(xs) == 1}\n"),
    "ok on a guard and at the end, both returned": ("one", "def run(xs):\n    if not xs:\n        return dict(ok=False)\n    return dict(ok=True)\n"),
    "a test that runs nothing of frontier/": ("two", "import subprocess, sys\ndef test_it():\n    subprocess.run([sys.executable, '-c', 'print(1)'], check=True)\n    assert 2 * 3 == 6\n"),
}


def test_r105_3_the_seven_ways_round_are_refused():
    for name, (which, src) in R105_WAYS_ROUND.items():
        fn = M.check_one_source if which == "one" else M.check_two_source
        assert fn(src), name


def test_r105_3_their_honest_neighbours_pass():
    for name, (which, src) in R105_HONEST.items():
        fn = M.check_one_source if which == "one" else M.check_two_source
        assert fn(src) == [], (name, fn(src))
