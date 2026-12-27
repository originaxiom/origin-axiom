"""the upper part of a list, every candidate brought to its best place at once, whatever its first closing was.   tones4.py RUN n parity a b bottom top out.npz"""
import sys, time, math
import numpy as np
import scipy.linalg as sl
import tones2 as T, where_the_sign_is_heard as W, fields as F
def places(C, n, parity, chi, top, h=.03, bottom=0., many=9):
    """one list: places by windows of three neighbouring nodes, then each one for itself"""
    place = []; i = int(bottom / (2 * h)); have = {}; q = lambda M, x: M[1] + x / (2 * h) * (M[2] - M[0]) + x * x / (2 * h * h) * (M[2] + M[0] - 2 * M[1]); f = lambda x: np.array([x * (x - h) / (2 * h * h), 1 - x * x / (h * h), x * (x + h) / (2 * h * h)])
    while 2 * i * h < top:
        mid = (2 * i + 1) * h; L = C.parts(n, mid + h, chi, parity)[0]; N = [C.node(n, mid + x, chi, parity, L) if (j, L) not in have else have[j, L] for j, x in ((2 * i, -h), (2 * i + 1, 0.), (2 * i + 2, h))]; have = {(2 * i + 2, L): N[2]}
        S = np.concatenate([x[2] / np.linalg.norm(N[1][1] @ x[2], axis=0) for x in N], 1); u, dd, vt = np.linalg.svd(N[1][1] @ S, full_matrices=False); keep = dd > 1e-5 * dd[0]; X = S @ (vt[keep].T / dd[keep]); a = [x[0] @ X for x in N]; b_ = [x[1] @ X for x in N]; aa = [[p.T @ r for r in a] for p in a]; bb = [[p.T @ r for r in b_] for p in b_]; ds = np.linspace(-1.06 * h, 1.06 * h, 54); E = []
        for x in ds: e = f(x); GA = sum(e[j] * e[l] * aa[j][l] for j in range(3) for l in range(3)); GB = sum(e[j] * e[l] * bb[j][l] for j in range(3) for l in range(3)); E.append(sl.eigh(GA, GA + GB + 1e-14 * np.eye(len(GA)), eigvals_only=True, subset_by_index=(0, many - 1), check_finite=False))
        E = np.array(E)
        for j in range(E.shape[1]):
            e = E[:, j]
            for m in range(1, len(ds) - 1):
                if e[m] <= e[m - 1] and e[m] <= e[m + 1] and e[m] < 1.5e-4:
                    p = np.polyfit(ds[m - 1:m + 2], e[m - 1:m + 2], 2); x = -p[1] / (2 * p[0]) if p[0] > 0 else ds[m]
                    if -h - 1e-9 <= x < h + 1e-9 and mid + x > .02: place.append(mid + x)
        i += 1
    return np.sort(place)
if __name__ == "__main__":
    run, n, par, a, b, bottom, top, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), sys.argv[8]; t0 = time.time(); chi = (a, b); L = int(math.ceil(top * 1.9 + (15 if n < 2 else 17))); C = T.Cell(run, L, per_face={0: 60, 1: 130, 2: 60}[n], inner=1900); P = places(C, n, par, chi, top, bottom=bottom); cand = []; good = .0006
    for v in P:
        if v > bottom and (not cand or v - cand[-1] > .0025): cand.append(float(v))
    t1 = time.time(); done = []; calls = 0
    def at(v):
        global calls; calls += 1; return C.at(n, v, chi, par, k=5)
    for v in cand:
        r, x = at(v); best = (r[0], v, r, x)
        if r[0] > .008: continue
        if r[0] > .00015:
            d = max(.003, min(.03, r[0] / .1)); tr = [(q[0][0], u, *q) for u in (v - d, v + d) for q in [at(u)]]; g = min(tr, key=lambda t: t[0]); s = max(abs(g[0] - r[0]) / d, .03); best = min(best, g, key=lambda t: t[0])
            if g[0] > .6 * r[0]: continue                                                                          # a true wave closes better on the one side, a false one on neither
            for _ in range(3):
                if best[0] < .00012: break
                step = best[0] / s; tr = [(q[0][0], u, *q) for u in (best[1] - step, best[1] + step) for q in [at(u)]]; g = min(tr, key=lambda t: t[0])
                if g[0] < best[0]: s = max(abs(best[0] - g[0]) / step, .03); best = g
                else: s *= 2
        if best[0] < good:
            for j in range(int((best[2] < good).sum())): done.append((best[1], best[2][j], best[3][j]))
    q = dict(v=np.array([d[0] for d in done]), res=np.array([d[1] for d in done]), c=np.array([d[2] for d in done])); X, w, _ = F.nodes(C.D, 2, 5); v, r, c = F.clean(q, C.D, L, X, w, n); np.savez(out, v=v, res=r, c=c, n=n, parity=par, chi=chi, L=L, run=run, vol=W.history(run)["vol"]); print(run, "sort", n, "parity", par, "sign", chi, "from %.1f to %.1f: places %d, candidates %d, waves %d | closings, middle %.5f, loosest %s | places in %.0f s, exact in %.0f s, %d calls" % (bottom, top, len(P), len(cand), len(v), np.median(r), " ".join("%.1f" % x for x in np.sort(r)[-6:] * 1e4), t1 - t0, time.time() - t1, calls), flush=True)
