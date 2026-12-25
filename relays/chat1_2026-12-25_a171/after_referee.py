#!/usr/bin/env python3
"""M165 after its referee. 1. A class of the whole five or of gravity with a bare number in front is a charge, and the charges of the two points
add, so it is not allowed: the generators of the full degree go out. 2. The three directions of the history may turn at the point as well (q the
class of that turning); the anomaly of forms does not hear it. 3. Strings on both points together. Exact."""
from itertools import combinations, product
from math import gcd
import sympy as sp
x = sp.symbols("x1:6"); p1, p2, p3, q = sp.symbols("p1:4 q"); V = (*x, p1, p2, p3, q)
A = {0: sp.Integer(1), 2: -p1 / 24, 4: (7 * p1**2 - 4 * p2) / 5760, 6: (-31 * p1**3 + 44 * p1 * p2 - 16 * p3) / 967680}
el = lambda r: sum(sp.prod(c) for c in combinations(x, r))
def anomaly(k, deg):
    t = 0
    for r in (0, 2, 4):
        for S in combinations(range(5), r):
            h = (-1) ** sum(1 for i in S if i < k); c = sum(x[i] for i in S)
            t += h * sum(a * c ** (deg - d) / sp.factorial(deg - d) for d, a in A.items() if deg >= d)
    return sp.expand(t)
for turning in (False, True):
    w = q if turning else 0
    G = {2: [el(2), p1 + w], 3: [el(3)], 4: [el(4), p2 + p1 * w], 5: [el(5)], 6: [p3 + p2 * w]}
    print("the history's directions", "may turn" if turning else "do not turn")
    for D in (4, 6, 8, 10):
        n = D // 2 + 1; row = []
        gens = [el(1)] + [g for d, gs in G.items() if d < n for g in gs]
        B = sp.groebner(gens, *V, order="grevlex", domain="QQ")
        for k in (0, 2, 4):
            P = anomaly(k, n); P = sp.reduced(P, [el(1)], *V, order="grevlex", domain="QQ")[1]
            row.append("nothing asked" if P == 0 else "can be taken away" if B.reduce(P)[1] == 0 else "NO")
        print(f"   D = {D:2d}: sign on none, two, four:", row)
def need(points):                                 # least n with all products whole; a_i weak number at point i, m the number of the whole five
    vals = []
    for (m, a), (mm, aa) in product(points, repeat=2):
        vals.append(sum(-3 * (a[i] * mm + aa[i] * m) + 4 * a[i] * aa[i] for i in range(len(a))))   # times n / 6
    g = 0
    for v in vals: g = gcd(g, v)
    return 6 // gcd(6, g)
R = range(-2, 3)
print("n a multiple of: one point alone", need([(m, (a,)) for m in R for a in R]), "| both, weak numbers free", need([(m, (a, b)) for m in R for a in R for b in R]),
      "| both, weak numbers alike modulo two", need([(m, (a, b)) for m in R for a in R for b in R if (a - b) % 2 == 0]))
