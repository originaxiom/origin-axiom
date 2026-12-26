#!/usr/bin/env python3
"""M168, after the first run: orders nine to fourteen, only the partings 3+2; and which states share a kind in the ways that stand."""
import importlib.util, io, contextlib, os
from itertools import combinations_with_replacement
from collections import Counter
spec = importlib.util.spec_from_file_location("c", os.path.join(os.path.dirname(os.path.abspath(__file__)), "crease.py")); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
for n in (3, 6, 7, 8, 9, 10, 11, 12, 13, 14):
    out = Counter(); eg = {}
    for a in range(2 * n):
        for b in range(2 * n):
            if a == b or (3 * a + 2 * b) % (2 * n): continue
            c = (a, a, a, b, b); s, g = m.asked(n, c); k = "no way" if not g else tuple(sorted(sum(1 for z in w if z) for w in g))
            out[k] += 1; eg.setdefault(k, c)
    d = {}
    for k, c in eg.items():
        if k != "no way": d[k] = [[N for N, S in m.NAMES.items() if m.hand(n, c, e, S)] for e in range(n) if any(m.hand(n, c, e, S) for S in m.ev if S)]
    print(n, dict(out), d)
