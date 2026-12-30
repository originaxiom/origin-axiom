"""M170: is there a reason for r?  The force of 24 beside the one of 45 that turns all sixteen into each other.  Gammas of seven directions for space, of ten for the letters (own, not taken from the older programs).  No data.  python3 the_larger_force.py"""
import itertools
from functools import reduce
import numpy as np
P = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]; kr = lambda *m: reduce(np.kron, m)
def gammas(n): return [kr(*([P[3]] * k + [P[j]] + [P[0]] * (n - k - 1))) for k in range(n) for j in (1, 2)]
g7 = gammas(3); g7.append(reduce(np.matmul, g7)); g7[6] = g7[6] / np.sqrt((g7[6] @ g7[6])[0, 0] + 0j); assert all(np.allclose(x @ y + y @ x, 2 * (i == j) * np.eye(8)) for i, x in enumerate(g7) for j, y in enumerate(g7)); G = gammas(5); sg = lambda X, tol=1e-9: "+" if np.allclose(X, X.T, atol=tol) else "-" if np.allclose(X, -X.T, atol=tol) else "mixed"
def conj(g, s):
    C = [M for q in itertools.product((0, 1), repeat=len(g) - len(g) % 2) for M in [reduce(np.matmul, [np.eye(len(g[0]), dtype=complex)] + [x for x, y in zip(g, q) if y])] if all(np.allclose(M @ x, s * x.T @ M) for x in g)]; return C[0] if C else None
C7 = next(c for c in (conj(g7, 1), conj(g7, -1)) if c is not None); hand = 1j * reduce(np.matmul, G); hand = hand / np.sqrt((hand @ hand)[0, 0] + 0j); w = np.real(np.diag(hand)); S = np.eye(32)[:, w > 0]; C10 = next(c for c in (conj(G, 1), conj(G, -1)) if np.abs(S.T @ c @ G[0] @ S).max() > .1)
in16 = lambda X: S.T @ C10 @ X @ S; two = lambda g, m, n: (g[m] @ g[n] - g[n] @ g[m]) / 2
a, b = sg(C7), sg(C7 @ two(g7, 0, 1)); c, d = sg(in16(G[0])), sg(in16(G[0] @ G[1] @ G[2])); mul = lambda *x: "+" if x.count("-") % 2 == 0 else "-"
print("signs under a change of places: space %s, space with the field %s; letters: one letter %s, three letters %s; label: like with like +, 1/2 with 3/2 the free one" % (a, b, c, d)); there = lambda s: "there" if s == "-" else "not there"
print("force of 45, like labels: plain %s; with the force's field on what gives mass %s; with three letters, plain (a value that counts) %s" % (there(mul(a, c)), there(mul(b, c)), there(mul(a, d))))
J = {(i, j): two(G, i, j) / 2 for i, j in itertools.combinations(range(10), 2)}; full = -sum(S.T @ x @ x @ S for x in J.values()) / 2                                          # measured as the 24 is
E = [G[2 * k] + 1j * G[2 * k + 1] for k in range(5)]; lad = [(x, y) for x in range(5) for y in range(5)]; hop = {(x, y): E[x] @ E[y].conj().T / 4 - (x == y) * np.eye(32) / 2 for x, y in lad}; cnt = sum(hop[x, x] for x in range(5))
c24 = sum(hop[x, y] @ hop[y, x] for x, y in lad) - cnt @ cnt / 5; c24 = np.real(np.diag(S.T @ c24 @ S)) / 2; c1 = np.real(np.diag(S.T @ cnt @ cnt @ S)) / 10; off = np.abs(full - np.diag(np.diag(full))).max()
k = np.round(np.real(np.diag(S.T @ cnt @ S)) + 2.5).astype(int); by = {int(x): tuple(round(float(v[k == x][0]), 4) for v in (c24, c1, np.real(np.diag(full)))) for x in sorted(set(k))}
print("how strongly each piece feels the force (letters: 24, the count alone, 45):", by, "| rest %.0e" % off); ks = sorted(by, key=lambda x: by[x][0]); five, ten = ks[1], ks[2]
print("ten less five-bar: 24 %.4f, 24 with the count %.4f, 45 %.4f" % tuple(by[ten][0] * u + by[ten][1] * v + by[ten][2] * t - (by[five][0] * u + by[five][1] * v + by[five][2] * t) for u, v, t in ((1, 0, 0), (1, 1, 0), (0, 0, 1))))
for m in (.02, .05, .1): x = np.linspace(0, 1, 200001); f = lambda M: np.trapezoid(x ** 6 / np.where(x ** 2 + M ** 2 > 0, x ** 2 + M ** 2, 1), x); print("a M = %.2f: what is left of the count %.5f, 5/3 (a M)^2 = %.5f" % (m, (f(0) - f(m)) / f(0), 5 / 3 * m * m))
kinds = {}; occ = np.array([[round(np.real((hop[x, x] + np.eye(32) / 2)[r, r])) for x in range(5)] for r in np.where(w > 0)[0]])
for r, o in enumerate(occ): kinds.setdefault((sum(o[:3]), sum(o[3:])), []).append(r)
nm = {(0, 0): "n", (3, 1): "L", (0, 2): "e", (1, 1): "Q", (2, 0): "u", (2, 2): "d"}; nm = {q: nm.get(q, "?") for q in kinds}; T = [in16(E[x] if s else E[x].conj().T) for x in (3, 4) for s in (0, 1)]; out = {}
for q, p in itertools.combinations(kinds, 2):
    v = max(np.abs(t[np.ix_(kinds[q], kinds[p])]).max() for t in T)
    if v > 1e-9: out[nm[q] + nm[p]] = round(float(v), 6)
print("one letter with the weak places joins:", out); sign = np.diag([1.] * 6 + [-1.] * 4); vol = reduce(np.matmul, E)
allJ = [J[q] for q in J]; act = np.array([(x @ vol - vol @ x).ravel() for x in allJ] ); ad = np.array([[0. if sign[i, i] == sign[j, j] else 1.] for i, j in J]); left = lambda M: len(allJ) - np.linalg.matrix_rank(M, tol=1e-9)
print("of the 45 are left by the letters' own volume %d, by the sign on two letters %d, by both %d" % (left(np.hstack([act.real, act.imag])), int((ad == 0).sum()), left(np.hstack([act.real, act.imag, np.diag(ad[:, 0])]))))
print("made up, L over S a tenth:", "; ".join("a = %.1f: r = %.4f, or M = %.2f, or (g/a)^(3/2) = %.4f and g/a = %.3f at X = 0.003" % (a_, .1 * 24 * a_ ** 3, (.1 * 14.4 * a_) ** .5, .1 * 6 * .003 / .73, (.1 * 6 * .003 / .73) ** (2 / 3)) for a_ in (.1, .2, .3)))
