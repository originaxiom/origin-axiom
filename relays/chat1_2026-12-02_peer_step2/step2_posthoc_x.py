#!/usr/bin/env python3
"""Post hoc, after both checks' first runs (information only; it changes neither check nor its verdict): the area
option above Im tau = 6 was computed at x = 0 alone, on the assumption, stated in step2_core.py, that F-bar is constant
in x there. The runs' information line shows it is not (F-bar differs by up to 5.4e-2 in |d ln| between x = 0 and 1/2
at heights 6 and 45): the residues' phases depend on Re tau at every height. This script recomputes the part above 6
(10 Gauss-Legendre nodes in 1/y and the tail at 45, the end held) as the mean over 4 and over 8 equally spaced columns
(the periodic trapezoid in x), and prints, for the 14 area values of the two worlds, the largest relative shift of the
total from the x = 0 computation, and the area options' largest |d ln| / tolerance against BIG_RUN_VALUES_v2.json with
the 8-column part above 6 (the seat's errors as in the run). No value of the frame is printed.

    python3 relays/chat1_2026-12-02_peer_step2/step2_posthoc_x.py
"""
import math

import numpy as np
from numpy.polynomial.legendre import leggauss

import frame_c_peer as F
import step2_core as S2

L26 = F.L2_at(0.0, 6.0)
ug, wu = leggauss(10)
lo, hi = 1 / 45, 1 / 6
us = 0.5 * (hi - lo) * ug + 0.5 * (hi + lo)
ws = 0.5 * (hi - lo) * wu
heights = [1 / u for u in us] + [45.0]
weights = list(ws) + [1 / 45]


def high(cols):
    tot = 0
    for y, w in zip(heights, weights):
        f = sum(np.array([float(v) for v in F.fbar_mp(x, y, L2=L26)]) for x in cols) / len(cols)
        tot = tot + w * f
    return tot


h1 = high([0.0])
h4 = high([-0.5, -0.25, 0.0, 0.25])
h8 = high([-0.5 + k / 8 for k in range(8)])
low = S2._low(40)
tot1, tot4, tot8 = [(3 / math.pi) * (low + h) for h in (h1, h4, h8)]
print("the area values, 4 columns against 1 above 6: largest relative shift %.2e" % np.max(np.abs(tot4 / tot1 - 1)))
print("the area values, 8 columns against 1 above 6: largest relative shift %.2e" % np.max(np.abs(tot8 / tot1 - 1)))
print("the area values, 8 columns against 4 above 6: largest relative shift %.2e" % np.max(np.abs(tot8 / tot4 - 1)))
v2 = S2.committed("BIG_RUN_VALUES_v2.json")
for w in ("W-", "W+"):
    opt = "%s|b (area)" % w
    vals = F.pick(list(tot8), w)
    errs = list(np.abs(np.array(F.pick(list(tot8), w)) - np.array(F.pick(list(tot1), w))))
    vm, em = np.array(v2[opt]["values"]), np.array(v2[opt]["error"])
    dl = np.log(np.array(vals) / vm)
    tol = 3 * np.sqrt((em / vm) ** 2 + (np.array(errs) / np.array(vals)) ** 2 + S2.DELTA ** 2)
    print("%s with 8 columns above 6 (the x-difference as the seat's error): largest |d ln| / tolerance %.2f"
          % (opt, float(np.max(np.abs(dl) / tol))))
