#!/usr/bin/env python3
"""W-G1, post hoc 4 (committed before it runs), for the card's second question.
1. |G / G'|, so that the characters tried in wg1_home.py are all of them (expected 4).
2. The determinants of the two even fives and of the odd one, as triples in eighths of a turn: how many circles are needed beside SU(5)^3.
3. The mean of |chi_F|^2 |chi_K|^2 for pairs, and of |chi_F|^4: a five of SU(5) seen as a group gives 2 for the second; a real one 3.
    python3 relays/chat1_2026-12-23_wg1/wg1_posthoc4.py
"""
import contextlib
import io
import sys

import numpy as np

sys.dont_write_bytecode = True
import wg1_home as H

with contextlib.redirect_stdout(io.StringIO()):
    import wg1_posthoc as P

G, _, _ = H.group(P.gens)
inv = lambda g: (lambda q: (tuple(q), tuple((-g[1][q[j]]) % 8 for j in range(16))))(sorted(range(16), key=lambda i: g[0][i]))
A, B = P.gens
c = H.mul(H.mul(A, B), H.mul(inv(A), inv(B)))
N, todo, gens = {(tuple(range(16)), (0,) * 16)}, [(tuple(range(16)), (0,) * 16)], [c]
while True:                                                                  # the normal closure of the commutator
    for g in todo:
        for h in gens:
            x = H.mul(g, h)
            if x not in N:
                N.add(x)
                todo.append(x)
    new = [y for h in gens for t in (A, B, inv(A), inv(B)) for y in [H.mul(H.mul(t, h), inv(t))] if y not in N]
    if not new:
        break
    gens.append(new[0])
    N, todo = {(tuple(range(16)), (0,) * 16)}, [(tuple(range(16)), (0,) * 16)]
print("1. |G| = %d, |G'| = %d, quotient %d" % (len(G), len(N), len(G) // len(N)))
F = [tuple(f) for f in P.fives]
ang = lambda z: int(round(np.angle(z) / (2 * np.pi) * 8)) % 8
print("2. determinants (even, even, odd):", sorted({tuple(ang(H.det(H.part(g, f))) for f in F) for g in G}))
X = [abs(np.array([H.tr(H.part(g, f)) for g in G])) ** 2 for f in F]
print("3. mean of |chi|^4:", [round(float(np.mean(x ** 2)), 6) for x in X], "; of |chi_F|^2 |chi_K|^2 for pairs:", [round(float(np.mean(X[i] * X[j])), 6) for i, j in ((0, 1), (0, 2), (1, 2))])
