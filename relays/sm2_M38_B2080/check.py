#!/usr/bin/env python3
"""M38: B2080, Theorem 1 made again. numpy, sympy. python3 check.py"""
import itertools, numpy as np, sympy as sp
# 1. the space, built: H^2 x R for m > 2, E^2 x R for m = 2. An element is (2x2 or 3x3 matrix on the surface, sign and shift on the line).
def mul(p, q): return p[0] @ q[0], p[1] * q[1], p[2] + p[1] * q[2]
def inv(p): return np.linalg.inv(p[0]), p[1], -p[1] * p[2]
def word(*w):
    o = w[0]
    for q in w[1:]: o = mul(o, q)
    return o
def pw(p, n): return word(*([p] * n)) if n else (np.eye(3), 1, 0.0)
def same(p, q): return np.abs(p[0] - q[0]).max() < 1e-7 * max(1, np.abs(p[0]).max()) and p[1] == q[1] and abs(p[2] - q[2]) < 1e-8
def rot(a): c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
def boost(d): c, s = np.cosh(d), np.sinh(d); return np.array([[c, 0, s], [0, 1, 0], [s, 0, c]])
def shift(a, b): return np.array([[1, 0, a], [0, 1, b], [0, 0, 1.]])
def build(m, d, off, a):
    # T: half-turn about the origin, line turned over. x: an m-th turn about the point at distance d, line shifted by a / m
    mv = shift(d, 0) if m == 2 else boost(d); T = (rot(np.pi), -1, 0.0); x = (mv @ rot(2 * np.pi / m) @ np.linalg.inv(mv), 1, a / m); v = mul(T, x)
    if m == 2: M = shift(0, off) @ np.diag([1., -1, 1]) @ shift(0, -off)                   # any mirror along the shift
    else:                                                                                   # the mirror in the one line that v keeps
        G = np.diag([1., 1, -1]); w, u = np.linalg.eig(v[0]); k = int(np.argmin(np.abs(w - 1))); n = np.real(u[:, k]); n = n / np.sqrt(n @ G @ n); M = np.eye(3) - 2 * np.outer(n, n @ G)
    y = (v[0] @ M, -1, a / 2 - a / m)                       # y = v r^-1, with r the mirror and half the line; r r = x^m
    return T, x, y, v
good = []
for m in range(2, 9):
    for d, off, a in ((1.8, .4, 1.), (2.0, 1.1, 2.3), (2.3, .9, .6)):
        T, x, y, v = build(m, d, off, a); xm = pw(x, m); r = mul(inv(y), v)
        good.append(same(mul(T, T), pw(T, 0)) and same(word(T, x, T), word(y, xm, y, pw(x, m - 1))) and same(word(T, y, T), word(x, y, pw(x, m - 1))) and same(word(inv(y), xm, y), inv(xm)) and same(word(inv(v), xm, v), inv(xm)) and np.allclose(xm[0], np.eye(3), atol=1e-5) and xm[1] == 1 and abs(xm[2] - a) < 1e-9 and same(mul(v, v), mul(y, y)) and r[1] == 1)
print("1. the letters hold on an explicit space, for m = 2..8 and three sizes each, and x^m is the shift along the line:", all(good), len(good))
# 2. who can stand on a surface times a line. Signs of T, x, r: on the line's direction eps = (-, +, +), sense of the surface = (+, +, -)
eps, sen, one = {"T": -1, "x": 1, "r": 1}, {"T": 1, "x": 1, "r": -1}, {"T": 1, "x": 1, "r": 1}; prod = lambda *c: {k: int(np.prod([q[k] for q in c])) for k in "Txr"}
def h01(c, m):                                              # H^0 and H^1 of < T, x, r | T^2, x^m, r^2, [T x, r] > with the sign c, by cocycles
    t, X, r = sp.symbols("t X r"); C = {"T": (c["T"], t), "x": (c["x"], X), "r": (c["r"], r)}
    def val(w):
        s, o = 1, 0
        for k in w: o += s * C[k][1]; s *= C[k][0]
        return o
    a, b = val(["T", "x", "r"]), val(["r", "T", "x"]); M = sp.Matrix([[sp.diff(e, z) for z in (t, X, r)] for e in (val("TT"), val("x" * m), val("rr"), a - b)]); z1 = 3 - M.rank(); triv = all(v == 1 for v in c.values()); return int(triv), z1 - (0 if triv else 1)
for m in (3, 4, 5, 6):
    out = {}
    out["line direction, degrees (surface, line)"] = {(p, q): (h01(prod(eps, *([sen] if p == 2 else []), *([eps] if q else [])), m)[0 if p != 1 else 1]) for p in (0, 1, 2) for q in (0, 1)}
    out["surface direction, from harmonic one-forms (skipped on the page)"] = {q: h01(eps if q else one, m)[1] for q in (0, 1)}
    out["measure of the surface; its quarter-turn J"] = {q: (h01(eps if q else one, m)[0], h01(prod(sen, *([eps] if q else [])), m)[0]) for q in (0, 1)}
    # quadratic differentials: w^(-1) allowed at a turn when the sign there is +, w^(-1/2) when it is - at a half-turn; the orders must sum to -4
    room = {q: sp.Integer(4) * -1 + (2 * (sp.Rational(1) if q == 0 else sp.Rational(1, 2)) + 2) for q in (0, 1)}; out["quadratic differentials"] = {q: (int(room[q]) + 1 if room[q] >= 0 else 0) for q in (0, 1)}
    if m in (3, 6): print("2. m = %d:" % m, out)
# 3. the crystal: constants kept by all sign changes, by degree
for deg in range(4):
    print("3. m = 2, degree %d:" % deg, sum(all((s[i] * np.prod([s[j] for j in f])) == 1 for s in itertools.product((1, -1), repeat=3)) for i in range(3) for f in itertools.combinations(range(3), deg)), end="; ")
print()
# 4. the energy of the plain shifts at fixed volume: sum over n of 1/|n L|^7, edges (u, w, 1/(u w))
R = 14; n = np.array([p for p in itertools.product(range(-R, R + 1), repeat=3) if any(p)]); f = lambda u, w: (((n * np.array([u, w, 1 / (u * w)])) ** 2).sum(1) ** -3.5).sum(); g = [(f(u, w), round(u, 2), round(w, 2)) for u in np.geomspace(.6, 1.7, 23) for w in np.geomspace(.6, 1.7, 23)]
print("4. the least of the sum at edges near", min(g)[1:], "; at the cube %.6f, against %.6f at (1.1, 1, 1/1.1)" % (f(1, 1), f(1.1, 1)))
# 5. Theorem 1b by counting homomorphisms: the history done twice is nothing, against the two pieces along a torus
from itertools import permutations
def count(a, b, n):
    G = list(permutations(range(n))); m_ = lambda p, q: tuple(p[i] for i in q)
    def iv(p):
        o = [0] * n
        for i, k in enumerate(p): o[k] = i
        return tuple(o)
    def p_(p, k):
        o = tuple(range(n)); p = p if k >= 0 else iv(p)
        for _ in range(abs(k)): o = m_(o, p)
        return o
    def phi(x, y): w = m_(y, p_(x, a)); wb = p_(w, b); return m_(m_(w, x), wb), m_(x, wb)
    c1 = c2 = both = 0
    for x in G:
        for y in G:
            A = phi(*phi(x, y)) == (x, y); w = m_(y, p_(x, a)); U = p_(x, a + 1); W = p_(w, b + 1); B = p_(m_(x, W), a + 1) == U and p_(m_(iv(w), U), b + 1) == iv(W); c1 += A; c2 += B; both += A and B
    return c1, c2, both
print("5. Theorem 1b, homomorphisms to the permutations of 4 and 5 (twice is nothing, the two pieces, both at once):", {(a, b): (count(a, b, 4), count(a, b, 5)) for a, b in ((2, 2), (2, 3), (3, 4))})
