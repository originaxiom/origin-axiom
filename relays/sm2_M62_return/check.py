#!/usr/bin/env python3
"""M62: three small checks of B2109. mpmath. python3 check.py"""
import mpmath as mp
mp.mp.dps = 30
# 1. Theorem 1 (c), (d): N(r) = 2/pi arctan(1/sinh r). Harmonic off c; slope at c; and the size of N x (length of the line at distance r, per unit of c)
N = lambda r: 2 / mp.pi * mp.atan(1 / mp.sinh(r)); lap = lambda r: mp.diff(N, r, 2) + mp.tanh(r) * mp.diff(N, r)
print("1. Laplace N at r = 0.3, 1, 3 below 1e-12:", all(abs(lap(mp.mpf(x))) < 1e-12 for x in (.3, 1, 3)), "; slope at c times pi/2: %s" % mp.nstr(mp.diff(N, mp.mpf("1e-12")) * mp.pi / 2, 6))
print("   N(r) cosh r at r = 2, 5, 10: %s ; so the integral of |u| N over the unrolled surface grows like r and does not converge by itself; edge term - N'(r) cosh r at the same: %s" % ([mp.nstr(N(r) * mp.cosh(r), 6) for r in (2, 5, 10)], [mp.nstr(-mp.diff(N, r) * mp.cosh(r), 6) for r in (2, 5, 10)]))
# 2. Theorem 2 (c): the folding, in letters
import sympy as sp
L, m = sp.symbols("L m"); T = lambda am, m_: am * (L + m_ * (m_ + 1)) / (m_ + 1); a = sp.Integer(1); before = a * (L + (m - 1) * m) / (L + (m - 2) * (m - 1))
print("2. T(m) - T(m-2) - 2 L a(m)/(1 - m m) =", sp.simplify(T(a, m) - T(before, m - 2) - 2 * L * a / (1 - m ** 2)), "; T(k-2) for a form, L = -k(k-1):", sp.simplify((T(before, m - 2)).subs(L, -m * (m - 1))))
# 3. the waves that go into the hole: a box of width log((m + 1)/2) from L = 1/4 on, against main's numbers
main = {5: .2485, 6: .3103, 7: .3709, 8: .4287, 9: .4833, 10: .5347}; f = lambda m: 2 / (.25 + (mp.pi / mp.log((m + 1) / mp.mpf(2))) ** 2)
print("3. runs of up to m: main / the box:", {k: (v, round(float(f(k)), 4)) for k, v in main.items()}, "; a step of 0.35 begins to run off at m about", int(mp.findroot(lambda x: 0.35 * (1 + f(x)) - 2, 3000)))
