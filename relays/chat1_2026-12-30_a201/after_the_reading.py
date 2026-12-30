#!/usr/bin/env python3
"""The history in time, after the cold reading: its points made again by my own hand (its programs were not opened).
(1) Forward in time. Ends u = r/s and w; toward the beginning u > 1: (u,w) -> (u-1, w+1); u < 1: (u/(1-u), w/(1+w)). So forward 'r takes in s' if w > 1.
    With the even spread du dw/(u+w)^2 and r, s given: the chance of it. Expected r/(r+s), word for word the rule of B2123 with r, s as the records.
(2) A turn on the whole-number pair (r, s): the three tables; are they the unit table modulo two?
(3) The largest distance in the corner for the third spread: 1 - 1/e for ever?
(4) How many turns fit, with no cap, for several starts, |ln t| from 1 to 138 (10^60).
(5) Four directions of space: walls of empty space's gravity b4-b3, b3-b2, b2-b1, 2 b1 + b2 (books); the volume of the table, times 24, beside the figure-eight's."""
import sympy as sp, random, math
from fractions import Fraction
u, w = sp.symbols('u w', positive=True); d = 1/(u + w)**2
print("(1) chance that r takes in s:", sp.simplify(sp.integrate(d, (w, 1, sp.oo))/sp.integrate(d, (w, 0, sp.oo))), "with u = r/s")
r, s = sp.symbols('r s')
def line(e): return e[0]*r + e[1]*s
T = []
for i in range(3):
    e = [(1, 0), (0, 1), (-1, -1)]; j, k = [q for q in range(3) if q != i]; n = [None]*3; n[j] = e[j]; n[k] = tuple(-q for q in e[k]); n[i] = tuple(x - y for x, y in zip(e[k], e[j]))
    T.append(sp.Matrix([n[0], n[1]]))
print("(2) the three turns on (e1, e2):", [t.tolist() for t in T], "| modulo two all the unit table:", all((t - sp.eye(2)).applyfunc(lambda q: q % 2) == sp.zeros(2) for t in T))
print("(3) corner after n adds: share of the next add misses by", [round(abs((math.exp(-n) - math.exp(-n-1))/math.exp(-n) - 0) if n else 1 - math.exp(-1), 4) for n in (0, 5, 10, 50)], "(its record's share there goes to 0)")
def fit(seed, start, L=138.0):
    R = random.Random(seed); N = 10**140
    if start == "r, s even": a, b = R.randint(1, N), R.randint(1, N); run = 0
    elif start == "start of an era": x = 2**R.random() - 1; a, b = N, max(1, int(x*N)); run = 0
    else: a, b = R.randint(1, N), R.randint(1, N); run = start
    e = [(1, 0), (0, 1), (-1, -1)]; ln = lambda x: x[0]*a + x[1]*b; q = [-R.random()-.2 for _ in range(3)]; q = [z/-sum(q) for z in q]; tot = 0.0; n = 0
    for k in range(100000):
        v = [-ln(e[1])*ln(e[2]), -ln(e[0])*ln(e[2]), -ln(e[0])*ln(e[1])]; i = min(range(3), key=lambda j: v[j]); sm = sum(v)
        if v[i] >= 0: return n
        p = [float(Fraction(z, sm)) for z in v]; dt = q[i]/p[i]; q = [q[j] - p[j]*dt for j in range(3)]; q[i] = 0.0; S = -sum(q); q = [z/S for z in q]
        if k >= run:
            tot += math.log(S)
            if tot > math.log(L): return n
            n += 1
        j, l = [z for z in range(3) if z != i]; m = [None]*3; m[j] = e[j]; m[l] = tuple(-z for z in e[l]); m[i] = tuple(x - y for x, y in zip(e[l], e[j])); e = m
print("(4) turns that fit, middle / one in ten above:")
for st in ("r, s even", "start of an era", 5, 20):
    v = sorted(fit(k, st) for k in range(1500)); print("   ", st if isinstance(st, str) else f"after {st} turns before", ":", v[750], "/", v[1350])
b = sp.symbols('b1:5'); W = [b[3]-b[2], b[2]-b[1], b[1]-b[0], 2*b[0]+b[1]]
def ip(f, g):                                                   # measure on the walls: sum f_i g_i - (sum f)(sum g)/(d-1), d = 4
    F = [sp.diff(f, x) for x in b]; G = [sp.diff(g, x) for x in b]; return sum(x*y for x, y in zip(F, G)) - sp.Rational(1, 3)*sum(F)*sum(G)
C = [[sp.nsimplify(2*ip(f, g)/ip(f, f)) for g in W] for f in W]; print("(5) walls against each other:", C)
def lob(x): return sum(math.sin(2*k*x)/k**2 for k in range(1, 400000))/2
v8 = 3*lob(math.pi/3)*2; print("    figure-eight's space:", round(v8, 9), "| the table [3,3,6] of the hexagonal tetrahedron:", round(lob(math.pi/3)/8, 9), " ratio:", round(v8/(lob(math.pi/3)/8), 4))
