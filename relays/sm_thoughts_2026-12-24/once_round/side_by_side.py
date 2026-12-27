"""ONCE_ROUND.md, section 3: the runs drawn at random (at_random.json, made with long_run.py; up to 46 moves with the sixty digits of once_round.py), side by side.   python3 side_by_side.py"""
import json, os
import numpy as np
R = {}; m = np.median
for d in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "at_random.json"))): R.setdefault(d["moves"], []).append([d["ring"], d["quarter"], d["same"], d["unlike"], *d["weights"]])
for n in sorted(R):
    a = np.array(R[n]); ring = np.pi / a[:, 0] ** 2; q = np.abs(np.abs(a[:, 1]) - ring); rest = np.sqrt(q * q + a[:, 2] ** 2 + a[:, 3] ** 2)
    print("%3d moves, %2d runs, middle values | ring's length x moves %.1f | the ring's part of C %7.3f, what is left over %6.2f, over the ring's part %.3f (a quarter of the runs below %.3f, a quarter above %.3f), times the moves %4.0f | the lesser of the two weights over the greater %.3f" % (n, len(a), m(a[:, 0]) * n, m(ring), m(rest), m(rest / ring), *np.quantile(rest / ring, [.25, .75]), m(rest / ring) * n, m(a[:, 5] / a[:, 4])))
