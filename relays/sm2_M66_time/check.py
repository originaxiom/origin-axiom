#!/usr/bin/env python3
"""M66. sympy, numpy. python3 check.py"""
import sympy as sp, numpy as np
from scipy.optimize import minimize
# 1. the share of the bendings (k = 2, L = -2) in "how often c is crossed by g": sum over m = 2, 4, .. of a(m)/(1 - m m), a(m+2)/a(m) = (L + m(m+1))/(L + (m+1)(m+2)), times the turns' share 4 of |sin|, over 2 pi, twice the real part
a, s, m = sp.Integer(1), sp.Rational(0), 2; L = -2
for _ in range(4000): s += a / (1 - m * m) if m < 60 else 0; f = float(a) if m >= 60 else 0; a = a * sp.Rational(L + m * (m + 1), L + (m + 1) * (m + 2)) if m < 60 else a; m += 2 if m < 60 else 0
a_, S, m = 1.0, 0.0, 2
for _ in range(2000000): S += a_ / (1 - m * m); a_ *= (L + m * (m + 1)) / (L + (m + 1) * (m + 2)); m += 2
print("1. the sum: %.6f (-3/8 = -0.375); times 4, over 2 pi, times 2: %.6f ; -3/(2 pi) = %.6f" % (S, S * 4 / (2 * np.pi) * 2, -3 / (2 * np.pi)))
# 2. the places of rest on the surface with one handle and one hole, for the tick done twice: a -> a a b, b -> a b. Its two lines for ever are taken from rings far on
def tr(w, x, y, z):
    A = np.array([[x, -1.], [1., 0.]]); t = z / 2 + np.sqrt(z * z / 4 - 1 + 0j); B = np.array([[0, t], [-1 / t, y]], complex); g = {"a": A.astype(complex), "b": B, "A": np.linalg.inv(A).astype(complex), "B": np.linalg.inv(B)}; P = np.eye(2, dtype=complex); q = 0.
    for c in w: P = P @ g[c]; n = abs(P).max(); P = P / n; q += np.log(n)
    return 2 * (np.log(abs(np.trace(P))) + q)               # length of a long ring
sub = lambda w, r: "".join(r[c] for c in w); inv = lambda w: w[::-1].swapcase()
F = {"a": "aab", "b": "ab"}; G = {"a": "aB", "b": "bAb"}                         # G undoes F
def red(w):
    o = []
    for c in w:
        if o and o[-1] == c.swapcase(): o.pop()
        else: o.append(c)
    while len(o) > 1 and o[0] == o[-1].swapcase(): o = o[1:-1]
    return "".join(o)
def ext(r): return {**r, **{k.upper(): inv(v) for k, v in r.items()}}
F, G = ext(F), ext(G); lam = (3 + 5 ** .5) / 2; assert red(sub(sub("a", F), G)) == "a" and red(sub(sub("b", F), G)) == "b"
up, dn = "a", "a"
for _ in range(5): up, dn = red(sub(up, F)), red(sub(dn, G))
def shape(p): x, y = 2 + np.exp(p); d = x * x * y * y - 4 * (x * x + y * y); return x, y, d
def rest(u):
    best = None
    for br in (-1, 1):
        def E(p):
            x, y, d = shape(p)
            if d <= 0: return 1e6 + (-d)
            z = (x * y + br * np.sqrt(d)) / 2; return (np.exp(u / 2) * tr(up, x, y, z) + np.exp(-u / 2) * tr(dn, x, y, z)) / lam ** 5
        for st in ((.3, .3), (1., 0.), (0., 1.), (1.5, 1.5), (2.5, 1.), (1., 2.5)):
            r = minimize(E, st, method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-13, "maxiter": 4000}); x, y, d = shape(r.x); c = (r.fun, x, y, (x * y + br * np.sqrt(max(d, 0))) / 2)
            if best is None or c[0] < best[0]: best = c
    return best
prev = None
for n in range(-1, 2):
    u = 2 * n * np.log(lam); e, x, y, z = rest(u); print("2. proportion e^(%.3f): the place of rest has traces of a, b, ab %.4f %.4f %.4f, and of a a b, a b (what the run makes of a and b) and aab ab: %s" % (u, x, y, z, [round(float(abs(q)), 4) for q in (x * z - y, z, (x * z - y) * z - x)]))
