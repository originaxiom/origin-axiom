"""Listening 34, post hoc 1 (see POSTHOC.md): exponents near the chiral point 0- at 3000 and at 30000 iterations, on
the same orbits. Writes posthoc1_run.json.
    python3 -B posthoc1.py"""
import json, pathlib
import numpy as np
import listen34 as L

HERE = pathlib.Path(__file__).resolve().parent
L.rng = np.random.default_rng(20261204)
A0, B0, _ = L.chiral_pair()
rows = []
for eps in (0.01, 0.03, 0.1, 0.2):
    A, B = L.perturb(np.broadcast_to(A0, (100, 3, 3)).copy(), np.broadcast_to(B0, (100, 3, 3)).copy(), eps, 100)
    e3, c0, _ = L.expo(A.copy(), B.copy(), iters=3000)
    e30, _, drift = L.expo(A.copy(), B.copy(), iters=30000)
    rows.append({"eps": eps, "points": 100, "median_leaf_distance": float(np.median(np.abs(c0 - 3 * L.W))),
                 "mean_3000": float(e3.mean()), "mean_30000": float(e30.mean()), "median_30000": float(np.median(e30)),
                 "min_30000": float(e30.min()), "max_30000": float(e30.max()), "max_c_drift": float(drift.max())})
    print(rows[-1], flush=True)
json.dump({"note": "Listening 34 post hoc 1; data-free", "seed": 20261204, "rows": rows},
          open(HERE / "posthoc1_run.json", "w"), indent=1)
