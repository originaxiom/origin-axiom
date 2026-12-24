"""B2053's checks: the copies are the ones hashed; the four shares and the parity rule on every closed run up to size 9, computed afresh, a planted
wrong share refused; the positive lift on the run where the builder's script tests only the first; the wave equation by its output."""
import hashlib
import importlib.util
import pathlib
import re

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load(path, name):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


cp = load(HERE / "common_point.py", "b2053_common_point")


def test_the_copies_are_the_ones_hashed():
    for line in (HERE / "builder_m150" / "SHA256SUMS").read_text().splitlines():
        h, name = line.split(); assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == h, name
    assert hashlib.sha256((HERE / "sealed" / "COMMON_POINT_ANSWER.md").read_bytes()).hexdigest() == "ea45a92547ab0536cde554fa2db94f525698b8de26a07d73620972a6d78bfa17"


def share(U, n=2520):
    y = np.exp(2j * np.pi * (np.arange(n) + 0.5) / n)[:, None] * np.linalg.eigvals(U)[None]
    return float((np.abs(np.sign(y.imag).sum(1)) == 2).mean())


def test_the_shares_and_the_parity_rule():
    want = {2.0: 1.0, 1.4142: 0.5, 1.0: 1 / 3, 0.0: 0.0}; seen = set()
    for n in range(1, 10):
        for m in {min(c[i:] + c[:i] for i in range(k)) for k in range(1, n + 1, 2) for c in cp.compositions(n, k)}:
            U = cp.lift("".join("L" * x + "P" for x in m)); tr = min(want, key=lambda v: abs(v - abs(np.trace(U)))); s = share(U)
            assert abs(abs(np.trace(U)) - tr) < 1e-3 and abs(s - want[tr]) < 2e-3
            assert (tr == 1.4142 or tr == 0.0) if n % 2 == 0 else tr != 1.4142                  # even sizes: quarter and half turns only; odd: no quarter turn
            seen.add(tr)
            if tr == 1.0: assert abs(s - 0.5) > 0.1                                             # a planted wrong share
    assert seen == set(want)


def test_a_positive_lift_is_kept_where_the_builders_script_says_fails():
    b = load(HERE / "builder_m150" / "closed_runs_check.py", "b2053_builder_m150")
    word, hom, o = b.look("LPLLPLP"); v = np.array(o["traces"]) * np.array(o["kept"][0])        # undo the first kept choice
    assert len(o["kept"]) == 2 and sum(bool(((v * np.array(k)).real > 0).all()) for k in o["kept"]) == 1
    assert abs(o["trace l"] + 2) < 1e-7 and abs(o["trace TT"] - 2) < 1e-7


def test_the_outputs():
    t = (HERE / "solve_all_out.txt").read_text()
    assert "rule and solver alike at 96 of 96 turns; 6 runs solved of 6" in t
    assert all(float(x) <= 1e-5 for x in re.findall(r"least angle inside <= ([0-9][0-9.e+-]*)", t)) and all(float(x) >= 0.59 for x in re.findall(r"outside >= ([0-9][0-9.]*)", t))
    assert "all up to size 14: 767 of 1292" in (HERE / "common_point_out.txt").read_text()
    assert "all 42 members up to size 8: 40 ok" in (HERE / "members_out.txt").read_text()
