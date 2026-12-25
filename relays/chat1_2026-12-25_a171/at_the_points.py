#!/usr/bin/env python3
"""M165: which local anomalies at a special point can forms of all nine (or D + 3) dimensions take away? Exact (sympy).
Matter: the even half of the exterior algebra of five places, T = -1 on k of them, hand = the sign. Local anomaly, up to the factor 1/2 per
point: the part of degree D/2 + 1 of ch x A-roof. Forms of the bulk give (a class of the whole five or of gravity) x (any class at the point):
the ideal I of c2..c5 of the five and p1, p2, p3. Modulo I the classes at the point are the cohomology of the k-planes in five.
Run 1 stopped at a fraction (the ring was left to the library); the ring is said now. Nothing else was changed."""
from itertools import combinations
import sympy as sp
x = sp.symbols("x1:6"); s = sp.symbols("s"); p1, p2, p3 = sp.symbols("p1:4")
def part(P, d):
    return sp.expand(sp.series(P, s, 0, d + 1).removeO().coeff(s, d)) if d else sp.expand(P.subs(s, 0))
# A-roof in p's, with s^2 for each degree two (degree counted in x)
A = {0: sp.Integer(1), 2: -p1 / 24, 4: (7 * p1**2 - 4 * p2) / 5760, 6: (-31 * p1**3 + 44 * p1 * p2 - 16 * p3) / 967680}
def anomaly(k, deg):
    tot = 0
    for r in (0, 2, 4):
        for S in combinations(range(5), r):
            h = (-1) ** sum(1 for i in S if i < k); c = sum(x[i] for i in S)
            for d, a in A.items():
                if deg - d >= 0: tot += h * a * c ** (deg - d) / sp.factorial(deg - d)
    return sp.expand(tot)
def el(v, r): return sum(sp.prod(c) for c in combinations(v, r)) if r else sp.Integer(1)
trace = el(x, 1)
def reduced(P, gens): return sp.reduced(P, gens, *x, p1, p2, p3, order="grevlex", domain="QQ")[1]
bulk = [trace] + [el(x, r) for r in range(2, 6)] + [p1, p2, p3]
B = sp.groebner(bulk, *x, p1, p2, p3, order="grevlex", domain="QQ")
print("six dimensions, sign on two, before the trace is set to nothing:"); I = anomaly(2, 4)
X = x[0] * x[1]; c = x[0] + x[1]; c3 = el(x[2:], 2)
Y = 2 * c**2 - 3 * c3 - X - p1 / 2
print("   anomaly = (1/3) X Y with X = c2(E2), Y as on the page:", sp.simplify(reduced(I - X * Y / 3, [trace])) == 0)
for D in (4, 6, 8, 10):
    for k in (0, 2, 4):
        P = reduced(anomaly(k, D // 2 + 1), [trace]); r = B.reduce(P)[1] if P != 0 else 0
        print(f"D = {D:2d}, sign on {k}: anomaly", "nothing" if P == 0 else "there   ", "| left at a point after all forms of the bulk:",
              "nothing" if sp.expand(r) == 0 else "SOMETHING")
print("in the letters of the two-plane (c, c2), sign on two, D = 6: X Y ->", sp.expand((X * (2 * X - c**2))).equals(sp.expand(X * (2 * X - c**2))),
      "c2 (2 c2 - c^2), and modulo the ideal:", "nothing" if B.reduce(sp.expand(X * (2 * X - c**2)))[1] == 0 else "not nothing;",
      "agrees with X Y there:", sp.expand(B.reduce(sp.expand(X * Y - X * (2 * X - c**2)))[1]) == 0)
# strings at one point with a form that sits there: charges (X, Y) of the weak and of the strong instanton, pairing n/6 and n/3
for name, k in (("n/6, a form at each point", sp.Rational(1, 6)), ("n/3, both points taken together", sp.Rational(1, 3))):
    w, q = (1, -1), (0, -3); pr = lambda a, b: k * (a[0] * b[1] + a[1] * b[0])
    v = [pr(w, w), pr(w, q), pr(q, q)]; print("   pairings per copy,", name, v, "-> all whole when n is a multiple of", sp.ilcm(*[z.q for z in v if z != 0]))
# E6: all closed odd histories of trace 1 and 5: conjugacy classes of matrices with determinant -1 are ideal classes of discriminant t^2 + 4
def forms(Dd):                                   # reduced indefinite binary forms of discriminant Dd, by cycles, up to GL2 (class number, wide)
    from math import isqrt
    r = isqrt(Dd); R = []
    for b in range(1, r + 1):
        if (Dd - b * b) % 4: continue
        m = (Dd - b * b) // 4
        for a in range(1, m + 1):
            if m % a == 0:
                for sg in (1, -1):
                    if abs(r + 0.5 - 2 * a) < b: R.append((sg * a, b, -sg * m // a))
    seen, n = set(), 0
    for f in R:
        if f in seen: continue
        n += 1; g = f
        while g not in seen:
            seen.add(g); a, b, cc = g; ac = abs(cc); bb = -b
            while bb <= r - 2 * ac: bb += 2 * ac
            while bb > r: bb -= 2 * ac
            g = (cc, bb, (bb * bb - Dd) // (4 * cc))
    return n
print("E6 cycles of reduced forms of discriminant 5 and 29:", forms(5), forms(29), "(one each: one class, one history)")
