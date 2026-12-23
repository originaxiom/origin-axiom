#!/usr/bin/env python3
"""Q0251, post hoc (after q0251_check.py's run; committed before it runs). The card's test of its words at depth d reads the shift at
points congruent to (1, 1, 1) modulo 3, so it sees only h_r at s = t = 0: two of the 18 coordinates of each h_r, and for five of
the seven words both are 0. The full statement is that the word moves the general point near (1, 1, 1) by 3^d h_r. Here it
is tested whole: the point (1 + s, 1 + t, z(s, t)) with coordinates in (Z/3^(d+1))[s, t]/(s^3, t^3) is a point of the surface over that
ring, the word acts on it, and the shift over 3^d is read in F_3[s, t]/(s^3, t^3).
  Expectation: at d = 6, 12, 13 all 18 coordinates equal h_r, for all seven words; and the shift of z is what keeps the point on
  the surface. A plant (h_r of the next word) must fail.
    python3 relays/chat1_2026-12-23_peer_q0251/q0251_posthoc.py
"""
import sys

import numpy as np

sys.dont_write_bytecode = True
import q0251_check as Q


def mul(a, b, m):
    out = np.zeros((3, 3), dtype=object)
    for u in range(3):
        for v in range(3):
            if a[u, v]:
                out[u:, v:] += a[u, v] * b[:3 - u, :3 - v]
    return out % m


def move(k, p, m):
    x, y, z = p
    if k == 1:
        return x, z, (3 * mul(x, z, m) - y) % m
    if k == -1:
        return x, (3 * mul(x, y, m) - z) % m, y
    if k == 2:
        return z, y, (3 * mul(y, z, m) - x) % m
    return (3 * mul(x, y, m) - z) % m, y, x


def surface(p, m):
    x, y, z = p
    return (mul(x, x, m) + mul(y, y, m) + mul(z, z, m) - 3 * mul(mul(x, y, m), z, m)) % m


J = Q.Jet(3)
h = [np.array([int(c) for c in s]) for s in Q.H]
print("coordinates (0, 9) of the seven h_r:", [(int(v[0]), int(v[9])) for v in h])
W = Q.words(J, h)
for d in (6, 12, 13):
    m = 3 ** (d + 1)
    x, y = np.zeros((3, 3), dtype=object), np.zeros((3, 3), dtype=object)
    x[0, 0] = x[1, 0] = y[0, 0] = y[0, 1] = 1
    z = J.z.astype(object)
    for k in range(1, d + 1):                                                # Hensel: the derivative in z is 2 z modulo 3, a unit
        e = surface((x, y, z), 3 ** (k + 1))
        assert not (e % 3 ** k).any()
        # solve 2 z_0 w = -e/3^k in F_3[s, t]/(s^3, t^3), that is z_0 w = e/3^k
        w, r = np.zeros((3, 3), int), (e // 3 ** k).astype(int) % 3
        for n in range(5):
            for u in range(3):
                for v in range(3):
                    if u + v == n:
                        c = (r - Q.pmul(J.z, w)) % 3
                        w[u, v] = (w[u, v] + c[u, v]) % 3
        z = (z + 3 ** k * w.astype(object)) % m
    p = (x, y, z)
    on = not surface(p, m).any()
    good, plant, stay = [], [], True
    for r, w in enumerate(W[d]):
        q = p
        for k in w:
            q = move(k, q, m)
        diff = [(a - b) % m for a, b in zip(q, p)]
        div = all(not (e % 3 ** d).any() for e in diff)
        v = np.concatenate([(e // 3 ** d).astype(int).ravel() for e in diff[:2]]) % 3
        good.append(bool(div and (v == h[r]).all()))
        plant.append(bool(div and (v == h[(r + 1) % 7]).all()))
        stay &= not surface(q, m).any()
    print("depth %2d: the general point is on the surface %s and stays on it %s; all 18 coordinates equal h_r: %s; the plant passes: %s" % (
        d, on, stay, good, any(plant)))
