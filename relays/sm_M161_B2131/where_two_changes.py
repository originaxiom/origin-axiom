"""M161: from which shortest length on is the best history of the sign on two letters another one?  Rows' rings and closing ring of ring_and_length.py, three ticks (shapes.json).   python3 where_two_changes.py"""
import sys, json; sys.argv = ["x", "none"]
import numpy as np, ring_and_length as R
R.SHORT = tuple(np.round(np.arange(.024, .1601, .004), 4)); G = [R.times(a) for a in R.SHORT]; R.TS, R.DT = np.concatenate([t for t, _ in G]), np.concatenate([d for _, d in G]); R.E1 = np.exp(-R.TS)
Z = json.load(open("shapes.json"))
out = []
for k, v in Z.items():
    n = tuple(map(int, k.split()))
    if max(n) > 7: continue
    for h in R.signs(n): out.append((k, sum(2 * R.worth(R.ring(*r), a, "two") for r, a in zip(v[:3], h)) + R.worth(R.ring(v[3][0], 0.), 0, "two")))
prev = None
for i, a in enumerate(R.SHORT):
    b = max(out, key=lambda r: r[1][i]); c = b[0]
    if c != prev: print("from a = %.3f on: rows %s, worth %.0f, its shortest ring %.2f a" % (a, c, b[1][i], min(r[0] for r in Z[c][:3]) / a))
    prev = c
