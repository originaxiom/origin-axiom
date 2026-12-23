#!/usr/bin/env python3
"""Q0254, post hoc (after the referee of this seat's note; committed before it runs). The referee's claim: SL(2, F_5) with the clock and
shift matrices of level 5 (the Heisenberg group; together 15000 matrices) leaves exactly one contraction on 10 x 10 x 5 and one
on 10 x 5* x 5*, so it ties down to lepton without SU(5). Here by characters: the mean over the group of the product of the
characters of the exterior powers, from the powers of each matrix (Newton's identities), r = 1 and 2.
  Expectation: 1 and 1 for the group of 15000; 7 and 5 for SL(2, F_5) without the charge demand; for the Heisenberg group alone 20
  and 10 (the referee's numbers). Also: the clock and shift do not commute with 6Y, so this group and the hypercharge exclude
  each other; and the standard model's count on 10 x 10 x 5 and 10 x 5* x 5*, by its own decomposition, 5 and 4.
    python3 relays/chat1_2026-12-23_peer_q0254/q0254_posthoc.py
"""
import itertools
import sys

import numpy as np

sys.dont_write_bytecode = True
import q0254_check as Q

X = np.roll(np.eye(5), 1, axis=0).astype(complex)
Z = np.diag([np.exp(2j * np.pi * k / 5) for k in range(5)])


def counts(Ms):
    M = np.array(Ms)
    P, p = M, []
    for _ in range(4):
        p.append(np.einsum("kii->k", P))
        P = P @ M
    e = [np.ones(len(M), complex)]
    for k in range(1, 5):
        e.append(sum((-1) ** (i - 1) * e[k - i] * p[i - 1] for i in range(1, k + 1)) / k)
    a, b = np.mean(e[2] ** 2 * e[1]), np.mean(e[2] * e[4] ** 2)
    assert max(abs(a - round(a.real)), abs(b - round(b.real))) < 1e-9
    return round(a.real), round(b.real)


for r in (1, 2):
    rep, _ = Q.Ring(False).weil(r)
    S = list(rep.values())
    H = [np.exp(2j * np.pi * c / 5) * np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b) for a, b, c in itertools.product(range(5), repeat=3)]
    G = [h @ s for h in H for s in S]
    keys = {tuple(np.round(m, 6).ravel().tolist()) for m in (np.array(G) + 0.0)}
    norm = all(any(np.abs(s @ h @ s.conj().T - k).max() < 1e-9 for k in H) for s in (rep[(1, 1, 0, 1)], rep[(0, 4, 1, 0)]) for h in (X, Z))
    det = max(abs(np.linalg.det(h) - 1) for h in (X, Z))
    Y = (np.eye(5) - 5 * rep[(4, 0, 0, 4)]) / 2
    print("r = %d: matrices %d, SL(2, F_5) normalises the Heisenberg group %s, determinants 1 %s | contractions (up, down/lepton): SL(2, F_5) %s, "
          "Heisenberg %s, both %s | X, Z commute with 6Y: %s" % (r, len(keys), norm, det < 1e-12, counts(S), counts(H), counts(G),
                                                              bool(max(np.abs(Y @ m - m @ Y).max() for m in (X, Z)) < 1e-9)))
# the standard model's group: 10 = (3*, 1)_-4 + (3, 2)_1 + (1, 1)_6 in the card's convention for V_+ = 3, V_- = 2; one invariant per
# channel where the colour triality and the weak spin allow it, counted by integrals over SU(3) x SU(2) on the torus
n = 24
ph = np.exp(2j * np.pi * np.arange(n) / n)
tot = {"up": 0, "down/lepton": 0}
a, b, c = np.meshgrid(ph, ph, ph, indexing="ij")
t = [a, b, 1 / (a * b)]
haar = np.abs((t[0] - t[1]) * (t[1] - t[2]) * (t[2] - t[0])) ** 2 / 6 * np.abs(c - 1 / c) ** 2 / 2
c3, c2 = sum(t), c + 1 / c
five = {-2: c3, 3: c2}
ten = {-4: np.conj(c3), 1: c3 * c2, 6: 1}
bar = {2: np.conj(c3), -3: c2}
for name, parts in (("up", (ten, ten, five)), ("down/lepton", (ten, bar, bar))):
    for q in itertools.product(*parts):
        if sum(q) == 0:
            tot[name] += round(float(np.mean(haar * parts[0][q[0]] * parts[1][q[1]] * parts[2][q[2]]).real))
print("the standard model's group:", tot)
