#!/usr/bin/env python3
"""M35: B2075 read against itself. Exact numbers, standard library and sympy. python3 check.py"""
import itertools, random
from fractions import Fraction as Fr
from math import factorial
import sympy as sp
def states(N): return [c for k in range(0, N + 1, 2) for c in itertools.combinations(range(N), k)]
rnd = random.Random(5)
def charges(N):                                             # no charge 0, which would make x_1 ... x_N vanish by itself
    while True:
        x = [rnd.choice([-1, 1]) * rnd.randint(1, 9) for _ in range(N - 1)]; x.append(-sum(x))
        if x[-1]: return x
def power(N, m, xs): return [sum(sum(x[i] for i in s) ** m for s in states(N)) for x in xs]
# 1. the theorem: every part of degree D/2 + 1, D/2 - 1, ... has to vanish, gravity's factor having a non-zero part in each even degree
free = {}
for N in range(3, 10):
    xs = [charges(N) for _ in range(3)]; free[N] = [D for D in range(2, 21, 2) if all(v == 0 for m in range(D // 2 + 1, -1, -2) for v in power(N, m, xs))]
print("1. free numbers of dimensions up to 20:", free)
print("   as the theorem says:", all(free[N] == [D for D in range(4, 21, 4) if N % 2 == 0 or D <= 2 * N - 6] for N in free))
# 1a. relations between the powers of the fifteen charges on the four-dimensional torus, and the count that gravity asks for in D = 2
ch = [s for s in states(5) if s]; X = sp.symbols("x1:5"); xs5 = list(X) + [-sum(X)]; rel = {}
for m in (2, 3, 4, 5):
    P = [sp.Poly(sp.expand(sum(xs5[i] for i in s) ** m), *X) for s in ch]; mon = sorted({t for p in P for t in p.monoms()}); M = sp.Matrix([[p.coeff_monomial(t) for t in mon] for p in P]).T; ns = M.nullspace(); rel[m] = len(ns)
    if m == 3: print("1a. the one relation between the cubes, all hands alike:", len(ns) == 1 and len(set(ns[0])) == 1)
print("   relations between the powers 2, 3, 4, 5 of the fifteen charges:", rel)
sg = (1, -1, -1, -1, -1); hand = {s: sp.prod([sg[i] for i in s]) for s in states(5)}; xs = [charges(5) for _ in range(5)]
print("   D = 2, signs (1, -1, -1, -1, -1): squares vanish %s; number of hands, the singlet counted: %d; without the singlet: %d" % (all(sum(hand[s] * sum(x[i] for i in s) ** 2 for s in hand) == 0 for x in xs), sum(hand.values()), sum(hand[s] for s in ch)))
# 1b. without the history: a hand chosen for each of 5-bar, 10 and singlet by itself
ok = {}
for D in range(2, 21, 2):
    for e5, e10, e1 in itertools.product((1, -1), repeat=3):
        h = {s: {0: e1, 2: e10, 4: e5}[len(s)] for s in states(5)}
        if all(sum(h[s] * sum(x[i] for i in s) ** m for s in h) == 0 for x in xs for m in range(D // 2 + 1, -1, -2)): ok.setdefault(D, []).append((e5, e10, e1))
print("1b. hands (5-bar, 10, singlet) chosen piece by piece that are free:", ok)
# 3. the part of the sum over charges that is no product of lower invariants: coefficient of the power sum p_d, from log cosh(x/2) (even d) and x_1...x_5 (d = 5)
t = sp.symbols("t"); lc = sp.series(sp.log(sp.cosh(t / 2)), t, 0, 9).removeO()
for D, d in ((2, 2), (6, 4)): print("3. D = %d, SU(5) whole: coefficient of tr F^%d alone: %s" % (D, d, 16 * lc.coeff(t, d) * factorial(d)))
print("   D = 10, 14, ...: SU(5) has basic invariants of degree 2, 3, 4, 5 only, so every part of degree 6, 8, ... is a sum of products")
print("   the twelve forces have basic invariants of degree 1, 2, 2, 3 only, so every part of degree 4, 6, ... is a sum of products, D = 6 included")
print("   neutral states of the other hand needed for gravity's own part: %d a copy; they carry no charge and change nothing else" % len(states(5)))
# 4a. the numbers for other levels, and the bound on copies
print("4a. numbers of dimensions at N = 5, 13, 17, 25:", [len(range(4, 2 * N - 5, 4)) for N in (5, 13, 17, 25)], "; 11 N / 2^(N - 3) at 5, 13:", 55 / 4, 143 / 1024, "; index of the even half at N = 5:", Fr(sum(sum(1 for s in states(5) if (0 in s) != (1 in s)) for _ in (0,)), 4), "= 2^(N - 4)")
print("   sums of (6Y)^m, m = 1..9:", [6 + 3 * (-4) ** m + 6 ** m + 3 * 2 ** m + 2 * (-3) ** m for m in range(1, 10)])
