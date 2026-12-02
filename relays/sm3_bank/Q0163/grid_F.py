"""F-bar on the L_2 table's nodes: double precision up to height 8, extended precision above (both worlds)."""
import json, numpy as np, warnings
from multiprocessing import Pool
warnings.filterwarnings("ignore")
import frame_np as F
import frame_mp as M

G = json.load(open("L2_grid.json"))


def node(key):
    x, y = map(float, key.split(","))
    L = G["L"][key]
    if y <= 8:
        try:
            r = F.Fbar(complex(x, y), L)
            if all(np.isfinite(r[w]).all() for w in r):
                return key, {w: list(map(float, r[w])) for w in r}
        except Exception as e:
            print("double failed at", key, repr(e), flush=True)
    return key, M.Fbar(x, y, L)


if __name__ == "__main__":
    keys = sorted(G["L"], key=lambda k: -float(k.split(",")[1]))
    with Pool(4) as P:
        res = dict(P.map(node, keys, chunksize=4))
    json.dump(res, open("F_grid.json", "w"))
    print("done", len(res))
