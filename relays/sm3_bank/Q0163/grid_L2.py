import json, sys, numpy as np, warnings
from multiprocessing import Pool
warnings.filterwarnings("ignore")
import end_mine as E
XS = [round(0.025 * k, 4) for k in range(21)]
YS = sorted(set([0.86, 0.9, 0.95] + [round(1 + 0.1 * k, 4) for k in range(21)] + [round(3 + 0.25 * k, 4) for k in range(1, 13)]
           + [round(6 + 0.5 * k, 4) for k in range(1, 9)] + [11, 12, 13, 14, 16, 18, 20, 23, 26, 30, 35, 40, 45]))


def col(args):
    x, c0 = args
    res = {}
    up = [y for y in YS if 1 <= y <= (YS[-1] if x == 0.25 else 3.0)]
    dn = [y for y in YS if y < 1][::-1]
    for part in (up, dn):
        for (y, L, cc, r, dab) in E.column(x, part, c0):
            res["%s,%s" % (x, y)] = (L, r, dab)
    print("column", x, "done", flush=True)
    return res


if __name__ == "__main__":
    c_row, c = {}, 0j
    for x in XS:
        L, c, r, ab = E.L2(x + 1j, c)
        assert r < 1e-9 and abs(ab[0][0] - ab[1][0]) < 1e-8, (x, r, ab)
        c_row[x] = c
    print("row done", flush=True)
    with Pool(4) as P:
        parts = P.map(col, sorted([(x, c_row[x]) for x in XS], key=lambda a: a[0] != 0.25))
    out = {"xs": XS, "ys": YS, "L": {}, "check": {}}
    for p in parts:
        for k, (L, r, dab) in p.items():
            out["L"][k] = L
            out["check"][k] = [r, dab]
    # above height 3 the end does not depend on Re tau to 1e-8 (e^(-2 pi y)): the column at 1/4 serves every x
    for y in YS:
        if y > 3.0:
            for x in XS:
                out["L"]["%s,%s" % (x, y)] = out["L"]["0.25,%s" % y]
    # the x-dependence at height 3, measured
    v3 = [out["L"]["%s,3.0" % x] for x in XS]
    out["xspread_at_3"] = max(v3) - min(v3)
    json.dump(out, open("L2_grid.json", "w"))
    print("all done", flush=True)
