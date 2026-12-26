"""The way out that A_HOME.md leaves open: the turn does something else at each of the two special points. (The advisor seat, 2026-12-26.)

    python3 unlike_points.py

E8, or E7 or E6. At the points A and B the turn acts on the forces by two elements a, b of one torus, each of order four or less. A root is matter if its phase is +-1/4 at both
points (done twice the turn is -1 there), a force if it is 0 or 1/2 at both, and is not there if the two disagree. Net hand of a matter root: half of (sign at A + sign at B).
What is left as forces for good: the torus, and the roots with phase 0 at both. Freedom from anomalies for ALL of that: for the torus the sums of n r (x) r (x) r and of n r vanish.
a runs over the classes of order <= 4 up to the Weyl group, b over all 4^rank elements. Whole numbers only."""
import itertools, sys
import numpy as np
def cartan(r):
    C = 2*np.eye(r, dtype=int); E = [(0, 2), (2, 3), (3, 4), (1, 3)] + [(i, i + 1) for i in range(4, r - 1)]
    for i, j in E: C[i, j] = C[j, i] = -1
    return C
def roots(C):
    r = len(C); S = {tuple(np.eye(r, dtype=int)[i]) for i in range(r)}; new = set(S)
    while new:
        nxt = set()
        for x in new:
            for i in range(r):
                p = int(np.dot(x, C[i])); y = list(x); y[i] -= p; y = tuple(y)
                if y not in S and min(y) >= 0: nxt.add(y)
        S |= nxt; new = nxt
    return np.array(sorted(S))
def classes(P, N=4):
    """t with t_i = m_i/N, m_i >= 0 and the highest root <= N: every element of order dividing N, up to the Weyl group"""
    th = P[P.sum(1).argmax()]
    return [m for m in itertools.product(range(N + 1), repeat=len(th)) if np.dot(m, th) <= N]
def run(rank):
    C = cartan(rank); P = roots(C); W = P @ C                                         # W: a positive root by its values on the coroots
    sg = np.array([0, 1, 0, -1], dtype=np.int8); B = np.array(list(itertools.product(range(4), repeat=rank)), dtype=np.int16)
    PB = (B @ P.T.astype(np.int16)) % 4; sB = sg[PB]; tri = [(i, j, k) for i in range(rank) for j in range(i, rank) for k in range(j, rank)]
    cub = np.array([[w[i]*w[j]*w[k] for i, j, k in tri] for w in W], dtype=np.int32); found, best, alike = [], 0, 0
    for a in classes(P):
        pa = (P @ np.array(a)) % 4; sA = sg[pa]; both = (sA != 0) & (sB != 0); n = np.where(both, sA + sB, 0).astype(np.int32)       # twice the net hand
        some = np.abs(n).sum(1) > 0; idx = np.flatnonzero(some); m = n[idx]; ok = (m @ W.astype(np.int32) == 0).all(1); idx, m = idx[ok], m[ok]
        ok = (m @ cub == 0).all(1); best += len(idx)
        for i in idx[ok]: found.append((a, tuple(int(x) for x in B[i]), int(np.abs(n[i]).sum()//2)))
    return len(P), len(classes(P)), len(B), best, found
for name, r in (("E6", 6), ("E7", 7), ("E8", 8))[:3]:
    p, c, b, lin, f = run(r); print("%s: %d roots above nought, %d x %d pairs; the sum of the charges vanishes with matter left: %d; the cubes as well: %d %s" % (name, p, c, b, lin, len(f), f[:3])); sys.stdout.flush()
