#!/usr/bin/env python3
"""M199: my own look at the wall, after EXPECT.md and after reading B2134.
(1) A light ray along the history in the whole e^(2A)(-dt^2 + dy^2 + g): its curving is Ric_g(v,v) + 5 f''/f, f = e^(-A).
    Tried with exact numbers for a function A drawn by chance and an evenly curved g, by the whole's own curving.
    Expected: equal. So on ANY closed straight way f comes back, has a largest value, and there Ric_g(v,v) >= 0 is asked.
    Closed is not needed; one way round is, and it may miss the special points.
(2) Rest and valley for the size, f(L) = K + sum c_p L^-p with K fitted (four flat). For a curved history c_2 = a > 0, for a
    flat one c_2 = 0. With what goes round, c_7 < 0, alone; and with one thing that pushes, c_q > 0, q > 7.
    Expected: alone: curved a top, flat no rest at all. With the pusher: both can have a valley. So by loops the two are
    level, but for the flat one's two lengths more."""
import sympy as sp, random
from fractions import Fraction as F
random.seed(199)
t, y1, y2, y3, a, b, c = X = sp.symbols('t y1 y2 y3 a b c'); n = 7
r = lambda: sp.Rational(random.randint(-5, 5), random.randint(2, 7))
A = r()*a + r()*b + r()*c + r()*a*b + r()*b*b + r()*c*c + r()*a*a + r()*b*c + r()*a*c
g3 = 1 / c**2                                            # evenly curved, -1
bar = [-1, 1, 1, 1, g3, g3, g3]; g = sp.diag(*[sp.exp(2*A)*m for m in bar]); gi = g.inv(); R = range(n)
G = [[[sum(gi[i, d]*(sp.diff(g[d, j], X[k]) + sp.diff(g[d, k], X[j]) - sp.diff(g[j, k], X[d])) for d in [i])/2 for k in R] for j in R] for i in R]
def ric(j, k):
    return sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) + sum(G[i][i][l]*G[l][j][k] - G[i][k][l]*G[l][j][i] for l in R) for i in R)
at = {a: sp.Rational(1, 3), b: sp.Rational(-2, 5), c: sp.Rational(7, 4)}
v = [r() for _ in range(3)]; size = sp.sqrt(sum(x*x for x in v)*g3)          # light: dt = size, along v
whole = ric(0, 0)*size**2 + sum(ric(4+i, 4+j)*v[i]*v[j] for i in range(3) for j in range(3)) + 2*size*sum(ric(0, 4+i)*v[i] for i in range(3))
f = sp.exp(-A); V = X[4:]; h = sp.diag(g3, g3, g3); hi = h.inv()
Gam = [[[sum(hi[i, d]*(sp.diff(h[d, j], V[k]) + sp.diff(h[d, k], V[j]) - sp.diff(h[j, k], V[d])) for d in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
hess = sum((sp.diff(f, V[i], V[j]) - sum(Gam[l][i][j]*sp.diff(f, V[l]) for l in range(3)))*v[i]*v[j] for i in range(3) for j in range(3))
formula = -2*size**2 + 5*hess/f
print("(1) the whole's curving along the ray:", sp.simplify(whole.subs(at)), " formula:", sp.simplify(formula.subs(at)))
def rest(cs):
    """cs: {p: c_p}; sizes L > 0 with f' = 0 (K fits f = 0), and the sign of f''"""
    L = sp.symbols('L', positive=True); s = sum(sp.Rational(v)*L**-p for p, v in cs.items()); q = max(cs) + 1
    num = sp.Poly(sp.expand(sp.diff(s, L)*L**q), L); out = []
    for z in num.nroots(n=20):
        if abs(sp.im(z)) < 1e-12 and sp.re(z) > 0: out.append((round(float(sp.re(z)), 3), "valley" if sp.diff(s, L, 2).subs(L, sp.re(z)) > 0 else "top"))
    return out or "no rest"
print("(2) sizes of rest, with the constant fitted so that the four are flat")
for name, a2 in (("curved", 6), ("flat", 0)):
    print(f"  {name}: what goes round alone, below nothing:", rest({2: a2, 7: -1}), "| above nothing:", rest({2: a2, 7: 1}))
    for q in (9, 12): print(f"  {name}: with one that pushes (power {q}):", rest({2: a2, 7: -1, q: F(1, 100)}))
