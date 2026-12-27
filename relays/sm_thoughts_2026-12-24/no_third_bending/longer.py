"""do the terms get positive on longer closed histories? a sample at random of runs of 14 to 40 moves"""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, closed_turn as C
from names import curved
rng = np.random.default_rng(7)
for n in (14, 18, 24, 32):
    ok = pos = right = 0; least = 1e99; worst = 9
    for _ in range(40):
        r = "".join(rng.choice(["L", "F"], size=n))
        if r.count("F") % 2 == 0 or "F" not in r or not curved(r[r.index("F") + 1:] + r[:r.index("F") + 1]): continue
        r = r[r.index("F"):] + r[:r.index("F")]
        try: w, x, y, M, z = C.shapes(r)
        except Exception: continue
        if "positively" not in M.solution_type() and "negatively" not in M.solution_type(): continue
        T, m = C.twice_round(r, w, x, y); ok += 1; pos += m > 0; right += z.imag.min() > 0; worst = min(worst, m)
    print("%d moves: %d runs at random, all blocks right on %d, all terms positive on %d, least term %.3f" % (n, ok, right, pos, worst))
