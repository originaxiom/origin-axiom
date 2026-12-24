#!/usr/bin/env python3
"""After the referee of A160: own check of what changes the text. Exact, standard library; takes functions from two of this
seat's scripts by reading them, not by running their reports."""
import os, io, contextlib, runpy
from fractions import Fraction as F
from itertools import product
from math import gcd, cos, radians
here = os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()):
    A = runpy.run_path(os.path.join(here, "..", "chat1_2026-12-24_a159", "family.py"))
    try: E = runpy.run_path(os.path.join(here, "every_size.py"))
    except SystemExit: pass
braid, inv, W, same = A["braid"], A["inv"], A["W"], A["same"]; a, b = A["a"], A["b"]
# 1. the swap on the braid group: undo every crossing (i), then conjugate
i = lambda w: [-g for g in w]                                             # s_k -> s_k^-1, a map of the braid group
find = lambda x: next((k for k, v in W.items() if same(x, v)), None)
print("undoing every crossing sends a, b to", find(i(a)), find(i(b)))
hit = None
short = [""] + list(W)
for n in range(0, 6):
    for g in product((1, 2, 3, -1, -2, -3), repeat=n):
        g = list(g); x, y = i(g + a + inv(g)), i(g + b + inv(g))
        fx = find(x); fy = find(y) if fx else None
        if fx and fy and sum((c == "a") - (c == "A") for c in fx) == 0 and sum((c == "b") - (c == "B") for c in fx) in (1,) \
           and sum((c == "a") - (c == "A") for c in fy) == 1 and sum((c == "b") - (c == "B") for c in fy) == 0:
            for u in short:                                               # up to an inner map: u (.) u^-1
                uw = W[u] if u else []
                if same(uw + b + inv(uw), x) and same(uw + a + inv(uw), y): hit = (g, fx, fy, u or "nothing"); break
        if hit: break
    if hit: break
print("the swap = undoing after conjugating by", hit[0], ": a ->", hit[1], ", b ->", hit[2], "; conjugated by", hit[3])
# 2. diag(t^2, t, 1) carries s_k(t)^-1 to s_k(1/t), so undoing turns t into 1/t
def S(t):
    o, z = F(1), F(0)
    return [[[-t, o, z], [z, o, z], [z, z, o]], [[o, z, z], [t, -t, o], [z, z, o]], [[o, z, z], [z, o, z], [z, t, -t]]]
mul = lambda X, Y: [[sum(X[r][k] * Y[k][c] for k in range(3)) for c in range(3)] for r in range(3)]
ok = True
for t in [F(p, q) for p in range(1, 12) for q in (1, 5)]:
    d = [t * t, t, F(1)]
    for X, Y in zip(S(t), S(1 / t)): ok &= mul([[d[r] * Y0 * 0 + (d[r] if r == c else 0) for c, Y0 in enumerate(range(3))] for r in range(3)], [[F(int(r == c)) for c in range(3)] for r in range(3)]) and \
        mul([[(1 / d[r]) * Y[r][c] * d[c] for c in range(3)] for r in range(3)], X) == [[F(int(r == c)) for c in range(3)] for r in range(3)]
print("s_k(1/t) carried by diag(t^2, t, 1) is s_k(t)^-1, at 22 rational t:", ok)
# 3. one end, several readings
for th in ((20, 40, 80), (10, 50, 70)):
    print("8 x 8 at angles", th, "| end-loop angle 6 x, up to sign:", [min(6 * x % 360, -6 * x % 360) for x in th],
          "| trace of a:", [round((1 - 2 * cos(radians(x))) ** 2 - 1, 4) for x in th])
# 4. outcomes counted as points, and as orbits under the swap
pts = {n: [k for k in range(n) if gcd(k, n) == 1] if n > 1 else [0] for n in range(1, 13)}
print("size: kept by the swap itself / pairs it exchanges:", {n: (sum((2 * k) % n == 0 for k in v), sum((2 * k) % n != 0 for k in v) // 2) for n, v in pts.items()})
