"""Listening 35, post hoc 1 (see POSTHOC.md): the family (q (x) X, j (x) Y) on the -1 leaf of SU(4). Writes
posthoc1_run.json.
    python3 -B posthoc1.py"""
import json, pathlib
import numpy as np
import listen35 as L35

L = L35.L
HERE = pathlib.Path(__file__).resolve().parent
L.rng = np.random.default_rng(20261206)
N = 200
q = np.array([[1j, 0], [0, -1j]]); j = np.array([[0, 1], [-1, 0]], complex)
th = L.rng.uniform(0, 2 * np.pi, size=(N, 2))
dX = lambda t: np.stack([np.diag([np.exp(1j * a), np.exp(-1j * a)]) for a in t])
X, Y = dX(th[:, 0]), dX(th[:, 1])
A = np.stack([np.kron(q, x) for x in X]); B = np.stack([np.kron(j, y) for y in Y])
c = L.comm_trace(A, B)
ph1 = float(np.abs(c + 4).max())
A2, B2 = A @ A @ B, A @ B
X2, Y2 = X @ X @ Y, X @ Y
Ap = np.stack([np.kron(q, x) for x in X2]); Bp = np.stack([np.kron(j, y) for y in Y2])
tr = lambda M: np.trace(M, axis1=1, axis2=2)
ph2 = float(max(np.abs(tr(A2) - tr(Ap)).max(), np.abs(tr(B2) - tr(Bp)).max(), np.abs(tr(A2 @ B2) - tr(Ap @ Bp)).max()))
e, c0, drift = L.expo(A, B)
out = {"note": "Listening 35 post hoc 1; data-free", "seed": 20261206, "points": N, "PH1_max_abs_c_plus_4": ph1,
       "PH2_max_trace_difference": ph2, "PH3_mean_exponent": float(e.mean()), "PH3_min": float(e.min()),
       "PH3_max": float(e.max()), "max_c_drift": float(drift.max())}
print(out)
json.dump(out, open(HERE / "posthoc1_run.json", "w"), indent=1)
