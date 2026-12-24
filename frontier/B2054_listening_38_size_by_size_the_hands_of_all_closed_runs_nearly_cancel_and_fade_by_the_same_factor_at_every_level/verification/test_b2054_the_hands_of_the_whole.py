"""B2054's checks: the closed form against a fresh count of all runs, a planted wrong form refused; the trace identity of section 2 run by run;
the two parts conjugate; W* W in {0, 3} and, without the doublet, {1, 4}; the long runs by output."""
import importlib.util
import itertools
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def load(name):
    """each script by its own path; the scripts import one another by name"""
    mods = {}
    for n in ("common_point", "spin_unfolding", "stretch"):
        s = importlib.util.spec_from_file_location(n, HERE / (n + ".py")); m = importlib.util.module_from_spec(s)
        old = sys.modules.get(n); sys.modules[n] = m; s.loader.exec_module(m); mods[n] = (m, old)
    for n, (m, old) in mods.items():
        if old is None: sys.modules.pop(n, None)
        else: sys.modules[n] = old
    return mods[name][0]


su, st = load("spin_unfolding"), load("stretch")
R2 = np.sqrt(2)


def closed(n, a=5 + 3 * R2):
    return -(a / 6 * ((R2 + 1j) ** n).imag + (5 - 3 * R2) / 6 * ((-R2 + 1j) ** n).imag + (1j ** n).imag / 3)


def test_the_closed_form_and_a_planted_fault():
    for n in range(1, 11):
        count = 0
        for w in itertools.product((su.uL, su.uR), repeat=n):
            t = np.trace(np.linalg.multi_dot(w + (su.uP,)) if n > 0 else su.uP).real; count += 0 if abs(t) < 1e-9 else (1 if t > 0 else -1)
        assert abs(count - closed(n)) < 1e-6
        if n > 1: assert abs(count - closed(n, 5 + 2 * R2)) > 1e-3 or ((R2 + 1j) ** n).imag == 0


def test_the_sum_over_runs_is_the_trace_with_the_swap():
    N, t0 = 5, (3, 3, 3); Pi, n = st.orbit_moves(N, t0); idx = su.orbit(t0, N); Q = np.zeros((n, n)); Q[np.arange(n), [idx[su.st["P"](t, N)] for t in idx]] = 1
    W = np.kron(Pi["L"], su.uL) + np.kron(Pi["R"], su.uR); P = np.kron(Q, su.uP)
    assert np.abs(W @ P - P @ W).max() < 1e-12 and np.abs(P @ P + np.eye(2 * n)).max() < 1e-12
    for k in range(1, 6):
        s = 0
        for w in itertools.product("LR", repeat=k):
            A, u = np.eye(n), np.eye(2)
            for g in w: A, u = A @ Pi[g], u @ {"L": su.uL, "R": su.uR}[g]
            s += np.trace(A @ Q) * np.trace(u @ su.uP)
        assert abs(s - np.trace(np.linalg.matrix_power(W, k) @ P)) < 1e-8
    part = lambda sg: np.linalg.eigvals(((np.eye(2 * n) - sg * 1j * P) / 2) @ W)
    a, b = part(1), part(-1); assert max(np.abs(b - z.conjugate()).min() for z in a) < 1e-6


def test_the_stretch():
    for N, t0 in ((7, (3, 3, 3)), (9, (3, 3, 3)), (8, (1, 2, 3))):
        n, cube, near, r, rad, even = st.check(N, t0); assert cube < 1e-12 and near < 1e-12 and even < 1e-12 and abs(rad - np.sqrt(3)) < 1e-9 and 0 < r < 2 * n


def test_the_outputs():
    t = (HERE / "spin_unfolding_out.txt").read_text().splitlines(); assert len(t) == 14
    assert all(abs(float(l.split("|/2 = ")[1].split(",")[0]) - np.sqrt(3) / 2) < 2e-6 for l in t)
    assert "N(n), n = 1..20: [-2, -4, -8, -8, -2, 20, 72, 112, 158, 44, -328" in (HERE / "sum_of_hands_out.txt").read_text()
