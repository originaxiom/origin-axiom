"""M127, hostile, on B2110: my own check of the theorem, of what a compact push weighs, of a push put into the counting, of a rule asked three times, of two weights on one way, and of section 3.
Radial things on the evenly curved plane.   python3 push_attacked.py          --control: one factor is changed and the checks have to fail"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as C
BAD = "--control" in sys.argv
def grid(far=16., n=360, parts=((0, 1.5), (1.5, 5.), (5., 16.))):
    """pieces of Chebyshev points; returns points, the matrix of the change and the weights of a sum"""
    out = []
    for a, b in parts:
        k = np.arange(n // len(parts) + 1); x = np.cos(np.pi * k / k[-1])[::-1]; c = np.where((k == 0) | (k == k[-1]), 2., 1.) * (-1.) ** k; X = np.tile(x, (len(k), 1)).T; dX = X - X.T + np.eye(len(k)); D = np.outer(c, 1 / c) / dX; D -= np.diag(D.sum(1)); s = (b - a) / 2; g, w = np.polynomial.legendre.leggauss(len(k)); V = C.chebvander(x, len(k) - 1); W = np.linalg.solve(V.T, C.chebvander(g, len(k) - 1).T @ w)
        out.append((a + (x + 1) * s, D / s, W * s))
    return out
G = grid(); R = np.concatenate([g[0] for g in G]); N = [len(g[0]) for g in G]; OFF = np.cumsum([0] + N); W = np.concatenate([g[2] for g in G]) * np.sinh(R) * 2 * np.pi
DD = np.zeros((len(R), len(R)))
for i, g in enumerate(G): DD[OFF[i]:OFF[i + 1], OFF[i]:OFF[i + 1]] = g[1]
with np.errstate(divide="ignore"): LAP = DD @ DD + np.where(R > 1e-12, 1 / np.tanh(np.maximum(R, 1e-300)), 0.)[:, None] * DD
def solve(m, f):
    """(Laplace - m) v = f, at rest in the middle, dying out, smooth where the pieces meet"""
    A = LAP - m * np.eye(len(R)); b = f.copy(); s = .5 + np.sqrt(.25 + m + 0j)
    A = A.astype(complex); b = b.astype(complex); A[0] = DD[0]; b[0] = 0; A[-1] = DD[-1] + s * np.eye(len(R))[-1]; b[-1] = 0
    for i in (1, 2): p, q = OFF[i] - 1, OFF[i]; A[p] = 0; A[p, p] = 1; A[p, q] = -1; b[p] = 0; A[q] = DD[p] - DD[q]; b[q] = 0
    return np.linalg.solve(A, b)
def val(v, r):
    """a value between the points (the barycentric formula)"""
    r = np.atleast_1d(np.asarray(r, float)); out = np.zeros(r.shape); which = np.minimum(np.searchsorted([1.5, 5.], r), 2)
    for i, (x, _, _) in enumerate(G):
        k = (which == i) & (r <= R[-1]); c = (-1.) ** np.arange(len(x)); c[0] /= 2; c[-1] /= 2; d = r[k][:, None] - x; hit = np.abs(d) < 1e-13; d[hit] = 1.; q = c / d; y = (q @ v[OFF[i]:OFF[i + 1]]) / q.sum(1); h = hit.any(1); y[h] = v[OFF[i] + hit[h].argmax(1)]; out[k] = y
    return out
bump = lambda r, a=1.5, k=4: np.where(r < a, (1 - np.minimum(r / a, 1) ** 2) ** k, 0.)
def along(v, b): s, w = np.polynomial.legendre.leggauss(700); s = s * 12; return (w * 12 * val(v, np.arccosh(np.cosh(b) * np.cosh(s)))).sum()
def met(v, b):
    """what the ways that pass the places give back to the way at the distance b"""
    x, w = np.polynomial.legendre.leggauss(300); out = 0.
    for lo, hi in ((0, 1.5), (1.5, 5), (5, 13)): r = lo + (x + 1) * (hi - lo) / 2; t = (np.arange(900) + .5) * np.pi / 450; sd = np.cosh(b) * np.sinh(r)[:, None] * np.cos(t) - np.sinh(b) * np.cosh(r)[:, None]; out -= (w * (hi - lo) / 2 * np.sinh(r) * val(v, r) * np.arctan2(1., abs(sd)).sum(1) * np.pi / 450).sum()
    return out
P = bump(R); u = solve(2., LAP @ P).real; bent = -(LAP @ u) + 2 * u; f = lambda v: " ".join("%+.4f" % x for x in v); at = (.5, 1., 1.4, 2., 3.); ok = []
print("1. the page's push, on the sizes: at the distances", at); print("   curving off by      ", f(val(bent, at))); print("   minus Laplace(push) ", f(val(-(LAP @ P), at))); ok.append(np.abs(val(bent + LAP @ P, at)).max() < 4e-4)
print("   all its sources added up: %+.1e, of %.3f and %.3f; the surface is as large as before: %+.1e" % ((W * -(LAP @ P)).sum(), (W * np.maximum(-(LAP @ P), 0)).sum(), (W * np.minimum(-(LAP @ P), 0)).sum(), (W * 2 * u).sum())); ok.append(abs((W * (LAP @ P)).sum()) < 1e-6)
T = -.5 * bump(R); q = 1. if BAD else 2.; u = solve(2., q * T).real; bent = -(LAP @ u) + 2 * u
print("2. the push in the counting: a way that passes the place counts more there by p = %s ..." % f(val(-T, at))); print("   curving off by      ", f(val(bent, at)), "| twice p", f(val(-2 * T, at))); ok.append(np.abs(val(bent + 2 * T, at)).max() < 4e-4)
for b in (0., .7, 1.8): a, c = along(u, b), met(u + T, b); print("   the way at %.1f: its size is off by %+.6f, and those who meet it say %+.6f" % (b, a, c)); ok.append(abs(a - c) < 3e-4)
weight = (W * -2 * T).sum(); print("   weight, all of it: %.5f; the surface has grown by %.5f" % (weight, (W * 2 * u).sum())); ok.append(abs((W * 2 * u).sum() - weight) < 1e-3)
Q1 = lambda r: np.cosh(r) * np.log(1 / np.tanh(r / 2)) - 1; g, wg = np.polynomial.legendre.leggauss(200); I = lambda x: ((lambda t: (wg * t * x * Q1(x * t ** 2)).sum())((g + 1) / 2)); print("   the weight M at one point, u = M/2pi (cosh r log coth(r/2) - 1): of the angle round it is missing, over M, at the distances .2, 1, 4:", " ".join("%.6f" % (I(x) / np.tanh(x) - Q1(x)) for x in (.2, 1., 4.))); ok.append(abs(I(1.) / np.tanh(1.) - Q1(1.) - 1) < 1e-4)
# 3. the rule asked three times before one answers, and then the push on the size as in 1.: Laplace w1 = 2 u, Laplace w2 = 2 w1, Laplace w3 = 2 w2, u = w3 + P
n = len(R); A = np.zeros((3 * n, 3 * n)); rhs = np.zeros(3 * n); B = LAP.copy(); inner = np.ones(n, bool)
B[0] = DD[0]; B[-1] = DD[-1]; B[-1, -1] += 1; inner[[0, n - 1]] = False
for i in (1, 2): p, q = OFF[i] - 1, OFF[i]; B[p] = 0; B[p, p] = 1; B[p, q] = -1; B[q] = DD[p] - DD[q]; inner[[p, q]] = False
J = np.diag(inner * 2.)
for i in range(3): A[i * n:(i + 1) * n, i * n:(i + 1) * n] = B
A[:n, 2 * n:] = -J; rhs[:n] = J @ P; A[n:2 * n, :n] = -J; A[2 * n:, n:2 * n] = -J; w1, w2, w3 = np.split(np.linalg.solve(A, rhs), 3); three = -(2 * w2 + LAP @ P) + 2 * (w3 + P)
print("3. the rule asked three times: curving off by", f(val(three, at)), "| minus Laplace(push)", f(val(-(LAP @ P), at))); ok.append(abs(val(three, 2.)[0]) > .02)
# 4. two weights on one way: how fast neighbours part, U' + U^2 = - K, with K = -1 + e k; the toll of the way is the sum of U - 1
def toll(k, e, n=40000, L=14.):
    s = np.linspace(-L, L, n + 1); h = s[1] - s[0]; U = 1.; t = 0.; F = lambda s, U: 1 - e * k(s) - U * U
    for x in s[:-1]: a = F(x, U); b = F(x + h / 2, U + h * a / 2); c = F(x + h / 2, U + h * b / 2); d = F(x + h, U + h * c); V = U + h * (a + 2 * b + 2 * c + d) / 6; t += h * ((U + V) / 2 - 1); U = V
    return t
one = lambda s: np.exp(-(s + .5) ** 2 / .02) / np.sqrt(.02 * np.pi); two = lambda s: np.exp(-(s - .5) ** 2 / .02) / np.sqrt(.02 * np.pi); print("4. two weights on one way, one apart: together less each by itself, over e x e:", " ".join("e=%.2f: %+.4f" % (e, (toll(lambda s: one(s) + two(s), e) - toll(one, e) - toll(two, e)) / e ** 2) for e in (.2, .1, .05)), "(by hand -1/4 exp(-2 + .04) = %.4f)" % (-.25 * np.exp(-1.96)))
print("   and one by itself, over e: %+.4f %+.4f (by hand -1/2)" % (toll(one, .1) / .1, toll(one, .02) / .02)); ok.append(abs((toll(lambda s: one(s) + two(s), .05) - toll(one, .05) - toll(two, .05)) / .0025 + .25 * np.exp(-1.96)) < 3e-3)
# 5. section 3: a flat surface in a space, a round disturbance u around a place at the distance b from it
x, w = np.polynomial.legendre.leggauss(400); r = (x + 1) * .6; wr = w * .6; ub = bump(r, 1.2); c, wc = np.polynomial.legendre.leggauss(400)
for b in (.3, 1.5):
    sd = np.cosh(b) * np.sinh(r)[:, None] * c - np.sinh(b) * np.cosh(r)[:, None]; hit = 1 - abs(sd) / np.sqrt(1 + sd ** 2); lhs = -2 * (2 * np.pi * wr * np.sinh(r) ** 2 * ub * (hit * wc).sum(1)).sum()
    M = lambda t: np.interp(t, r, 4 * np.pi * np.cumsum(wr * np.sinh(r) ** 2 * ub)); rr = np.linspace(1e-3, 16, 60001); g = M(rr) / (4 * np.pi * np.sinh(rr) ** 2); wv = -4 * (np.trapezoid(g, rr) - np.concatenate([[0], np.cumsum((g[1:] + g[:-1]) / 2 * np.diff(rr))])); p = np.linspace(0, 12, 40001); rhs = np.trapezoid(2 * np.pi * np.sinh(p) * np.interp(np.arccosh(np.cosh(b) * np.cosh(p)), rr, wv), p); print("5. a flat surface at %.1f: its size is off by %.5f by who meets it, by %.5f as the sum of w over it, Laplace(w) = 4 u" % (b, lhs, rhs)); ok.append(abs(lhs - rhs) < 4e-3 * abs(lhs) + 1e-4)
print("checks:", " ".join("ok" if o else "NO" for o in ok)); sys.exit(0 if all(ok) else 1)
