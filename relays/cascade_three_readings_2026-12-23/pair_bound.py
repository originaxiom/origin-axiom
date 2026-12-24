#!/usr/bin/env python3
"""Added after pair.py's run: a bound for every dimension at once, and the search to dimension 6 that PLAN_3.md promised. python3 pair_bound.py
For a unit vector (a, b) of the pair put a' = T0 a, b' = T0 b. Then <H> = sum over U's three eigenspaces j of tr(C_j G_j), G_j the Gram matrix of the parts of (a, a', b, b')
there, and the total G is unchanged by the exchange X: a <-> a', b <-> b', with trace 2. So for every Hermitian Y with X Y X = -Y,
      <H>  <=  2 max_j lambda_max(C_j + Y),   in every representation of every dimension.
Any Y proves a bound; it is minimised here, and the printed value is recomputed from the Y found."""
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from pair import job
W3 = np.exp(2j * np.pi / 3); X = np.array([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]); B = []
for i in range(4):
    for j in range(i, 4):
        for v in ((1, 1j) if i != j else (1,)):
            M = np.zeros((4, 4), complex); M[i, j] += v; M = M + M.conj().T; M = M - X @ M @ X
            if np.abs(M).max() > 0 and np.linalg.matrix_rank(np.array([np.r_[b.real.ravel(), b.imag.ravel()] for b in B + [M]])) == len(B) + 1: B.append(M)
def C(u, g):
    out = []
    for j in range(3): c = np.exp(-1j * np.pi / 4 + 1j * np.pi / 6) * W3 ** j; M = np.zeros((4, 4), complex); M[0, 1] = M[3, 2] = c; M[0, 3] = u * g * c; M[1, 2] = g * c; out.append(M + M.conj().T)
    return out
def bound(u, g):
    Cs = C(u, g); ev = lambda y: np.concatenate([np.linalg.eigvalsh(c + sum(t * b for t, b in zip(y, B))) for c in Cs]); best = 1e9; rng = np.random.default_rng(1)
    for s in range(4):
        y = rng.normal(size=len(B)) * (s > 0)
        for t in (0.3, 0.1, 0.03, 0.01, 3e-3, 1e-3, 3e-4, 1e-4, 3e-5): f = lambda y: (lambda e: e.max() + t * np.log(np.exp((e - e.max()) / t).sum()))(ev(y)); y = minimize(f, y, method="BFGS", options={"maxiter": 400}).x
        best = min(best, 2 * ev(y).max())
    return best
if __name__ == "__main__":
    G = (0.25, 0.5, 1, 2, 4)
    with Pool(4) as p:
        r6 = p.map_async(job, [(1, 1, (5,), 1, 21), (1, 1, (6,), 1, 22)]); bs = p.starmap(bound, [(u, g) for u in (1, -1) for g in G]); r6 = r6.get()
    for (u, g), b in zip([(u, g) for u in (1, -1) for g in G], bs): print("P^2 = %+d, g = %.2f: no sector of any dimension above %.6f; %s" % (u, g, b, "the pair (eta, its conjugate) has %.6f, gap %.1e" % (2 * np.cos(np.pi / 12) + 2 * g, b - 2 * np.cos(np.pi / 12) - 2 * g) if u == 1 else "2 sqrt(1 + g^2) = %.6f, 2 cos 15 = %.6f" % (2 * np.hypot(1, g), 2 * np.cos(np.pi / 12))))
    print("search at P^2 = +1, g = 1, members of dimension 5 and 6: %s" % {n: round(float(v), 5) for r in r6 for n, v in r[2].items()})
