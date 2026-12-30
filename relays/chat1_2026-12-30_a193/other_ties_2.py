#!/usr/bin/env python3
"""List B again, after the cold reader: smaller lists for T, and how many worlds the cut keeps. Expected (the reader):
three ties (d-kinds, first power) 8 to 29 in a hundred; nine (first power) 21 to 57; eighteen (without e-kinds) 43 to 69."""
import numpy as np, sys, os, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): import other_ties as o
rng = o.rng; first, d3, noe = list(range(9)), [0, 1, 2], [i for i in range(27) if i % 9 not in (3, 4, 5)]
print("shares in a hundred; T; band of two in all; mean over 200 drawings of the R (scatter of single drawings)")
print("law  kept of 100 | L alone | three, d-kinds, first power | nine, d-kinds | nine, first power | eighteen, no e-kinds | T below 30 L")
for name, f in o.laws.items():
    turn, d, u = o.numbers(*f()); e = o.numbers(*f())[1]
    light = np.concatenate([np.stack([x[:, 2] / x[:, 0], x[:, 1] / x[:, 0], x[:, 2] / x[:, 1]], 1) for x in (d, e, u)], 1)
    s = ((light > 1e-6) & (light < .5)).all(1); T, l = np.log(turn[s][:, 0]), np.log(light[s]); th = np.concatenate([p * l for p in (1, .5, 2)], 1); diff = T[:, None] - th; res = []
    for _ in range(200):
        ok = abs(diff - rng.uniform(np.log(.1), np.log(3), 27)) < np.log(2) / 2
        res.append([100 * ok[:, i].any(1).mean() for i in ([0], d3, o.d9, first, noe)])
    m, sd = np.mean(res, 0), np.std(res, 0)
    print(f"{name:3s} {100*s.mean():11.0f} | " + " | ".join(f"{a:5.1f} ({b:4.1f})" for a, b in zip(m, sd)) + f" | {100*np.mean(diff[:, 0] < np.log(30)):4.0f}")
