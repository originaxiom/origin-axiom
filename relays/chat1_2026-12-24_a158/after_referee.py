#!/usr/bin/env python3
"""After the referee: (R9) which T_4 ties give no whole-number count; (R7) reading a > b from b's side on the 8 things;
(R10) what three things generate under T_4's equations. Own code, exact, standard library; reads posthoc.py's functions."""
import io, contextlib, os, runpy
from itertools import product
with contextlib.redirect_stdout(io.StringIO()):
    G = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "posthoc.py"))
ties, in4, poly, cls, w4 = (G[k] for k in ("ties", "in4", "poly", "cls", "w4"))
for k in range(2, 8):
    C = {cls(w) for w in ties(k) if in4(w)}
    whole = [c for c in C if abs(poly(c)[0]) == 1 == abs(poly(c)[-1])]
    n = sorted(len(poly(c)) - 1 for c in whole)
    print(f"length {k}: {len(C)} classes hold in T_4; whole-number records: {n}; none: {len(C) - len(whole)}")
V = [v for v in product(range(3), repeat=2) if v != (0, 0)]
def op(v, w): d = v[0] * w[1] - v[1] * w[0]; return ((w[0] + d * v[0]) % 3, (w[1] + d * v[1]) % 3)
side = lambda a, b: op(b, a)
print("the 8 read from the other side: each row undoable:", all(len({side(a, b) for b in V}) == 8 for a in V),
      "| triples that fail:", sum(side(a, side(b, c)) != side(side(a, b), side(a, c)) for a in V for b in V for c in V), "of 512")
T4 = lambda x, y: x ^ w4[x ^ y]
tr = list(product(range(4), repeat=3)); E = [tuple(t[i] for t in tr) for i in range(3)]; S = set(E)
for x in E:
    for y in list(E):
        for u, v in ((x, y), (y, x)):
            z = tuple(T4(p, q) for p, q in zip(u, v))
            if z not in S: S.add(z); E.append(z)
print("three things under T_4's equations generate", len(E))
