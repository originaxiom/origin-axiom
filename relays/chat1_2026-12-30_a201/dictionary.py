#!/usr/bin/env python3
"""The dictionary, exact. Lattice of the two records; a superbase e1 + e2 + e3 = 0; a quadratic form Q on it; its three conorms
v1 = -e2.e3, v2 = -e1.e3, v3 = -e1.e2 (Selling's numbers).
(1) Gravity's bounce off the wall of direction 1 is v1 -> -v1, v2 -> v2 + 2 v1, v3 -> v3 + 2 v1 (books). Is it the change of superbase
    (e1, e2, e3) -> (e3 - e2, e2, -e3), Q the same?
(2) Kasner's condition v1 v2 + v2 v3 + v3 v1 = 0: is it det Q = 0, so Q the square of a line r x + s y? Then the rates.
(3) Each direction keeps the parity of its e. What an add and a tick do to the three directions, by a long run.
(4) Where Q is not a square: the lengths themselves. det Q against the measure on lengths."""
import sympy as sp, random
a, b, c = sp.symbols('v1 v2 v3')                              # conorms: Q(e1) = v2 + v3, Q(e2) = v1 + v3, Q(e3) = v1 + v2; e1.e2 = -v3 ...
dot = {(1, 1): b + c, (2, 2): a + c, (3, 3): a + b, (1, 2): -c, (1, 3): -b, (2, 3): -a}
D = lambda u, w: sp.expand(sum(u[i]*w[j]*dot[tuple(sorted((i+1, j+1)))] for i in range(3) for j in range(3)))
e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1); f1, f2, f3 = (0, -1, 1), (0, 1, 0), (0, 0, -1)
print("(1) new conorms:", -D(f2, f3), "|", -D(f1, f3), "|", -D(f1, f2), "| sum of the new three:", tuple(sum(q) for q in zip(f1, f2, f3)))
det = sp.expand(D(e1, e1)*D(e2, e2) - D(e1, e2)**2); print("(2) det Q =", det)
r, s = sp.symbols('r s', positive=True); l = {1: r, 2: s, 3: -(r + s)}; v = (-l[2]*l[3], -l[1]*l[3], -l[1]*l[2]); print("    rates for the line r x + s y:", [sp.factor(q) for q in v], "sum:", sp.expand(sum(v)))
p = [sp.simplify(q/sum(v)) for q in v]; print("    sum of the shares:", sp.simplify(sum(p)), "sum of their squares:", sp.simplify(sum(q*q for q in p)))
B = sp.Matrix(sp.symbols('b1:4')); print("(4) minus twice det Q is the measure on lengths, sum of squares less square of the sum:", sp.expand(sum(x*x for x in B) - sum(B)**2 + 2*(B[0]*B[1] + B[1]*B[2] + B[2]*B[0])) == 0)
def walk(r0, s0, n):
    e = [(1, 0), (0, 1), (-1, -1)]; out = []; line = lambda x: x[0]*r0 + x[1]*s0
    for _ in range(n):
        vv = [-line(e[1])*line(e[2]), -line(e[0])*line(e[2]), -line(e[0])*line(e[1])]; i = min(range(3), key=lambda k: vv[k])
        if vv[i] >= 0: break
        j, k = [q for q in range(3) if q != i]; am = sorted((abs(line(e[j])), abs(line(e[k]))), reverse=True)
        out.append((i, tuple(x % 2 for x in e[i]), am, sum(q < 0 for q in vv)))
        new = [None]*3; new[j] = e[j]; new[k] = tuple(-x for x in e[k]); new[i] = tuple(x - y for x, y in zip(e[k], e[j])); e = new
        assert all(sum(x[t] for x in e) == 0 for t in (0, 1)) and abs(e[0][0]*e[1][1] - e[0][1]*e[1][0]) == 1
    return out
random.seed(201); ok = True; against = set()
for _ in range(400):
    R, S = random.randint(10**30, 10**31), random.randint(10**30, 10**31); w = walk(R, S, 60); par = {}
    for (i, pa, am, neg), nxt in zip(w, w[1:]):
        ok &= par.setdefault(i, pa) == pa; against.add(neg); x, y = am; ok &= sorted((x - y, y), reverse=True) == nxt[2]
print("(3) 400 runs of 60 bounces: each direction keeps its sign, and a bounce takes the smaller amount from the larger:", ok, "| how many directions go against the rest:", against)
def fib(n):
    x, y = 1, 1
    for _ in range(n): x, y = y, x + y
    return y, x
R, S = fib(80); print("    ticks only: the direction that goes against, one after another:", [q[0] + 1 for q in walk(R, S, 12)])
def cf(q):
    x, y = 1, 0
    for k in reversed(q): x, y = k*x + y, x
    return x, y
R, S = cf([5, 1, 4, 2, 3, 1, 1, 6, 1, 2]); print("    adds 5, 1, 4, 2, ...:", [q[0] + 1 for q in walk(R, S, 16)])
