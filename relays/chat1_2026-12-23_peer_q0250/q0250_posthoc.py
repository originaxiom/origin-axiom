#!/usr/bin/env python3
"""Q0250, post hoc (after the referee of this seat's note; committed before it runs).
1. In q0250_check.py's last form the peak of the 13 cusps is taken from the grid search, so "no larger value" compares nothing there. Here
   the card's own route is taken separately: Newton started along the unstable direction of the 2-torsion point, at distances
   0.01 to 0.5; the largest strict maximum it reaches is compared with the largest value on a 240 x 240 grid and with the peak of the
   96 x 96 search. Expectation: the same peak on all 13, and no grid value above it.
2. |Re| of the reduced shapes of m141, m170, m185, for whoever can read the card's decimals (this seat's mask hides them).
3. The card's covariance D((a, b) M | M^-1 . tau) = D(a, b | tau) with its own argument b - a tau, at one point, and with M replaced by
   diag(1, -1) M diag(1, -1).
    python3 relays/chat1_2026-12-23_peer_q0250/q0250_posthoc.py
"""
import json
import pathlib
import sys

import mpmath as mp
import numpy as np

sys.dont_write_bytecode = True
import q0250_check as Q

d = {w["name"]: w for w in json.loads(pathlib.Path(__file__).with_name("q0250_input.json").read_text())["manifolds"]}


def polish(F, p):
    for _ in range(80):
        D, g, H = F(*p, 1)
        if mp.norm(g) < mp.mpf(10) ** -35:
            return p if Q.top(H) < 0 else None
        s = mp.lu_solve(H, g)
        k = min(mp.mpf(1), mp.mpf("0.05") / max(mp.norm(s), mp.mpf(10) ** -30))
        p = (p[0] - k * s[0], p[1] - k * s[1])
    return None


same, none_above, far = True, True, []
for n in Q.THIRTEEN:
    F = Q.Det(Q.cusp_shape(d[n])[0])
    v = [F(*p) for p in Q.Z2]
    k = max(range(3), key=lambda i: v[i])
    H = F(*Q.Z2[k], 1)[2]
    w = Q.top(H)
    u = mp.matrix([H[0, 1], w - H[0, 0]])
    u = u / mp.norm(u) if mp.norm(u) > mp.mpf(10) ** -20 else mp.matrix([1, 0])
    ends = [polish(F, (Q.Z2[k][0] + r * u[0], Q.Z2[k][1] + r * u[1])) for r in [mp.mpf(j) / 100 for j in range(1, 51)]]
    ends = [F(*p) for p in ends if p is not None]
    best = max(ends) if ends else mp.mpf(0)
    peak = Q.search(F)[0]
    ok = abs(best - peak) < mp.mpf(10) ** -30 and best > v[k]
    same &= ok
    if not ok:
        far.append(n)
    N, t = 240, complex(F.t)
    a, b = np.meshgrid(np.arange(N) / N - 0.5, np.arange(N) / N - 0.5, indexing="ij")
    f = sum(complex(c) * np.exp(2j * np.pi * (m + 0.5) * (b - a * t)) for c, m in zip(F.c, range(-F.N, F.N)))
    none_above &= bool((np.exp(-2 * np.pi * a ** 2 * float(F.y)) * abs(f) ** 2 / float(F.eta) ** 2).max() <= float(peak) + 1e-12)
print("1. the unstable direction leads to the grid search's peak on all 13: %s %s; no value of the 240 x 240 grid is above it: %s" % (bool(same), far, none_above))
print("2. |Re| of the reduced shapes:", {n: mp.nstr(mp.re(Q.cusp_shape(d[n])[0]), 10) for n in ("m141", "m170", "m185")})
t, a, b = mp.mpc("0.31", "1.2"), mp.mpf("0.23"), mp.mpf("0.41")
base, card, mend = Q.Det(t)(a, b), Q.Det(t - 1)(a, a + b), Q.Det(t + 1)(a, a + b)
print("3. M = [[1, 1], [0, 1]]: as printed, the two sides differ by %s; with M conjugated by diag(1, -1), by %s" % (mp.nstr(abs(card - base), 3), mp.nstr(abs(mend - base), 3)))
