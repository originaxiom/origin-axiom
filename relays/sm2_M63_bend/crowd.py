#!/usr/bin/env python3
"""M63: the rule with a meeting that counts K, on the surface with one handle and one hole. numpy, scipy, gcc. python3 crowd.py
size_i = K sum_j cross(i, j) e^(-size_j). Rings from my M60 (rings, rep: all up to a trace on a given even shape, those round the hole among them), crossings by cross.c."""
import ctypes, os, subprocess, sys, tempfile, numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.sparse.linalg import eigsh
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "sm2_M60_size"))
from bend import rings, rep, cross
so = os.path.join(tempfile.mkdtemp(), "cross.so"); subprocess.run(["gcc", "-O2", "-shared", "-fPIC", "-o", so, os.path.join(here, "cross.c")], check=True); lib = ctypes.CDLL(so)
def crossings(R):
    off = np.cumsum([0] + [len(w) for w in R[:-1]]).astype(np.int32); ln = np.array([len(w) for w in R], np.int32); W = np.array(["abAB".index(c) for w in R for c in w], np.int8); N = len(R); C = np.empty((N, N), np.float32); P = lambda a: a.ctypes.data_as(ctypes.c_void_p); st = max(1, N // 64)
    def f(i): lib.row(P(W), P(off), P(ln), N, i, min(N, i + st), P(C[i:]))
    with ThreadPoolExecutor(4) as p: list(p.map(f, range(0, N, st)))
    return C.astype(np.float64)
SHAPES = {"three equal": (3., 3., 3.), "two equal": (8 ** .5, 8 ** .5, 4.)}
def lengths(R, x, y, z):
    A, B = rep(x, y, z); g = {"a": A, "b": B, "A": np.linalg.inv(A), "B": np.linalg.inv(B)}; out = []
    for w in R:
        P = np.eye(2)
        for c in w: P = P @ g[c]
        out.append(2 * np.arccosh(max(1., abs(np.trace(P)) / 2)))
    return np.array(out)
def settle(C, K, S, d=.15, steps=4000, tol=1e-12, watch=None):
    for t in range(steps):
        T = K * C @ np.exp(-S); e = abs(T - S).max()
        if watch is not None and t in watch: watch[t] = S.copy()
        S = (1 - d) * S + d * T
        if e < tol: break
    return S, e, t
def energy(C, K, S): n = np.exp(-S); return (n * (-S - 1)).sum() + K / 2 * n @ C @ n
def scale(C, K, l):                                         # the start: s times the lengths, s so that the shortest agrees
    a, b = .2, 12.; i = int(np.argmin(np.where(l > .1, l, 99)))
    for _ in range(60): s = (a + b) / 2; a, b = (s, b) if K * C[i] @ np.exp(-s * l) > s * l[i] else (a, s)
    return s
def back(C, K, S, k=5): r = np.exp(-S / 2); return -eigsh(-(-(K * (r[:, None] * C) * r)), k=k, which="SA", return_eigenvectors=False)[::-1]
if __name__ == "__main__":
    for shape, tr in SHAPES.items():
        for cut in (60, 160):
            A, B = rep(*tr); R = sorted(rings(A, B, cut, 12 * cut), key=lambda w: (len(w), w)); C = crossings(R); assert np.array_equal(C, C.T); l = lengths(R, *tr); ix = {w: R.index(w.upper()) for w in ("a", "b")}; ab = next(i for i, w in enumerate(R) if len(w) == 2 and C[i, ix["a"]] == 1 and C[i, ix["b"]] == 1 and (tr[2] != 3 or abs(l[i] - l[0]) < 1e-9)); three = [ix["a"], ix["b"], ab]
            if cut == 60: assert all(C[i, j] == cross(R[i], R[j]) for i in range(0, len(R), 9) for j in range(0, len(R), 7))
            print("\n%s, %d rings (trace to %d)" % (shape, len(R), cut), flush=True)
            for K in (.3, 1., 3., 10., 100.):
                s = scale(C, K, l); S, e, t = settle(C, K, s * l, steps=1500 if cut == 60 else 500); q = S / l; q = q[l < 6]; bk = back(C, K, S)
                rng = np.random.default_rng(3); bump = np.zeros(len(R)); x, y, z = tr; e_ = .01; z2 = lambda x, y: (x * y - np.sqrt(x * x * y * y - 4 * (x * x + y * y))) / 2 if z < x * y / 2 + 1e-9 else (x * y + np.sqrt(x * x * y * y - 4 * (x * x + y * y))) / 2
                l2 = lengths(R, x * (1 - e_), y * (1 + e_ / 3), z2(x * (1 - e_), y * (1 + e_ / 3))) if (x * (1 - e_)) ** 2 * (y * (1 + e_ / 3)) ** 2 >= 4 * ((x * (1 - e_)) ** 2 + (y * (1 + e_ / 3)) ** 2) else None
                S0 = S * (l2 / np.where(l > .1, l, 1)) if l2 is not None else S * (1 + .01 * rng.normal(size=len(R)))
                S1, e1, t1 = settle(C, K, S0, steps=6000 if cut == 60 else 1500)
                print("  K = %-5g start %.3f x length; symmetric set agrees to %.0e, sizes of three %s, size over length %.3f to %.3f; comes back: %s | a little beside -> three %s, smallest size %.4f, E %+.4f against %+.4f" % (K, s, e, S[three].round(4).tolist(), q.min(), q.max(), bk.round(4).tolist(), S1[three].round(4).tolist(), S1[S1 > 1e-12].min(), energy(C, K, S1), energy(C, K, S)), flush=True)
