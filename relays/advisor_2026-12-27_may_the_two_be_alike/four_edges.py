#!/usr/bin/env python3
"""The four sides of B2124 as four ways to hold a drum. The half triangle 0 <= x <= 1/2, x^2 + y^2 >= 1 has three edges: x = 0, where the two records stand at right angles, and
x = 1/2 and the arc, where the two shortest of the lattice are equally long. An edge is free, or the wave is nought on it.

Expected, written before the run: with e the sign of an exchange and s that of an add, the wave is nought where the two are alike if e = -1, and nought at right angles if e s = -1.
So the lowest tones have to be (B2124, section 1): right angles alone held: 3.70 6.62 8.52; alike alone held: 5.88 8.04 9.86; both held: 9.53 12.17 14.36.
And both free: the constant wave, and an opening through which waves run off, so no list. Control: a wrong pairing, x = 0 with the arc held and x = 1/2 free, is on no list.

Finite elements on a grid that follows the arc, two sizes and the usual step to the limit; numpy and scipy. No history is counted."""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

TOP = 9.0


def tones(nx, nt, zero_left, zero_right, zero_arc, many=4):
    xs = np.linspace(0, 0.5, nx + 1); ts = np.linspace(0, 1, nt + 1)
    low = lambda x: np.sqrt(1 - x * x)
    y = lambda x, t: low(x) * (TOP / low(x)) ** t                      # even steps in log y
    node = lambda i, j: i * (nt + 1) + j; g = np.array([-1, 1]) / np.sqrt(3); I, J, K, M = [], [], [], []
    X = np.array([[x] * (nt + 1) for x in xs]); Y = np.array([[y(x, t) for t in ts] for x in xs])
    for i in range(nx):
        for j in range(nt):
            n = [node(i, j), node(i + 1, j), node(i + 1, j + 1), node(i, j + 1)]
            px = np.array([X[i, j], X[i + 1, j], X[i + 1, j + 1], X[i, j + 1]]); py = np.array([Y[i, j], Y[i + 1, j], Y[i + 1, j + 1], Y[i, j + 1]]); k = np.zeros((4, 4)); m = np.zeros((4, 4))
            for a in g:
                for b in g:
                    N = np.array([(1 - a) * (1 - b), (1 + a) * (1 - b), (1 + a) * (1 + b), (1 - a) * (1 + b)]) / 4
                    da = np.array([-(1 - b), 1 - b, 1 + b, -(1 + b)]) / 4; db = np.array([-(1 - a), -(1 + a), 1 + a, 1 - a]) / 4
                    j11, j12, j21, j22 = da @ px, da @ py, db @ px, db @ py; det = j11 * j22 - j12 * j21
                    gx, gy = (j22 * da - j12 * db) / det, (j11 * db - j21 * da) / det
                    k += (np.outer(gx, gx) + np.outer(gy, gy)) * det; m += np.outer(N, N) * det / (N @ py) ** 2
            for p in range(4):
                for q in range(4): I.append(n[p]); J.append(n[q]); K.append(k[p, q]); M.append(m[p, q])
    size = (nx + 1) * (nt + 1); K = sp.csr_matrix((K, (I, J)), (size, size)); M = sp.csr_matrix((M, (I, J)), (size, size))
    held = {node(i, nt) for i in range(nx + 1)}
    if zero_left: held |= {node(0, j) for j in range(nt + 1)}
    if zero_right: held |= {node(nx, j) for j in range(nt + 1)}
    if zero_arc: held |= {node(i, 0) for i in range(nx + 1)}
    free = np.array([v for v in range(size) if v not in held])
    lam = np.sort(sla.eigsh(K[free][:, free].tocsc(), many, M[free][:, free].tocsc(), sigma=1.0, return_eigenvectors=False))
    return lam


def limit(*edges):
    a, b = tones(24, 72, *edges), tones(48, 144, *edges); lam = (4 * b - a) / 3
    return np.sqrt(lam - 0.25)


if __name__ == "__main__":
    want = {"right angles held": ((1, 0, 0), (3.70, 6.62, 8.52)), "alike held": ((0, 1, 1), (5.88, 8.04, 9.86)), "both held": ((1, 1, 1), (9.53, 12.17, 14.36))}
    bad = 0
    for name, (edges, tab) in want.items():
        r = limit(*edges)[:3]; ok = max(abs(r - np.array(tab))) < 0.02; bad += not ok
        print("%-18s %s   the page: %s   %s" % (name, " ".join("%.3f" % v for v in r), tab, "the same" if ok else "NOT THE SAME"))
    r = limit(1, 0, 1)[:3]; hit = any(max(abs(r - np.array(t))) < 0.05 for _, t in want.values()); bad += hit
    print("%-18s %s   on no list of the page: %s" % ("control, a mixture", " ".join("%.3f" % v for v in r), not hit)); print("rows that do not fit:", bad)
