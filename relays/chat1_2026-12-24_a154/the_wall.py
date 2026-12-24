#!/usr/bin/env python3
"""Beside A154, an open thought on B2061's wall: three exact checks. Standard library and sympy; this seat's own code.
1. The four anomalies ask the same net number of Q, u, d, e and L.
2. For every denominator M from 2 to 60: phases in (1/M)Z acting through hypercharge, any number of copies with any signs. Consistent on a run and on a run of
   three times its class: then nothing stands on the first. (Linear algebra over the rationals: the count on the first run is a combination of the conditions.)
3. The classes of the odd runs that leave the cube unturned, to size 15: some in three times the class of the tick's own run do not repeat themselves."""
from fractions import Fraction as F
import sympy as sp

Y = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}


def s(x):
    x %= 1
    return 0 if x in (0, F(1, 2)) else (1 if x < F(1, 2) else -1)


# rows: SU(3)^3, SU(3)^2 Y, SU(2)^2 Y, gravity^2 Y; columns Q, u, d, e, L
A = sp.Matrix([[2, -1, -1, 0, 0], [2, -4, 2, 0, 0], [3, 0, 0, 0, -3], [6, -12, 6, 6, -6]])
print("1. solutions of the anomaly conditions (Q, u, d, e, L):", [list(v) for v in A.nullspace()])


def forced(M, runs):
    row = lambda n, X: [s(F(n * Y[X] * k, M)) for k in range(M)]
    C = sp.Matrix([[a - b for a, b in zip(row(n, "Q"), row(n, X))] for n in runs for X in "udeL"])
    return C.rank() == C.col_join(sp.Matrix([row(1, "Q")])).rank()


both = [M for M in range(2, 61) if forced(M, (1, 3))]
one = [M for M in range(2, 61) if not forced(M, (1,))]
print("2. nothing stands if consistent on both, for every M from 2 to 60:", both == list(range(2, 61)), "| on the first run alone something can, for M =", one[:6], "...")


def mm(A, B):
    return (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])


L, P, E = (1, 1, 0, 1), (0, 1, 1, 0), (1, 0, 0, 1)
norm = lambda A: min(tuple(x % 4 for x in A), tuple(-x % 4 for x in A))
cl = lambda A: min(norm(A), norm(mm((1, 2, 2, 3), A)))                       # the coset of K: the matrix mod 4 up to sign and up to (1, 2, 2, 3)
V = [cl(E)]
for v in V:
    for h in (L, P):
        q = cl(mm(v, h))
        if q not in V:
            V.append(q)
n = len(V)
to = {c: [V.index(cl(mm(v, h))) for v in V] for c, h in (("L", L), ("P", P))}
fr = {c: [t.index(i) for i in range(n)] for c, t in to.items()}
var = lambda c, i: (0 if c == "L" else n) + i


def path(word, i=0):
    """a word in L, P and l = L^-1 read as a path on the cosets: how often each edge is used, and where it ends"""
    r = [0] * (2 * n)
    for c in word:
        if c.isupper():
            r[var(c, i)] += 1
            i = to[c][i]
        else:
            i = fr[c.upper()][i]
            r[var(c.upper(), i)] -= 1
    return r, i


rows = [path(w, i)[0] for w in ("PP", "LPlP" * 3, "LPlPL" * 2) for i in range(n)]      # R = P L P; P^2 = (L R^-1)^3 = (L R^-1 L)^2 = 1 up to sign
tree, seen = [], [0]
for i in seen:
    for c in "LP":
        if to[c][i] not in seen:
            seen.append(to[c][i])
            tree.append(var(c, i))
H = sp.Matrix.hstack(*sp.Matrix(rows + [[int(q == t) for q in range(2 * n)] for t in tree]).nullspace())
tick = "LP" * 3
inv = lambda w: "".join({"L": "l", "l": "L", "P": "P"}[c] for c in reversed(w))
cls = lambda w: sp.Matrix([path(w)[0]]) * H
four = [cls(u + tick + inv(u)).T for u in ("L", "LL", "LLL")]
Dv = cls(tick).T
signs = next((e for e in [(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)] if sum((k * v for k, v in zip(e, four)), sp.zeros(3, 1)) == Dv))
Q = sp.Matrix([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) * sp.Matrix.hstack(*[k * v for k, v in zip(signs, four)]).inv()
co = lambda w: tuple(int(x) for x in Q * cls(w).T)
print("3. cosets:", n, "| rank of the first homology:", H.shape[1], "| the tick three times:", co(tick), "| L four times:", co("LLLL"), "| nine ticks:", co(tick * 3))
out = []
for size in range(3, 16):
    for bits in range(1 << (size - 1)):
        a, cur = [], 1
        for b in range(size - 1):
            if bits >> b & 1:
                a.append(cur)
                cur = 1
            else:
                cur += 1
        a.append(cur)
        r = len(a)
        if r % 2 == 0 or min(a[i:] + a[:i] for i in range(r)) != a:
            continue
        w = "".join("L" * x + "P" for x in a)
        if path(w)[1]:
            continue
        c = co(w)
        if sorted(map(abs, c)) == [3, 3, 3]:
            out.append((size, a, c, "repeats itself" if any(r % d == 0 and a == a[:d] * (r // d) for d in range(1, r)) else "does not repeat"))
print("   odd unturned runs L^a1 P L^a2 P ... to size 15 in three times the class of a shortest run:")
for x in out:
    print("  ", *x)
