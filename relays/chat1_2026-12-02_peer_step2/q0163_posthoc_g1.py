#!/usr/bin/env python3
"""Post hoc, after q0163_check.py's first run printed G1 False (one of its 60 grid points off by 1.4e-2 in |d ln|):
why. Information only; it changes nothing in either check or its verdict, and it is shared by q0149_check.py's H1.

The point is tau = (-0.5, 1.05). It lies outside the convex hull of the canonical end's table (B1927's grid.json with
B1667's points, mirrored in Re tau), so the table's linear interpolation is not defined there and the nearest table
point is used, as main's frame does too. Two table points are equally near, (-0.45, 1.0) and (-0.45, 1.1) (mirrored),
both at distance sqrt(0.05^2 + 0.05^2); this seat's scipy picks the first, and main's committed grid value matches the
second. This script prints, for the 60 points of G1, those off by more than 1e-8, and for each the |d ln| when the end
is taken from each of its equidistant nearest table points.

    python3 relays/chat1_2026-12-02_peer_step2/q0163_posthoc_g1.py
"""
import json
import math
import random

import numpy as np

import frame_c_peer as F
import step2_core as S2

G = json.loads((S2.IN / "fiber_grid_t90.json").read_text())
g2 = json.loads((S2.IN / "grid.json").read_text())["grid"]
b = json.loads((S2.IN / "the_canonical_cusp.json").read_text())["points"]
table = [(s * p["tau"][0], p["tau"][1], p["L_2"]) for p in [q for q in g2 if "L_max" in q] + [q for q in b if "L_max" in q]
         for s in (1, -1)]
rng = random.Random(1202)
idx = sorted(rng.sample(range(len(G)), 60))
for i in idx:
    x, y = G[i]["tau"]
    ref = np.concatenate([np.array(G[i]["F"]["canon"][k]) for k in S2.GRID_KEYS])
    d = float(np.max(np.abs(np.log(F.fbar_np(x, y) / ref))))
    if d <= 1e-8:
        continue
    inside = np.isfinite(float(F._LIN(((x + 0.5) % 1.0) - 0.5, y)))
    dist = sorted((round(math.hypot(tx - x, ty - y), 12), tx, ty, L) for tx, ty, L in table)
    ties = [t for t in dist if t[0] == dist[0][0]]
    print("tau (%.3f, %.3f): |d ln| %.1e; inside the table's hull: %s; %d equidistant nearest table points at %.4f:"
          % (x, y, d, inside, len(ties), ties[0][0]))
    seen = set()
    for _, tx, ty, L in ties:
        if round(L, 12) in seen:
            continue
        seen.add(round(L, 12))
        dl = float(np.max(np.abs(np.log(F.fbar_np(x, y, L2=L) / ref))))
        print("    the end from (%.3f, %.3f): |d ln| against main's grid %.1e" % (tx, ty, dl))
