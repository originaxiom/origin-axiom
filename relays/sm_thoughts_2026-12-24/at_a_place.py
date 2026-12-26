"""IT_DOES_NOT_STAND_STILL.md, sections 2 and 3: an evenly curved history, matter with an own spin and whatever is beside, a scalar that is one letter with a direction. What are the light waves at a place, and which of them can the scalar join? From the seven-dimensional matrices; that matter anticommutes is put in by antisymmetrising the whole law. No data. python3 at_a_place.py"""
import itertools
from functools import reduce
import numpy as np
rng = np.random.default_rng(132); kr = lambda *m: reduce(np.kron, m); draw = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n)
s0 = np.eye(2, dtype=complex); s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
g4 = [kr(s[0], s0), kr(s[1], s[0]), kr(s[1], s[1]), kr(s[1], s[2])]; g5 = reduce(np.matmul, g4); G = [kr(g, s0) for g in g4] + [kr(g5, x) for x in s]
def null(M, tol=1e-9): u, d, v = np.linalg.svd(M); return v[np.sum(d > tol):].conj().T
C = null(np.vstack([np.kron(np.eye(8), g.T) + np.kron(g.T, np.eye(8)) for g in G]))[:, 0].reshape(8, 8); C /= np.abs(C).max(); hand = 1j * G[4] @ G[5] @ G[6]; hand = hand if np.allclose(hand, hand.conj().T) else 1j * hand
def spin(j):
    m = np.arange(j, -j - 1, -1); p = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1).astype(complex); return [(p + p.conj().T) / 2, (p - p.conj().T) / 2j, np.diag(m).astype(complex)]
def direct(blocks):
    n = sum(len(b) for b in blocks); M = np.zeros((n, n), complex); k = 0
    for b in blocks: M[k:k + len(b), k:k + len(b)] = b; k += len(b)
    return M
print("the sum of squares on a history of curvature -1: D D = (a square, never below nothing) + the number below, by the whole spin L of a wave")
for j in (.5, 1.5, 2.5, 3.5):
    J = spin(j); E = sum(np.kron(s[m], np.eye(len(J[0]))) @ (np.kron(s[m] / 2, np.eye(len(J[0]))) + np.kron(s0, J[m])) for m in range(3)) * -1; T = [np.kron(s[m] / 2, np.eye(len(J[0]))) + np.kron(s0, J[m]) for m in range(3)]; Q = sum(t @ t for t in T); w, v = np.linalg.eigh(Q + 1e-3 * E)
    out = sorted({(round((-1 + np.sqrt(1 + 4 * (v[:, i].conj() @ Q @ v[:, i]).real)) / 2, 6), round((v[:, i].conj() @ E @ v[:, i]).real, 6)) for i in range(len(w))}); print("  own spin %d/2:" % (2 * j), ",  ".join("L = %g: %+g%s" % (L, e, " (no light wave)" if e > 1e-9 else (" (light only if it is the same everywhere)" if abs(e) < 1e-9 else "")) for L, e in out))
tens = list(itertools.combinations(range(5), 2)); perm = lambda p: 0 if len(set(p)) < len(p) else (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
five = np.array([[perm(P + Q + (3,)) for Q in tens] for P in tens], float); iQ, iu = tens.index((0, 4)), tens.index((1, 2))
def joins(js, ks, v, seed=None):
    """a form on the labels that takes the direction v in and hears no turn of all of them together, drawn at random"""
    A, B, W = [direct([spin(j)[m] for j in js]) for m in range(3)], [direct([spin(j)[m] for j in ks]) for m in range(3)], spin(1); a, b = len(A[0]), len(B[0])
    N = null(np.vstack([kr(A[m].T, np.eye(b), np.eye(3)) + kr(np.eye(a), B[m].T, np.eye(3)) + kr(np.eye(a), np.eye(b), W[m].T) for m in range(3)])); c = draw(N.shape[1]) if seed is None else np.random.default_rng(seed).normal(size=N.shape[1]); return np.einsum("abk,k->ab", (N @ c).reshape(a, b, 3), v), N.shape[1]
def values(js, signed):
    """what a light wave can be at a place: the wide spin up or down, and for each spin of the label the whole spin L that is light: j + 1/2; for own spin 1/2 the wave that is the same everywhere (L = 0) if there is no sign, the closed step (L = 1) if there is one"""
    out = []; k = 0; n = sum(int(2 * j + 1) for j in js)
    for j in js:
        d = int(2 * j + 1); L = (1 if signed else 0) if j == .5 else j + .5; T = [np.kron(s[m] / 2, np.eye(d)) + np.kron(s0, spin(j)[m]) for m in range(3)]; Q = sum(t @ t for t in T); V = null(Q - L * (L + 1) * np.eye(2 * d)); W = np.zeros((2, n, V.shape[1]), complex); W[:, k:k + d] = V.reshape(2, d, -1); out.append((j, int(2 * L + 1), W.reshape(2 * n, -1))); k += d
    return out
wide = np.linalg.eigh(hand + 1e-3 * (-1j * G[1] @ G[2]))[1][:, 4:]                                                        # the four spinors of the one hand
def at_place(js, v):
    """for each pair of light waves: how strongly they are joined, by the whole law with a five, antisymmetrised"""
    K, free = joins(js, js, v); n = len(K); F = np.kron(C, K); M = F * five[iQ, iu] - F.T * five[iu, iQ]; out = {}
    left = [kr(np.eye(4), np.eye(2 * n))]; P = np.kron((np.eye(8) + hand) / 2, np.eye(n)); A = P.T @ M @ P
    A = A.reshape(4, 2 * n, 4, 2 * n)
    for a, (j, d, V) in enumerate(values(js, True)):
        for b, (k, e, W) in enumerate(values(js, False)): out[(a, b)] = np.linalg.norm(np.einsum("wx,pxqy,yz->pwqz", V.T, A, W))
    return out, free
NAME = {(0.5, 3): "the closed step", (0.5, 1): "the size", (1.5, 5): "a bending", (2.5, 7): "a wave of spin 3"}
print("what a five with a direction joins at a place (Q's wave carries the sign, u's does not):")
for w, js in (("own spin 1/2 with a direction (1/2 and 3/2)", [.5, 1.5]), ("own spin 1/2, one field", [.5]), ("own spin 1/2, two of three plain copies", [.5, .5]), ("own spin 5/2", [2.5])):
    tot = {}
    for _ in range(12):
        o, free = at_place(js, draw(3))
        for k, x in o.items(): tot[k] = max(tot.get(k, 0), x)
    print("  %-44s ways that hear no turn: %d" % (w, free))
    for (a, b), x in tot.items(): print("      Q %-18s u %-18s %s" % (NAME[(js[a], values(js, True)[a][1])] + (" %d" % (a + 1) if js.count(.5) > 1 else ""), NAME[(js[b], values(js, False)[b][1])] + (" %d" % (b + 1) if js.count(.5) > 1 else ""), "joined" if x > 1e-9 else "-"))
