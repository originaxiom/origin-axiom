#!/usr/bin/env python3
"""M65, question 1: the turning b of the crowd's answer D, solved outright. Exact in L. sympy. python3 odd_waves.py
X along the way, Y across, V the turning: [V, X] = Y, [V, Y] = -X, [X, Y] = -V. b = a X* + p Y* + c V*, and d b = D (volume cut by the way) says
  (1) Y c - V p - a = D,   (2) X c - V a + p = 0,   (3) X p - Y a + c = 0,   for a D that the way keeps: X D = 0.
X = E+ + E-, Y = i (E+ - E-), V = i m on m turns, 4 E- E+ = -(L + m (m + 1)) on m turns."""
import sympy as sp
L = sp.symbols("L", positive=True); I = sp.I; M = 9
# basis: E+ e_m = e_(m+1); E- e_(m+1) = -(L + m (m + 1))/4 e_m. A field is a dict m -> number
Ep = lambda f: {m + 1: v for m, v in f.items()}; Em = lambda f: {m - 1: -(L + (m - 1) * m) / 4 * v for m, v in f.items()}
def add(*t):
    o = {}
    for c, f in t:
        for m, v in f.items(): o[m] = o.get(m, 0) + c * v
    return o
X = lambda f: add((1, Ep(f)), (1, Em(f))); Y = lambda f: add((I, Ep(f)), (-I, Em(f))); V = lambda f: {m: I * m * v for m, v in f.items()}
def kept(start):                                            # D with X D = 0 from its value(s) at the lowest turns, up and down
    D = dict(start); 
    for m in range(max(start), M): D[m + 1] = sp.simplify(-D.get(m - 1, 0) * 1 / (-(L + m * (m + 1)) / 4)) if (m + 1 - max(start)) % 2 == 0 else D.get(m + 1, 0)
    for m in range(min(start), -M, -1): D[m - 1] = sp.simplify(-Em({m + 1: D.get(m + 1, 0)}).get(m, 0)) if (min(start) - m + 1) % 2 == 0 else D.get(m - 1, 0)
    return {m: v for m, v in D.items() if v != 0}
def test(D, a, c):
    p = add((1, V(a)), (-1, X(c))); r1 = add((1, Y(c)), (-1, V(p)), (-1, a), (-1, D)); r3 = add((1, X(p)), (-1, Y(a)), (1, c)); return all(sp.simplify(v) == 0 for r in (r1, r3) for m, v in r.items() if abs(m) <= M - 3)
f0 = {-1: -2 * I * Em({0: sp.Integer(1)})[-1], 1: 2 * I}     # the odd half that the turning's part can carry: D(1) = 2 i E+ c, D(-1) = -2 i E- c
D = kept(f0); XD = X(D); print("the way keeps D (odd half):", all(sp.simplify(v) == 0 for m, v in XD.items() if abs(m) <= M - 2))
a = {m: (-v / (1 - m * m) if abs(m) != 1 else -(L + 2) / (4 * L) * v) for m, v in D.items()}
print("odd half: a(m) = - D(m)/(1 - m m) from three turns on, - D(1) (L + 2)/(4 L) at one, and the turning's part c alone at nought: all three equations hold:", test(D, a, {0: sp.Integer(1)}))
print("   without the turning's part:", test(D, a, {}), "; with (L + 2)/(4 L) put as 1/4:", test(D, {m: (v if abs(m) != 1 else -D[m] / 4) for m, v in a.items()}, {0: sp.Integer(1)}))
E = kept({0: sp.Integer(1)}); print("even half, no turning's part needed:", test(E, {m: -v / (1 - m * m) for m, v in E.items()}, {}))
def go(u, v): return sum(1 for i in range(len(u)) for j in range(len(v)) for k in range(0, len(u) * len(v) + 2) if u[i] == "l" and v[j] == "r" and all(u[(i + t) % len(u)] == v[(j + t) % len(v)] for t in range(1, k + 1)) and u[(i + k + 1) % len(u)] == "r" and v[(j + k + 1) % len(v)] == "l")
print("rings round one another:", {(u, v): go(u, v) for u, v in (("lr", "llr"), ("lr", "llrr"), ("llr", "lrr"), ("llrlrr", "llrrlr"))}, "; round the knot, l less r:", {w: w.count("l") - w.count("r") for w in ("lr", "llr", "llrr", "llrlrr")})
