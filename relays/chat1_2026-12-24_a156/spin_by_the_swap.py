#!/usr/bin/env python3
"""Beside A156: a check of its section 3, second point. sympy; this seat's own code; no wave is solved.
Weights are counted so that a wave of spin 1/2 has the weights 1 and -1 (twice the usual). On the half plane z = x + i y, a field f of weight k changes under g = (a b; c d) by
(f|_k g)(z) = (|c z + d|/(c z + d))^k f(g z). The raising and lowering operators are K_k = i y d_x + y d_y + k/2 and M_k = -i y d_x + y d_y - k/2.
1. K_k carries weight k to k + 2 and M_k carries k to k - 2, for every g of determinant 1 (tested on g = L, on S, and on a real g).
2. The mirror (E f)(z) = f(-conj z) turns weight k into -k, K_k into M_{-k} and M_k into K_{-k}. The swap is the mirror after S.
3. So the pair of weights (k, k + 2) with K and M between them goes to (-k, -k - 2); it is the same pair only for k = -1.
4. In a flat frame: with D = -i (s1 d_x + s2 d_y) the mirror's lift s1 commutes with D and with a constant, and anticommutes with s3."""
import sympy as sp

x, y = sp.symbols("x y", real=True)
yp = sp.symbols("y", positive=True)


def field(u, v):
    """a test field with no symmetry"""
    return sp.exp(-u ** 2 / 3 - (v - 1) ** 2) * (1 + sp.I * u + u * v / 2) + sp.I * v * u ** 2 / 5


def slash(F, k, g):
    a, b, c, d = g
    den = sp.sqrt((c * x + d) ** 2 + (c * y) ** 2)
    n = den ** 2
    u, v = ((a * x + b) * (c * x + d) + a * c * y ** 2) / n, y / n
    return (den / (c * x + d + sp.I * c * y)) ** k * F(u, v)


K = lambda k, e: sp.I * y * sp.diff(e, x) + y * sp.diff(e, y) + sp.Rational(k, 2) * e
M = lambda k, e: -sp.I * y * sp.diff(e, x) + y * sp.diff(e, y) - sp.Rational(k, 2) * e
at = lambda e: complex(sp.N(e.subs({x: sp.Rational(3, 7), y: sp.Rational(5, 4)}), 30))
near = lambda p, q: abs(p - q) < 1e-20 + 1e-13 * abs(p)
as_function = lambda e: (lambda u, v: e.subs({x: u, y: v}, simultaneous=True))

base = field(x, y)
ok1 = True
for g in ((1, 1, 0, 1), (0, -1, 1, 0), (sp.Rational(3, 2), 1, sp.Rational(1, 2), 1)):
    for k in (-3, -1, 0, 1, 2):
        ok1 &= near(at(K(k, slash(field, k, g))), at(slash(as_function(K(k, base)), k + 2, g)))
        ok1 &= near(at(M(k, slash(field, k, g))), at(slash(as_function(M(k, base)), k - 2, g)))
print("1. K and M commute with the moves, between their weights:", ok1)

E = lambda e: e.subs(x, -x)
ok2 = all(sp.simplify(E(K(k, base)) - M(-k, E(base))) == 0 and sp.simplify(E(M(k, base)) - K(-k, E(base))) == 0 for k in (-3, -1, 0, 1, 2))
print("2. the mirror exchanges K_k and M_{-k}:", ok2)
print("3. pairs (k, k + 2) kept by the mirror, k from -9 to 9:", [k for k in range(-9, 10) if {k, k + 2} == {-k, -k - 2}])

s1, s2, s3 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])
print("4. s1 keeps s1, turns s2 (as the mirror turns its coordinate), turns s3:", s1 * s1 * s1 == s1, s1 * s2 * s1 == -s2, s1 * s3 * s1 == -s3)
