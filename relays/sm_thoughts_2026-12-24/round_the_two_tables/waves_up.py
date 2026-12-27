"""like waves_at.py, for lists with more partial waves; the list is cut at a height, parts can be shared out:   waves_up.py RUN chi nq nr part top"""
import sys, time, numpy as np
import where_the_sign_is_heard as W, fields as F
from going_round import ortho
run, chi, nq, nr, part, top = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], float(sys.argv[6]); t0 = time.time(); D = W.history(run); X, w, _ = F.nodes(D, nq, nr)
if part in ("p", "m"):
    z = np.load("T_%s/clean_0_%d_%s.npz" % (run, 1 if part == "p" else -1, chi)); q = z["v"] <= top; v, c = z["v"][q], z["c"][q]; wv = F.Waves(D, int(z["L"]), X); f = {s: np.stack([wv(0, x, s, y)[:, 0] for x, y in zip(v, c)], 1) for s in (0, 1, 2)}; A = ortho(f[0], w, .02, v); out = {"v": v, **{"f%d" % s: np.einsum("pia,ij->pja", f[s], A).astype(np.float32) for s in f}}
else:
    n = int(part); z = np.load("T_%s/clean_%d_0_%s.npz" % (run, n, chi)); q = z["v"] <= top; v, c = z["v"][q], z["c"][q]; wv = F.Waves(D, int(z["L"]), X); f, g = {}, {}
    for s in range(n, 3): f[s] = np.stack([wv(n, x, s, y)[:, 0] for x, y in zip(v, c)], 1).astype(np.float32); g[s] = np.stack([wv(n, x, s, y, -1)[:, 0] for x, y in zip(v, c)], 1).astype(np.float32)
    A = ortho(np.concatenate([f[n], g[n]], 2) / 2 ** .5, w, .02, v); out = {"v": v}
    for s in f: out["E%d" % s] = np.einsum("pia,ij->pja", (f[s] + g[s]) / 2 ** .5, A).astype(np.float32); out["O%d" % s] = np.einsum("pia,ij->pja", (f[s] - g[s]) / 2 ** .5, A).astype(np.float32)
np.savez("F_%s/%s_%s_%d%d.npz" % (run, part, chi, nq, nr), **out); print(run, chi, part, nq, nr, "waves", len(v), "%.0f s" % (time.time() - t0), flush=True)
