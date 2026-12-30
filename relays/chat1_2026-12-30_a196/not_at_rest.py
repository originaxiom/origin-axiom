#!/usr/bin/env python3
"""M202, after the cold reading: does the wall need rest? A curved history of size L(t) beside four directions at rest, in seven.
(1) What light sees along the history, from the metric -dt^2 + dx^2 + L(t)^2 h, h evenly curved -1. Expected 2(L'^2 - 1 - L L'')/L^2, that is
    -2 (ln L)'' - 2/L^2. So nothing below nothing asks (ln L)'' <= -1/L^2 at all times.
(2) Then what can the size do? With p = L', the condition is L p' <= p^2 - 1. Expected: once p < 1 it falls to nothing in a finite time; at rest
    within (pi/2) L at the most; only p >= 1 for ever does not fall. Tried on the edge (L p' = p^2 - 1) and by a proof in the relay.
(3) How the strength of a force in the four then runs, if it is shared out over the history: L^-3; with gravity's strength held fixed, in the time T
    of that frame. Expected: age^-3 and T^(-6/5)."""
import sympy as sp
t = sp.symbols('t', positive=True); x = sp.symbols('x1:4'); a, b, c = sp.symbols('a b c', positive=True); L = sp.Function('L')(t)
X = [t, *x, a, b, c]; g = sp.diag(-1, 1, 1, 1, *[L**2/c**2]*3); gi = g.inv(); R = range(7)
G = [[[gi[i, i]*(sp.diff(g[i, j], X[k]) + sp.diff(g[i, k], X[j]) - sp.diff(g[j, k], X[i]))/2 for k in R] for j in R] for i in R]
ric = lambda j, k: sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) + sum(G[i][i][l]*G[l][j][k] - G[i][k][l]*G[l][j][i] for l in R) for i in R)
seen = sp.simplify(ric(0, 0) + ric(4, 4)*c**2/L**2); d1, d2 = sp.diff(L, t), sp.diff(L, t, 2)
print("(1)", sp.simplify(seen - 2*(d1**2 - 1 - L*d2)/L**2) == 0, sp.simplify(seen + 2*sp.diff(sp.log(L), t, 2) + 2/L**2) == 0)
k = sp.symbols('k', positive=True)
for f in (t, sp.sin(k*t)/k, sp.sinh(k*t)/k): print("(2) on the edge:", f, sp.simplify(sp.diff(f, t)**2 - 1 - f*sp.diff(f, t, 2)) == 0)
def fall(p0, extra=0.0, h=1e-4):
    L0, p, s = 1.0, p0, 0.0
    while L0 > 1e-3 and s < 50: L0, p, s = L0 + h*p, p + h*((p*p - 1)/L0 - extra), s + h
    return round(s, 3) if L0 <= 1e-3 else "does not fall within 50"
print("    from size 1, by its speed at the start:", {p: fall(p) for p in (0, 0.5, 0.9, 0.99, 1.0, 1.5)}, "| with more weight:", {p: fall(p, 0.2) for p in (0, 0.9)}, "| pi/2 =", round(float(sp.pi/2), 3))
T = sp.integrate(sp.sqrt(t**3), t); print("(3) in the seven's units: age^-3; with gravity fixed T ~", T, "-> strength ~ T^", sp.Rational(-3)/sp.Rational(5, 2))
