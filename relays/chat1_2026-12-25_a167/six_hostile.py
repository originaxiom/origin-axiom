#!/usr/bin/env python3
"""Card M158: own check of B2078. Six further dimensions, the sixteen (even half of the exterior algebra of the five), a sign on
0, 2 or 4 of the five along the run. Anomaly = part of degree four of  roof(p) * sum (hand) e^(charge),
roof = 1 - p1/24 + (7 p1^2 - 4 p2)/5760.  Exact, sympy."""
from itertools import combinations, product
import sympy as sp
x = sp.symbols("x1:6"); p1, p2, z = sp.symbols("p1 p2 z"); R = sp.Rational
def anomaly(K, copies=1):
    N = {d: 0 for d in (0, 2, 4)}
    for r in (0, 2, 4):
        for S in combinations(range(5), r):
            h = (-1) ** len(set(S) & set(K)); q = sum(x[i] for i in S)
            for d in N: N[d] += h * q ** d / sp.factorial(d)
    s = {x[4]: -sum(x[:4])}
    return sp.expand(copies * (N[4] - p1 / 24 * N[2] + (7 * p1 ** 2 - 4 * p2) / 5760 * N[0]).subs(s)), sp.expand(N[0])
def e(k, v): return sum(sp.prod(c) for c in combinations(v, k)) if k else sp.Integer(1)
print("no field")
I, n0 = anomaly(())
c = {k: e(k, x).subs(x[4], -sum(x[:4])) for k in (2, 3, 4, 5)}
a, b = sp.symbols("a b")
quart = sp.expand(I.subs({p1: 0, p2: 0}) - a * c[2] ** 2 - b * c[4]); sol = sp.solve(sp.Poly(quart, *x[:4]).coeffs(), [a, b], dict=True)
print("  hands add up to", n0, "| part without gravity =", sol, "times (c2^2, c4)")
IA = (16 * p1 ** 2 - 112 * p2) / sp.Integer(5760)
print("  worst part of gravity, p2: one copy", I.coeff(p2, 1), "| one form of one hand", IA.coeff(p2, 1), "| 7 copies and 4 forms:", 7 * I.coeff(p2, 1) - 4 * IA.coeff(p2, 1),
      "| but the fourth class stays:", 7 * sol[0][b])
print("sign on four")
I, n0 = anomaly((0, 1, 2, 3)); y = [v for v in x[:4]]
print("  hands add up to", n0, "| anomaly / (x1 x2 x3 x4) =", sp.factor(sp.cancel(I / sp.prod(x[:4]))), " = the fourth class of the four")
print("sign on two (the weak places x1, x2; strong x3, x4, x5)")
I, n0 = anomaly((0, 1)); E2 = x[:2]; E3 = (x[2], x[3], -sum(x[:4])); cc = e(1, E2); X0 = e(2, E2); Y0 = 2 * cc ** 2 - 3 * e(2, E3) - e(2, E2) - p1 / 2
print("  hands add up to", n0, "| anomaly - (1/3) c2(E2) [2 c^2 - 3 c2(E3) - c2(E2) - p1/2] =", sp.expand(I - R(1, 3) * X0 * Y0))
print("  the second factor cannot be taken apart:", len(sp.factor_list(sp.expand(Y0))[1]) == 1)
print("  values of (X, Y) on spaces with spin")
def val(l1, l2, m1, m2, m3, inst2=0, inst3=0, p=0):
    """S2 x S2 with line bundles of classes (r, s); (r, s).(r', s') = r s' + s r'; instantons added"""
    dot = lambda u, v: u[0] * v[1] + u[1] * v[0]; c = (l1[0] + l2[0], l1[1] + l2[1])
    assert (m1[0] + m2[0] + m3[0], m1[1] + m2[1] + m3[1]) == (-c[0], -c[1])
    X = dot(l1, l2) + inst2; c23 = dot(m1, m2) + dot(m1, m3) + dot(m2, m3) + inst3
    return X, 2 * dot(c, c) - 3 * c23 - X - p
o = (0, 0); v1 = val(o, o, o, o, o, inst2=1); v2 = val(o, o, o, o, o, inst3=1); v3 = val((1, 1), o, (-1, -1), o, o)
print("   ", v1, v2, v3, "| they give every pair of whole numbers:", abs(sp.gcd(sp.gcd(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v3[1] - v1[1] * v3[0]), v2[0] * v3[1] - v2[1] * v3[0])) == 1)
print("  a copy with a sign of its own along the run: anomaly of the pair =", sp.expand(I + anomaly((0, 1), -1)[0]))
print("  hands: odd number of weak places", {(-1) ** len(set(S) & {0, 1}) for r in (0, 2, 4) for S in combinations(range(5), r) if len(set(S) & {0, 1}) == 1},
      "| the sign on two is the element -1 of the weak SU(2): diag(-1, -1), determinant", 1)
print("two dimensions of phases, turned over by a run H of determinant -1: is there a length that H keeps?")
A, B, C = sp.symbols("A B C")
for H in ([[1, 1], [1, 0]], [[2, 1], [1, 0]], [[0, 1], [1, 0]], [[3, 1], [1, 0]]):
    M = sp.Matrix(H); Q = sp.Matrix([[A, B], [B, C]]); s = sp.solve(list(M.T * Q * M - Q), [A, B, C], dict=True)
    Qs = Q.subs(s[0]) if s else Q; print("   trace", M.trace(), ": kept forms", Qs.tolist(), "| can be positive:", any(Qs.subs({A: u, B: v, C: w}).is_positive_definite for u, v, w in product((-1, 0, 1, 2, 3), repeat=3)))
