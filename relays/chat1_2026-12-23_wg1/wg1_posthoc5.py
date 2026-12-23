#!/usr/bin/env python3
"""W-G1, post hoc 5 (after the referee of A139; committed before it runs). The referee: the word A A B alone, in either lift, has a spectrum no
element of Spin(10) x U(1) has. Here by a full list.
  By hand: if all sixteen eigenvalues v, v e_i e_j, v e_i e_j e_k e_l are eighth roots of unity, then v is one, every e_i e_j is one, and
  e_i^2 = (e_i e_j)(e_i e_k)/(e_j e_k) is one; so the e_i are sixteenth roots, all even or all odd powers. That is a finite list.
1. All spectra of Spin(10) x U(1) made of eighth roots, as multiplicities of the eighth roots, up to rotation: their number.
2. A A B in both lifts: is its pattern on the list? And the numbers |tr g|^2, |tr g^2|^2, |tr g^4|^2, with the patterns on the list that share them.
3. For both lifts: how many of the 5120 elements with an eighth-root spectrum fail, and how many have finer eigenvalues; A itself.
    python3 relays/chat1_2026-12-23_wg1/wg1_posthoc5.py
"""
import contextlib
import io
import itertools
import sys

import numpy as np

sys.dont_write_bytecode = True
import wg1_home as H

with contextlib.redirect_stdout(io.StringIO()):
    import wg1_posthoc as P

odd = set(P.d["odd"])
lifts = {"the lift that keeps the wave": P.gens,
         "the other lift": [(g[0], tuple((k + (0 if i in odd else 4)) % 8 for i, k in enumerate(g[1]))) for g in P.gens]}
rot = lambda c: min(tuple(c[(i + t) % 8] for i in range(8)) for t in range(8))
pats = set()
for par in (0, 1):
    for e in itertools.combinations_with_replacement(range(par, 16, 2), 5):
        c = [0] * 8
        for x in [0] + [a + b for a, b in itertools.combinations(e, 2)] + [sum(e) - a for a in e]:
            c[x % 16 // 2] += 1
        pats.add(rot(c))
print("1. patterns of eighth-root spectra of Spin(10) x U(1), up to rotation:", len(pats))
z = np.exp(2j * np.pi * np.arange(8) / 8)
inv = lambda c: tuple(int(round(abs(sum(n * z[i * k % 8] for i, n in enumerate(c))) ** 2)) for k in (1, 2, 4))


def pattern(g):
    s = P.spectrum(g)
    if any(x is None or x % 10 for x in s):
        return None
    c = [0] * 8
    for x in s:
        c[x // 10] += 1
    return tuple(c)


for name, (A, B) in lifts.items():
    g = H.mul(H.mul(A, A), B)
    c = pattern(g)
    same = [q for q in pats if inv(q) == inv(c)]
    G, _, _ = H.group([A, B])
    ps = [pattern(x) for x in G]
    print("2. %s: A A B has multiplicities %s, on the list: %s ; |tr|^2 of g, g^2, g^4: %s ; patterns on the list with these: %s" % (name, c, rot(c) in pats, inv(c), same))
    print("3.    of %d elements: %d with eighth-root spectra, of which %d fail; A itself has one: %s" % (len(G), sum(p is not None for p in ps), sum(p is not None and rot(p) not in pats for p in ps), pattern(A) is not None))
