"""the interpolation's bias on the area average: points drawn by the area measure on F_+ (up to the table's top), direct
frame against the spline"""
import json, numpy as np, warnings
from multiprocessing import Pool
warnings.filterwarnings("ignore")
import options as O, end_mine as E, frame_np as F, frame_mp as M

Fg = json.load(open("F_grid.json")); Lg = json.load(open("L2_grid.json"))
I = {w: O.Interp(Fg, Lg, w) for w in ("W-", "W+")}


def draw(n, seed=11):
    rng = np.random.default_rng(seed)
    out = []
    while len(out) < n:
        x = rng.uniform(0, 0.5)
        u = rng.uniform(1 / 45, 1 / (np.sqrt(3) / 2))
        y = 1 / u
        if x * x + y * y >= 1:
            out.append((x, y))
    return out


def one(p):
    x, y = p
    c0 = 0.3 if y < 1.5 else (0.6 if y < 3 else 0.8)
    L, c, res, ab = E.L2(x + 1j * y, c0)
    if res > 1e-9 or abs(ab[0][0] - ab[1][0]) > 1e-8:
        L, c, res, ab = E.L2(x + 1j * y, 0.0)
    ok = res < 1e-9 and abs(ab[0][0] - ab[1][0]) < 1e-8
    try:
        d = F.Fbar(complex(x, y), L) if y < 7.5 else None
        if d is None or not all(np.isfinite(d[w]).all() for w in d):
            raise ValueError
    except Exception:
        d = {k: np.array(v) for k, v in M.Fbar(x, y, L).items()}
    return [ok] + [list(np.array(d[w]) - I[w](np.array([x]), np.array([y]))[:, 0]) for w in ("W-", "W+")]


if __name__ == "__main__":
    pts = draw(600)
    with Pool(4) as P:
        R = P.map(one, pts, chunksize=5)
    import pickle; pickle.dump(R, open("mc_R.pkl", "wb"))
    ok = int(sum(bool(r[0]) for r in R))
    D = {w: np.array([r[1 + k] for r in R]) for k, w in enumerate(("W-", "W+"))}
    out = {"n": len(R), "ends_ok": ok}
    for w in D:
        out[w] = {"mean": D[w].mean(axis=0).tolist(), "sem": (D[w].std(axis=0) / np.sqrt(len(R))).tolist(),
                  "maxabs": np.abs(D[w]).max(axis=0).tolist()}
    json.dump(out, open("mc_check.json", "w"), indent=1)
    print("done", json.dumps(out))
