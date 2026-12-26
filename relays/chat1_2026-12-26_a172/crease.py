#!/usr/bin/env python3
"""M168. A closed odd history with an axis of order n, a still SU(5) field that turns round the axis, plain matter (forms, no direction).
T on letter j is exp(i pi c_j / n), the c_j add up to nothing modulo 2n; a plain field has a phase exp(i pi d / n) of its own (its kind).
A state S (an even product of letters) stands just if the turn done twice does nothing to it, with the sign of T for its hand.
Whole numbers only."""
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction as Fr
import sympy as sp
ev = [S for r in (0, 2, 4) for S in combinations(range(5), r)]
def hand(n, c, d, S):
    s = (d + sum(c[j] for j in S)) % (2 * n); return 0 if s % n else (1 if s == 0 else -1)
x = sp.symbols("x1:5"); X = (*x, -sum(x))
MON = [(i, j, k) for i in range(4) for j in range(i, 4) for k in range(j, 4)]
def vec(S):                                          # charges: sum and sum of cubes, as numbers
    v = [(1 if j in S else 0) - (1 if 4 in S else 0) for j in range(4)]
    cub = []
    for i, j, k in MON:
        m = {1: 1, 2: 3, 3: 6}[len({i, j, k})]; cub.append(m * v[i] * v[j] * v[k])
    return v + cub
VEC = {S: vec(S) for S in ev}
def asked(n, c):
    rows = [[sum(hand(n, c, d, S) * VEC[S][a] for S in ev) for d in range(n)] for a in range(4 + len(MON))]
    null = sp.Matrix(rows).nullspace() if any(any(r) for r in rows) else None
    seen = [d for d in range(n) if any(hand(n, c, d, S) for S in ev if S)]
    if null is None: null = [sp.Matrix([1 if i == d else 0 for i in range(n)]) for d in range(n)]
    good = [[w[d] for d in range(n)] for w in null if any(w[d] for d in seen)]
    return seen, good
def name(c, n):
    from collections import Counter
    return "+".join(str(v) for v in sorted(Counter(k % (2 * n) for k in c).values(), reverse=True))
print("order n | how the letters are parted | charged kinds | what is asked (net number of plain fields of each kind)")
for n in range(1, 9):
    done = {}
    for c in combinations_with_replacement(range(2 * n), 5):
        if sum(c) % (2 * n): continue
        p = name(c, n)
        if p not in ("5", "3+2"): continue
        s, g = asked(n, c)
        key = (p, len(s), tuple(tuple(sorted(set(map(abs, w)) - {0})) for w in g), tuple(sum(1 for z in w if z) for w in g))
        done.setdefault(key, []).append(c)
    for (p, k, vals, how), cs in sorted(done.items(), key=lambda t: (t[0][0], t[0][1])):
        print(f"   {n} | {p:4s} | {k} | {'no way' if not how else 'together, equally often: ' + str(how) if all(v == (1,) for v in vals) else vals} | {len(cs)} ways, e.g. {cs[0]}")
print("the seven ways of order three (c even, letters by thirds):")
for c in combinations_with_replacement((0, 2, 4), 5):
    if sum(c) % 6 == 0:
        s, g = asked(3, c); print("  ", c, name(c, 3), "charged kinds", len(s), "asked", [list(w) for w in g])
NAMES = {"nu": (), "e": (3, 4), "L": (0, 1, 2, 3), "u": (0, 1), "d": (0, 1, 3, 4), "Q": (0, 3)}
c = (2, 2, 2, 0, 0)
print("order three, 3+2, spread out, by kind:", {d: {k: hand(3, c, d, S) for k, S in NAMES.items() if hand(3, c, d, S)} for d in range(3)})
print("in a tube: way round f_j = c_j / n + whole number, adding up to nothing; the sign at the points t_j = (-1)^(that whole number)")
for r in (0, -1, 1, -2):
    f = [Fr(2, 3) + 2 * r] * 3 + [Fr(-1 - 3 * r)] * 2; assert sum(f) == 0
    t = [1 if (f[j] - Fr(c[j], 3)) % 2 == 0 else -1 for j in range(5)]
    net = {k: sp.prod([t[j] for j in S]) for k, S in NAMES.items()}
    tub = {k: net[k] - hand(3, c, 0, S) for k, S in NAMES.items()}
    an = [sum(sp.prod([t[j] for j in S]) * VEC[S][a] for S in ev) for a in range(4 + len(MON))]
    print("   f =", [str(v) for v in (f[0], f[3])], "signs", t, "strength^2", sum(v * v for v in f), "| all together", net, "| in the tube", tub, "| sums", "vanish" if not any(an) else "do NOT vanish")
