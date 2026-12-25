#!/usr/bin/env python3
"""Added after place.py's run: the pieces at the own levels, by size and by sign. numpy. python3 place_more.py"""
import numpy as np
from pair import H, pair
from strength import HP
from place import moves, span, commutant, OWN
def pieces(N, rule, g, signed):
    l, r = moves(N); h = H(l, r, 1, g) if rule == "C1" else HP(l, r, g); w, v = np.linalg.eigh(h); L, P, T = pair(l, r, 1); gs = [L, T, L.conj().T, T.conj().T]; key = w if signed else np.abs(w); top = np.flatnonzero(key > key.max() - 1e-8); out = []
    for s in sorted(set(np.round(w[top], 6))):
        A = v[:, [i for i in top if abs(w[i] - s) < 1e-5]]; Q = span(A, gs); rng = np.random.default_rng(0)
        # split Q into irreducible parts by a random hermitian element of the commutant
        B = [Q.conj().T @ x @ Q for x in gs]; n = len(B[0]); I = np.eye(n); K = np.vstack([np.kron(I, b) - np.kron(b.T, I) for b in B]); _, sv, vh = np.linalg.svd(K); C = vh[np.sum(sv > 1e-8):].conj(); X = sum(rng.normal() * c.reshape(n, n, order="F") for c in C); X = X + X.conj().T; e, u = np.linalg.eigh(X); i = 0
        while i < n:
            j = i
            while j < n and e[j] - e[i] < 1e-7: j += 1
            q = Q @ u[:, i:j]; par = q[np.r_[(-np.arange(N)) % N, N + (-np.arange(N)) % N]]; out.append((float(s), j - i, int(round(np.real(np.trace(q.conj().T @ par)) / (j - i))), complex(np.round(np.trace(q.conj().T @ L @ q), 4)), complex(np.round(np.trace(q.conj().T @ P @ q), 4)), complex(np.round(np.trace(q.conj().T @ T @ q), 4)))); i = j
    return out
if __name__ == "__main__":
    for signed in (False, True):
        print("ranked by %s: (value, dimension of the part, parity, traces of L, P, T)" % ("the signed value" if signed else "size, as in the plan's code and in tests 3 to 5"))
        for N in OWN:
            for rule in ("C1", "C2"): print("  N = %2d %s: %s" % (N, rule, pieces(N, rule, 1, signed)))
    print("dependence on g at N = 5, by size (value, dimension, parity):", {g: sorted({(round(p[0], 4), p[1], p[2]) for p in pieces(5, "C1", g, False)}) for g in (0.1, 0.5, 0.8, 0.9, 1, 1.1, 1.5, 2, 4)})
    print("the same by signed value:", {g: sorted({(round(p[0], 4), p[1], p[2]) for p in pieces(5, "C1", g, True)}) for g in (0.1, 0.5, 0.8, 0.9, 1, 1.1, 1.5, 2, 4)})
    for m in (3, 5): l, r = moves(m * m); v = np.zeros(m * m); v[::m] = m ** -0.5; print("N = %d: the state on every %dth place is left as it is by L and R: %s" % (m * m, m, np.abs(l @ v - v).max() < 1e-12 and np.abs(r @ v - v).max() < 1e-12))
