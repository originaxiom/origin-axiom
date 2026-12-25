#!/usr/bin/env python3
"""M43: B2087. Closed odd histories L^a1 P L^a2 P ... (an odd number of ticks), no axis. Exact, standard library and sympy. python3 check.py"""
import itertools, sympy as sp
def inv(w): return tuple(-c for c in reversed(w))
def red(w):
    o = []
    for c in w:
        if o and o[-1] == -c: o.pop()
        else: o.append(c)
    return tuple(o)
def app(f, w): return red(tuple(d for c in w for d in (f[c] if c > 0 else inv(f[-c]))))
ID = {1: (1,), 2: (2,)}; Lm = {1: (1,), 2: (2, 1)}; Pm = {1: (2,), 2: (1,)}     # records x = 1, y = 2
def run(a):                                                                       # the free-group map of L^a1 P L^a2 P ...
    f = ID
    for k in a:
        for g in [Lm] * k + [Pm]: f = {i: app(f, g[i]) for i in (1, 2)}
    return f
ab = lambda w: (w.count(1) - w.count(-1), w.count(2) - w.count(-2))
def hist(n):
    for k in (1, 3, 5, 7):
        seen = set()
        for a in itertools.product(range(1, n + 1), repeat=k):
            if sum(a) + k <= n and min(a[i:] + a[:i] for i in range(k)) == a: yield a
def fox(w, chi):                                                                  # value of the cocycle on w, as coefficients of (value on x, value on y)
    s, o = 1, [0, 0]
    for c in w:
        i = abs(c) - 1
        if c > 0: o[i] += s; s *= chi[i]
        else: s *= chi[i]; o[i] -= s
    return o
l = (1, 2, -1, -2); H = list(hist(13)); bad = []; tr = {}
for a in H:
    f = run(a); M = sp.Matrix([ab(f[1]), ab(f[2])]).T; t = M.trace(); tr[a] = t; f2 = {i: app(f, f[i]) for i in (1, 2)}
    b1 = 2 - (M * M - sp.eye(2)).rank(); fl = app(f, l); w = list(fl)
    while w and w[0] == -w[-1]: w = w[1:-1]
    r = tuple(w); alike = any(r[i:] + r[:i] == inv(l) for i in range(4))
    ok = M.det() == -1 and b1 == 0 and alike
    for chi in ((1, -1), (-1, 1), (-1, -1)):
        v = lambda w: sp.prod([chi[abs(c) - 1] for c in w])
        if (v(f[1]), v(f[2])) == chi:                                             # the run keeps the sign: cocycles kept by T T = 1, less the trivial ones; and what T does to what is left
            K = sp.Matrix([[p - q for p, q in zip(fox(f2[i], chi), (int(i == 1), int(i == 2)))] for i in (1, 2)]); Z = K.nullspace(); triv = sp.Matrix([chi[0] - 1, chi[1] - 1]); h = len(Z) - 1; T = sp.Matrix([fox(f[1], chi), fox(f[2], chi)])
            u = next(z for z in Z if sp.Matrix.hstack(z, triv).rank() == 2); d = T * u + u; ok &= h == 1 and sp.Matrix.hstack(d, triv).rank() == 1
    if not ok: bad.append(a)
print("1. %d histories up to 13 letters: determinant -1, no first Betti number on the two-sided space, so 1 + 1 = 2 fixed places; the loop l goes to its opposite; with a sign one step, which T turns round. Exceptions: %s" % (len(H), bad))
print("2. histories of trace 1:", [a for a in H if tr[a] == 1], " trace 5:", [a for a in H if tr[a] == 5], " one tick has trace a, three have abc + a + b + c:", all(tr[a] == (a[0] if len(a) == 1 else a[0] * a[1] * a[2] + sum(a)) for a in H if len(a) in (1, 3)), " least trace at 3, 5, 7 ticks:", [min(tr[a] for a in H if len(a) == k) if any(len(a) == k for a in H) else sum(run((1,) * k)[1].count(1) * 0 for _ in (0,)) or sp.Matrix([ab(run((1,) * k)[1]), ab(run((1,) * k)[2])]).trace() for k in (3, 5, 7)])
# 3. degrees along the history: with a sign u, d, e are degree 0, Q and L degree 2, the light doublet a step, degree 1
deg = {"Q": 2, "L": 2, "u": 0, "d": 0, "e": 0}; let = {"Q": 2, "u": 2, "e": 2, "d": 4, "L": 4}
print("3. three fields, degree along the history (3 is needed) and letters (5, with a scalar of one letter or four):", {x + y: (deg[x] + deg[y] + 1, let[x] + let[y] + s) for x, y, s in (("Q", "u", 1), ("Q", "d", 4), ("L", "e", 4))})
print("   the forces that are gone take u, d, e into Q, L and back; degrees", {x + "-" + y: (deg[x], deg[y]) for x, y in (("Q", "u"), ("Q", "e"), ("L", "d"))}, ": no overlap at any place through a function; the triplet's step would need QQ, QL, ud, ue in degree 2:", {x + y: deg[x] + deg[y] for x, y in (("Q", "Q"), ("Q", "L"), ("u", "d"), ("u", "e"))})
