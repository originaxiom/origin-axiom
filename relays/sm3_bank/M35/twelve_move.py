"""With a sign on T as well: is the first-order direction a real motion? One block of two states (one of the three, one of the two), U(2), at a finite distance."""
import sys
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import expm
from words import lift, inv, l, PAR
CONTROL = "--control" in sys.argv                 # the same search with no sign on T: it has to fail
E = [np.array(m, complex) for m in ([[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
def word(w, M):
    r = np.eye(2, dtype=complex)
    for x in w: r = r @ (M[x] if x > 0 else M[-x].conj().T)
    return r
def kept(h, p): return all(np.prod([p[abs(x) - 1] for x in h[k]]) == p[k - 1] for k in (1, 2))
ok = True
for nm, bits, n in (("F F F", (1, 1, 1), 1), ("L L P", (0, 1), 2), ("L L P F F", (0, 1, 1, 1), 2)):
    h = lift(bits)
    for p in PAR:
        if not kept(h, p): continue
        base = {1: np.diag([1, p[0]]), 2: np.diag([1, p[1]]), 3: np.diag([1, 1 if CONTROL else -1])}
        def mats(v): return {k: expm(1j * sum(v[4 * k - 4 + i] * E[i] for i in range(4))) @ base[k] for k in (1, 2, 3)}
        for want in (0.05, 0.3):
            def f(v):
                M = mats(v)
                r = [M[3] @ M[k] @ M[3].conj().T - word(h[k], M) for k in (1, 2)] + [np.linalg.matrix_power(M[3], 2 * n) - E[0]]
                r = np.concatenate([x.ravel() for x in r])
                return np.concatenate([r.real, r.imag, [2 - np.trace(word(l, M)).real - want]])
            best = min((least_squares(f, np.random.default_rng(s).normal(0, .2, 12), xtol=1e-15, ftol=1e-15, gtol=1e-15) for s in range(12)), key=lambda s: s.cost)
            hit = np.abs(best.fun).max() < 1e-9; ok &= hit
            print(nm, "parity", p, "2 - trace of l =", want, "solved" if hit else "no solution near")
print("the directions are real motions:", bool(ok)); sys.exit(0 if ok else 1)
