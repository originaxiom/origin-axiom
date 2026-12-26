import sys, time, pickle
import numpy as np
import where_the_sign_is_heard as W, one_alone as O, fields as F, going_round as R, by_time as B
run, chi, nq, nr, top = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); Ts = np.array([float(x) for x in sys.argv[6].split(",")]); t0 = time.time(); D = W.history(run); X, w, _ = F.nodes(D, nq, nr); L = 31
P = R.Class(D, run, "00", X, w, L, top, nq, nr); M = R.Class(D, run, chi, X, w, L, top, nq, nr); print("%s: places %d, volume off %.1e, waves of matter %d %d | %d %d, of the force %d, %d (%.0f s)" % (run, len(w), w.sum() / D["vol"] - 1, *(len(c.matter[j]["m"]) for c in (P, M) for j in (.5, 1.5)), P.a[1].shape[1], M.a[1].shape[1], time.time() - t0), flush=True)
# the light waves at the two points: the middle, and the other place that a motion of the history with the turn keeps
import importlib.util
T = np.diag([1., -1, -1, -1]); pts = []
for g, _ in D["group"]:
    v, u = np.linalg.eig(g @ T); i = [k for k in range(4) if abs(v[k] - 1) < 1e-7 and (u[:, k].conj() @ O.ETA @ u[:, k]).real > 1e-9]
    if len(i) == 1: p = u[:, i[0]].real; pts.append(p / np.sqrt(p @ O.ETA @ p) * np.sign(p[0]))
pts.sort(key=lambda p: p[0]); far = [p for p in pts if min((h @ p)[0] for h, _ in D["group"]) > 1 + 1e-6][0]; Y = np.array([[np.sqrt(1 + 1e-8), 0, 0, 1e-4], far]); wy = F.Waves(D, L, Y)
def same_basis(cl, key, s, n):
    """the light waves of the class at the two points, in the basis that the class uses"""
    c = np.load("T_%s/stand_%s.npz" % (run, key)); wv = F.Waves(D, L, X[:1500]); c = c["bend" if n == 2 else "step"]; a = np.stack([wv(n, 0., s, y)[:, 0] for y in c], 1); b = (cl.bend if n == 2 else cl.step[:, None])[:1500]; A = np.linalg.lstsq(a.transpose(0, 2, 1).reshape(-1, a.shape[1]), b.transpose(0, 2, 1).reshape(-1, b.shape[1]), rcond=None)[0]; f = np.stack([wy(n, 0., s, y)[:, 0] for y in c], 1); return np.einsum("pia,ij->pja", f, A) * D["vol"] ** .5
yb, ya, ys = same_basis(P, "00", 2, 2), same_basis(M, chi, 2, 2), same_basis(M, chi, 1, 1); HB, HA, HS = (np.einsum("pia,pja->ij", y, y) for y in (yb, ya, ys))
print("at the two points: step %.3f, bendings with the sign %s, without %s" % (HS[0, 0], np.round(np.linalg.eigvalsh(HA), 3), np.round(np.linalg.eigvalsh(HB), 3)), flush=True)
kinds = sys.argv[7] if len(sys.argv) > 7 else "de"; out = B.sums(P, M, w, D["vol"], M.step, M.step2, Ts, kinds); pickle.dump(dict(out=out, Ts=Ts, HA=HA, HB=HB, HS=HS, ya=ya, yb=yb, ys=ys, top=top, nq=nq, nr=nr, run=run, chi=chi), open("T_%s/time_%s_%d%d_%.1f%s.pkl" % (run, chi, nq, nr, top, "" if len(sys.argv) < 8 else "_" + kinds), "wb")); print("%.0f s" % (time.time() - t0))
