"""the rings and volumes of ring_and_length.py against SnapPy 3.3.2 on histories with long rows; and how the volume grows along a row"""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, snappy
def twice(run):
    w, f = "", False
    for c in run * 2: w += "R" if f else "L"; f ^= c == "F"
    return w
Z = json.load(open("shapes.json"))
for n in ((1, 1, 1), (1, 1, 5), (2, 4, 4), (1, 5, 5), (5, 5, 5), (3, 7, 9), (1, 1, 14), (9, 9, 9), (15, 15, 15), (1, 21, 21), (21, 21, 21)):
    run = "".join("L" * k + "F" for k in n); M = snappy.Manifold("b++" + twice(run)); M.dehn_fill((0, 1)); best = None
    for i in range(60):
        if M.solution_type() in ("all tetrahedra positively oriented", "contains negatively oriented tetrahedra") and M.volume() > .9: best = M; break
        M.randomize()
    if best is None: print(n, "no shape"); continue
    core = complex(best.cusp_info("core_length")[0]); mine = Z["%d %d %d" % n]; got = "-"
    try: sp = best.length_spectrum(max(r[0] for r in mine[:3]) + .01 if max(n) < 10 else mine[2][0] * 1.3, include_words=False); ls = [(float(g.length.real), abs(float(g.length.imag))) for g in sp]; got = " ".join("%.1e" % min(abs(complex(*r) - complex(*g)) for g in ls) for r in mine[:3] if r[0] < max(l for l, _ in ls) + 1e-6)
    except Exception as e: got = "no list (%s)" % type(e).__name__
    print("%-12s volume %.4f | closing ring %.5f, mine %.5f | rows' rings off by %s" % (n, float(best.volume()), abs(core.real), mine[3][0], got), flush=True)
