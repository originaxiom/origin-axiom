#!/usr/bin/env python3
"""A188, second run. n things are alike if new names can turn any mixture of them into any other (of the same size).
Expected before the run (the reader's point 6, and by hand):
 all turnings without the common phase do it for every n; those that keep lengths do not (n > 1); turnings of two of
 three do not; for even n those that keep an area (Sp) do it already. Third powers: all turnings from three on do not
 vanish; those that keep an area do, for every even n. So of n plain copies the odd n from three on are refused, and
 the even ones pass with a force more.
How: the reach of a mixture is the rank of what the small turnings do to it; all mixtures of one size have 2n - 1."""
import numpy as np
rng = np.random.default_rng(188)
def E(n, i, j): m = np.zeros((n, n), complex); m[i, j] = 1; return m
def su(n):
    g = []
    for i in range(n):
        for j in range(i + 1, n): g += [E(n, i, j) - E(n, j, i), 1j * (E(n, i, j) + E(n, j, i))]
    return g + [1j * (E(n, i, i) - E(n, i + 1, i + 1)) for i in range(n - 1)]
def so(n): return [E(n, i, j) - E(n, j, i) for i in range(n) for j in range(i + 1, n)]
def two_of(n): return [np.pad(m, (0, n - 2)) for m in su(2)]
def sp(n):                                    # skew-hermitean X with X^T J + J X = 0, n even
    J = np.block([[np.zeros((n//2,)*2), np.eye(n//2)], [-np.eye(n//2), np.zeros((n//2,)*2)]]); G = su(n)
    A = np.array([(X.T @ J + J @ X).ravel() for X in G]).T; A = np.vstack([A.real, A.imag])
    _, s, V = np.linalg.svd(A); r = (s > 1e-9).sum(); return [sum(c * X for c, X in zip(v, G)) for v in V[r:]]
def reach(G, n, tries=40):
    lo = 99
    for t in range(tries):
        v = rng.normal(size=n) + 1j * rng.normal(size=n) if t % 4 else np.eye(n)[t // 4 % n] + 0j
        if t % 8 == 2: v = v.real + 0j
        M = np.array([np.concatenate([(X @ v).real, (X @ v).imag]) for X in G]); lo = min(lo, np.linalg.matrix_rank(M, tol=1e-8))
    return int(lo)
def third(G):                                 # largest third power of a small turning drawn by chance
    return max(abs(np.trace(np.linalg.matrix_power(1j * sum(c * X for c, X in zip(rng.normal(size=len(G)), G)), 3))) for _ in range(20))
print(" n  asked | all without phase | keep lengths | two of n | keep an area    (size, least reach, third powers vanish)")
for n in range(2, 7):
    row = []
    for f in (su, so, two_of, sp):
        if f is sp and n % 2: row.append("-"); continue
        G = f(n); row.append(f"{len(G)}, {reach(G, n)}, {'yes' if third(G) < 1e-7 else 'no'}")
    print(f" {n}  {2*n-1:5d} | " + " | ".join(row))
