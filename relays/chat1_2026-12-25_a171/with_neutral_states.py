#!/usr/bin/env python3
"""M165: B2075's other way in: as many neutral states of the other hand as take gravity's own part away. T nothing on the five. Exact."""
import importlib.util, io, contextlib, os, sympy as sp
spec = importlib.util.spec_from_file_location("a", os.path.join(os.path.dirname(__file__), "after_referee.py")); a = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(a)
for turning in (False, True):
    w = a.q if turning else 0
    G = {2: [a.el(2), a.p1 + w], 3: [a.el(3)], 4: [a.el(4), a.p2 + a.p1 * w], 5: [a.el(5)], 6: [a.p3 + a.p2 * w]}
    for D in (6, 8, 10):
        n = D // 2 + 1; P = a.anomaly(0, n) - 16 * a.A.get(n, 0)
        B = sp.groebner([a.el(1)] + [g for d, gs in G.items() if d < n for g in gs], *a.V, order="grevlex", domain="QQ")
        r = B.reduce(sp.expand(P))[1]
        print("directions", "may turn " if turning else "stay     ", "D =", D, "with sixteen neutral ones a copy:", "can be taken away" if sp.expand(r) == 0 else "NO")
