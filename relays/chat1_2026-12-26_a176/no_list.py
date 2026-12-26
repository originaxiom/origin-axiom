#!/usr/bin/env python3
"""W-R1, part E5 at length. Exact. Expected: for three parts "1 and 2 opposite?" and "2 and 3 opposite?" do not go together; for four parts the questions
that every move leaves make every 3 x 3 matrix on one piece, and there no list of yes and no fits (yes just once in each three at right angles)."""
from itertools import product, combinations
import sympy as sp
I2, X, Y, Z = sp.eye(2), sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])
def on(n, d): return sp.kronecker_product(*[d.get(k, I2) for k in range(n)])
def opp(n, i, j): return (sp.eye(2 ** n) - on(n, {i: X, j: X}) - on(n, {i: Y, j: Y}) - on(n, {i: Z, j: Z})) / 4       # yes: i and j opposite
A, B = opp(3, 0, 1), opp(3, 1, 2); print("three parts: both are yes-or-no:", A * A == A, B * B == B, "; they go together:", A * B == B * A)
C, Dq = opp(4, 0, 1), opp(4, 2, 3); print("four parts: '1, 2 opposite' and '3, 4 opposite' go together:", C * Dq == Dq * C)
# the piece of spin one in four parts, its top row: vectors killed by raising, with total Z equal to two
up = sum((on(4, {k: (X + sp.I * Y) / 2}) for k in range(4)), sp.zeros(16)); tz = sum((on(4, {k: Z}) for k in range(4)), sp.zeros(16))
N = sp.Matrix.vstack(up, tz - 2 * sp.eye(16)).nullspace(); V = sp.Matrix.hstack(*N); L = (V.T * V).inv() * V.T
mats = [L * opp(4, i, j) * V for i, j in combinations(range(4), 2)]; span = [sp.eye(3)] + mats
def rank(ms): return sp.Matrix([list(m) for m in ms]).rank()
while True:
    r = rank(span); new = span + [a * b for a in span for b in mats]; q = sp.Matrix([list(m) for m in new]).T; piv = q.rref()[1]; span2 = [new[k] for k in piv]
    if len(span2) == r: break
    span = span2
print("four parts, spin one: it is there", V.shape[1], "times; the questions left by every move span", len(span2), "of 9")
rays = []
for v in product(range(-2, 3), repeat=3):
    if any(v) and next(a for a in v if a) > 0 and sp.igcd(*v) == 1: rays.append(v)
dot = lambda a, b: sum(p * q for p, q in zip(a, b)); n = len(rays)
orth = [[k for k in range(n) if dot(rays[m], rays[k]) == 0] for m in range(n)]
tri = [t for t in combinations(range(n), 3) if all(dot(rays[a], rays[b]) == 0 for a, b in combinations(t, 2))]
of = [[t for t in tri if m in t] for m in range(n)]
def go(col):
    while True:                                   # what follows by itself
        ch = False
        for m in range(n):
            if col[m] == 1:
                for k in orth[m]:
                    if col[k] == 1: return False
                    if col[k] is None: col[k] = 0; ch = True
        for t in tri:
            c = [col[m] for m in t]
            if c.count(0) == 3: return False
            if c.count(0) == 2 and None in c: col[t[c.index(None)]] = 1; ch = True
        if not ch: break
    open_ = [t for t in tri if all(col[m] != 1 for m in t)]
    if not open_: return True
    t = min(open_, key=lambda t: sum(col[m] is None for m in t))
    for m in t:
        if col[m] is None:
            c = col[:]; c[m] = 1
            if go(c): return True
    return False
print("directions with whole numbers up to two:", n, "; threes at right angles:", len(tri), "; a list of yes and no exists:", go([None] * n))
pairs = [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]
print("for the six questions 'i and j opposite?' alone a list exists:", any(all(not (s[a] and s[b]) for a, b in combinations(range(6), 2) if dot(pairs[a], pairs[b]) == 0) for s in product((0, 1), repeat=6) if any(s)))
