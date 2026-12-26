#!/usr/bin/env python3
"""M168 after its referee. Exact. 1. The three kinds with a strength among the fields as well: signs at the points. 2. The closed rule for every
order against the first program. 3. N plain fields on three ticks, the tick as a symmetry with any turn of the letters by thirds."""
import importlib.util, io, contextlib, os
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
import sympy as sp
spec = importlib.util.spec_from_file_location("c", os.path.join(os.path.dirname(os.path.abspath(__file__)), "crease.py")); m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
c, f = (2, 2, 2, 0, 0), [Fr(-4, 3)] * 3 + [Fr(2)] * 2
for d, g in ((0, Fr(0)), (2, Fr(2, 3)), (4, Fr(-2, 3))):
    w = (Fr(d, 3) - g) % 2; t = [1 if (f[j] - Fr(c[j], 3)) % 2 == 0 else -1 for j in range(5)]
    print("kind", d, "own way round", g, "own sign", {Fr(0): 1, Fr(1): -1}[w], "spread out", [k for k, S in m.NAMES.items() if m.hand(3, c, d, S)],
          "| together", {k: {Fr(0): 1, Fr(1): -1}[w] * sp.prod([t[j] for j in S]) for k, S in m.NAMES.items()})
def rule(n, s):                                   # three letters 2s, two -3s; the kinds asked for, None if a kind is asked with both hands
    N = 2 * n; K = {(-4 * s) % N, s % N, (6 * s) % N, (2 * s) % N, (-3 * s) % N}
    if any((a + n) % N in K for a in K): return None
    return len(K)
bad = 0; tab = {}
for n in range(1, 13):
    for s in range(2 * n):
        c = (2 * s % (2 * n),) * 3 + (-3 * s % (2 * n),) * 2
        if c[0] == c[3]: continue
        _, g = m.asked(n, c); have = None if not g else min(sum(1 for z in w if z) for w in g)
        bad += have != rule(n, s); tab.setdefault(n, set()).add(have)
print("rule against program, orders to 12: mismatches", bad, tab)
far = {}
for n in range(1, 201):
    v = {rule(n, s) for s in range(2 * n) if (5 * s) % (2 * n)}; far.setdefault(tuple(sorted(x for x in v if x)), []).append(n)
print("orders to 200:", {k: (v[:12], "...") if len(v) > 12 else v for k, v in far.items()})
ways = [c for c in combinations_with_replacement((0, 2, 4), 5) if sum(c) % 6 == 0 and len(set(c)) > 1]
print("turns of the letters by thirds, not all alike:", len(ways), "; all ask the three kinds equally often:",
      all([sorted(map(abs, w)) for w in m.asked(3, c)[1]] == [[1, 1, 1]] for c in ways))
