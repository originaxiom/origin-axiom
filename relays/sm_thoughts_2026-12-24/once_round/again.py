import sys, numpy as np, once_round as O
from names import kept
for w, ms in (("F", (9, 15, 21, 27, 33, 39, 45)), ("FL", (3, 5, 7, 9, 13, 17, 21)), ("FLLL", (3, 5, 7, 9, 13)), ("FFFL", (3, 5, 7, 9, 11)), ("FFFLL", (3, 5, 7, 9)), ("FFLFFLFLL", (3, 5))):
    for m in ms:
        r = w * m; c = [c for c in kept(r) if c in kept(w)] or kept(r)
        if not c: continue
        try: d = O.solve(r, c[0])
        except Exception as x: print(r[:12], m, repr(x)[:80]); continue
        C = d["C"] * d["ell"] ** 2 / np.pi; q = (C[0, 1] - C[1, 0]) / 2; t = (C[0, 0] + C[1, 1]) / 2; u = np.hypot((C[0, 0] - C[1, 1]) / 2, (C[0, 1] + C[1, 0]) / 2); print("%-9s done %2d times, sign %d%d | ring %.4f, x moves %.3f | closes to %.0e | C h h/pi: quarter %.6f, less 1: %+.5f, over h h: %+.5f | same %.1e, unlike %.1e" % (w, m, *c[0], d["ell"], d["ell"] * len(r), d["closes"], abs(q), abs(q) - 1, (abs(q) - 1) / d["ell"] ** 2, abs(t), u), flush=True)
