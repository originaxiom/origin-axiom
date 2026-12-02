import json, numpy as np, warnings
from multiprocessing import Pool
warnings.filterwarnings("ignore")
import sec
L = 2.2
XS = [round(0.025 * k, 4) for k in range(21)]
YS = sorted(set([0.86, 0.9, 0.95] + [round(1 + 0.1 * k, 4) for k in range(21)] + [round(3 + 0.25 * k, 4) for k in range(1, 19)]
           + [8.0, 8.5, 9, 9.5, 10, 11, 12, 13, 14, 15, 16]))


def node(k):
    x, y = k
    out = {}
    for s in ("up", "down"):
        if y <= 7.5:
            r = sec.r_np(complex(x, y), L, s)
            if not np.isfinite(r).all():
                r = sec.r_mp(x, y, L, s)
        else:
            r = sec.r_mp(x, y, L, s)
        out[s] = [float(r[0]), float(r[1])]
    return "%s,%s" % (x, y), out


if __name__ == "__main__":
    keys = [(x, y) for x in XS for y in YS]
    with Pool(4) as P:
        res = dict(P.map(node, sorted(keys, key=lambda k: -k[1]), chunksize=4))
    json.dump({"xs": XS, "ys": YS, "L": L, "r": res}, open("r_grid.json", "w"))
    print("done", len(res))
