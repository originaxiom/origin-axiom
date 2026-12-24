#!/usr/bin/env python3
"""Beside the second half of A154. Standard library; this seat's own code.
1. One copy of the matter with a phase that acts through hypercharge and B - L, angles in (1/M)Z for M to 48: which phases are consistent on a run done n times for
   every odd n, with something standing on the first?
2. The phases of order four laid over all the unturned runs, i or -i on every odd one: how many, which moves keep them, and what they are at the three punctures."""
import itertools
from fractions import Fraction as F

Y = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3, "nu": 0}
B = {"Q": 1, "u": -1, "d": -1, "e": 3, "L": -3, "nu": 3}


def f(k, M):
    k %= M
    return 0 if 2 * k % M == 0 else (1 if 2 * k < M else -1)


sol = {}
for M in range(1, 49):
    for p in range(M):
        for b in range(M):
            x = {X: (Y[X] * p + B[X] * b) % M for X in Y}
            if f(x["Q"], M) and all(len({f(n * x[X], M) for X in "QudeL"}) == 1 for n in range(1, 2 * M + 1, 2)):
                sol.setdefault(tuple(str(F(x[X], M)) for X in ("Q", "u", "d", "e", "L", "nu")), set()).add((str(F(p, M)), str(F(b, M))))
print("1. phases of (Q, u, d, e, L, nu), with (hypercharge angle, B - L angle):")
for k, v in sorted(sol.items()):
    print("  ", k, sorted(v))


def mm(A, C):
    return (A[0] * C[0] + A[1] * C[2], A[0] * C[1] + A[1] * C[3], A[2] * C[0] + A[3] * C[2], A[2] * C[1] + A[3] * C[3])


inv = lambda A: (A[3], -A[1], -A[2], A[0]) if A[0] * A[3] - A[1] * A[2] == 1 else (-A[3], A[1], A[2], -A[0])
norm = lambda A, m=8: min(tuple(x % m for x in A), tuple(-x % m for x in A))
L, R, P = (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, 1, 0)
G = [norm((1, 0, 0, 1))]
for g in G:
    for h in (L, P):
        if norm(mm(h, g)) not in G:
            G.append(norm(mm(h, g)))
K = [g for g in G if norm(g, 4) in (norm((1, 0, 0, 1), 4), norm((1, 2, 2, 3), 4))]
odd = [g for g in K if (g[0] * g[3] - g[1] * g[2]) % 4 == 3]


def close(gens, vals):
    """the values on all of K from those on the generators, or None if they do not fit"""
    val, todo = {G[0]: 0}, [G[0]]
    while todo:
        x = todo.pop()
        for h, v in zip(gens, vals):
            q, w = norm(mm(h, x)), (val[x] + v) % 4
            if val.setdefault(q, w) != w:
                return None
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return val


gens = []
for g in odd:
    seen = {G[0]}
    if g not in (close(gens, [0] * len(gens)) or {}):
        gens.append(g)
homs = []
for vals in itertools.product((1, 3), repeat=len(gens)):
    seen = {G[0]}
    v = close(gens, vals)
    if v and len(v) == len(K) and all(v[g] % 2 for g in odd):
        homs.append(v)
con = lambda h, g: norm(mm(mm(h, g), inv(h)))
pun = [norm((1, 4, 0, 1)), norm((1, 0, 4, 1)), con(R, (1, 4, 0, 1))]
T = mm(L, P)
print("2. matrices modulo 8 up to sign:", len(G), "| of unturned runs:", len(K), "| phases:", len(homs))
for v in homs:
    act = {k: "keeps" if all(v[con(h, g)] == v[g] for g in K) else "reverses" if all((v[con(h, g)] + v[g]) % 4 == 0 for g in K) else "changes" for k, h in (("L", L), ("R", R), ("P", P), ("LP", T))}
    print("   at the punctures:", ["-1" if v[p] == 2 else "1" for p in pun], act, "on the tick's own run:", "i" if v[norm(mm(T, mm(T, T)))] == 1 else "-i")
