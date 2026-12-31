"""EXPECT_DOES_IT_GO_THERE_BY_ITSELF.md. The energy by the size L: V = L^-6 (F L^3 + a L + c L^-4 + d L^-q + P(L)); F fitted so that V = 0 where V' = 0; P = - k ((l / L)^3 - 1)^2 / L^4 for L < l, the pair.
Is there a valley (V'' > 0) where the pair is there? By lot.  python3 does_it_go_there.py      --push: with d > 0, a push by a higher power q (control: there must be valleys)"""
import sys
import numpy as np
import sympy as sp
PUSH = "--push" in sys.argv; L, F, a, c, d, q, k, y = sp.symbols("L F a c d q k y", positive=True)
P = -k * (y / L ** 3 - 1) ** 2 / L ** 4; V = (F * L ** 3 + a * L + c / L ** 4 + d / L ** q + P) / L ** 6; at = lambda e: e.subs(L, 1); fit = sp.solve([at(V), at(sp.diff(V, L))], [F, c], dict=True)[0]; bend = sp.expand(sp.simplify(at(sp.diff(V, L, 2)).subs(fit)))
if not PUSH: assert sp.expand(bend.subs(d, 0) - (-10 * a - 6 * k * y * (13 * y - 10))) == 0; print("at rest and with the four flat the bend is", sp.factor(bend.subs(d, 0) + 10 * a), "- 10 a")
f = sp.lambdify((a, k, y, d, q), bend); fc = sp.lambdify((a, k, y, d, q), fit[c]); rng = np.random.default_rng(3); n = 200000; lot = lambda: 10 ** rng.uniform(-3, 3, n)
A, K, x = lot(), lot(), 10 ** rng.uniform(-4, 0, n); Y = 1 + x; Q = rng.uniform(5, 12, n); D = lot() if PUSH else 0 * x; b = f(A, K, Y, D, Q); v = b > 0                                      # y - 1 = the strength above the border, in parts of it
print("%d by lot%s: valleys where the pair is there: %d" % (n, " with a push by a higher power" if PUSH else "", v.sum()))
if PUSH:
    for lo, hi in ((1e-4, 1e-3), (1e-3, 1e-2), (1e-2, 1e-1), (1e-1, 1)): m = (x >= lo) & (x < hi); print("  strength above the border by %g to %g: %.3f of the cases are valleys" % (lo, hi, v[m].mean()))
sys.exit(0 if v.any() == PUSH else 1)
