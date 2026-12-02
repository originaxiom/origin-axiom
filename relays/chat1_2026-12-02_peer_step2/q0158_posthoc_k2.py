#!/usr/bin/env python3
"""Post hoc, after q0158_check.py's first run printed K2 False (Delta_s(y <= 2) on w_256: 1.38645 here against the
card's 1.3665; <y> = 36.310 against 36.31, and the limit 2 ln 2, agreeing). Information only; it changes nothing in the
check or its verdict. Three ways to the same arc length, for n = 64, 256 and 1024:
  (i) the check's uniform sampling, at 4 and 16 times its density;
  (ii) the crossings of height 2 found by bisection on the reduced height along one period, summed exactly;
  (iii) the closed form on the axis before reduction, 2 (arccosh((n + 2)/2) - arccosh(r/2)), r = sqrt(n^2 + 4n)/2 the
       axis's radius (the arc of the period-segment centred on the apex that lies below height 2), for comparison.

    python3 relays/chat1_2026-12-02_peer_step2/q0158_posthoc_k2.py
"""
import math

import numpy as np

import q0158_check as Q


def h(s, beta, betap):
    e = math.exp(s)
    z = (beta * 1j * e + betap) / (1j * e + 1)
    return Q.reduce_many(np.array([z]))[0].imag


def exact(n):
    beta, betap, ell = Q.axis("L" + "R" * n)
    s = -ell / 2 + ell * np.arange(200001) / 200000
    e = np.exp(s)
    z = Q.reduce_many((beta * 1j * e + betap) / (1j * e + 1))
    below = z.imag <= 2
    total = 0.0
    edges = [-ell / 2]
    for i in np.nonzero(below[1:] != below[:-1])[0]:
        lo, hi = s[i], s[i + 1]
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if (h(mid, beta, betap) <= 2) == below[i]:
                lo = mid
            else:
                hi = mid
        edges.append(0.5 * (lo + hi))
    edges.append(ell / 2)
    state = below[0]
    for a, b in zip(edges[:-1], edges[1:]):
        if state:
            total += b - a
        state = not state
    return total, len(edges) - 2


for n in (64, 256, 1024):
    out = []
    for k in (4, 16):
        z, ell = Q.sample("L" + "R" * n, per_unit=20000 * k)
        out.append(float(np.mean(z.imag <= 2)) * ell)
    ex, nc = exact(n)
    r = math.sqrt(n * n + 4 * n) / 2
    closed = 2 * (math.acosh((n + 2) / 2) - math.acosh(r / 2))
    print("n %4d: sampled x4 %.6f, x16 %.6f; by crossings %.6f (%d crossings); the axis's closed form %.6f; "
          "2 ln 2 = %.6f" % (n, out[0], out[1], ex, nc, closed, 2 * math.log(2)))
