"""WHERE_THE_SIGN_IS_HEARD.md, section 2: how large the light waves are at the two special points, beside their mean over the history; and what the legs of the ten and of the five-bar then make of the two tables.   python3 at_the_two_points.py [histories]   (about 10 s for one)"""
import sys, time
import numpy as np
import one_alone as O
ETA = O.ETA
def points(D):
    T = np.diag([1., -1, -1, -1]); G = [np.eye(4)] + [g for g, _ in D["group"]]; pts = []
    for g in G:
        w, v = np.linalg.eig(g @ T); i = [k for k in range(4) if abs(w[k] - 1) < 1e-7 and (v[:, k].conj() @ ETA @ v[:, k]).real > 1e-9]
        if len(i) == 1: p = v[:, i[0]].real; p = p / np.sqrt(p @ ETA @ p) * np.sign(p[0]); pts.append(p)
    pts.sort(key=lambda p: p[0]); o = pts[0]; far = [p for p in pts if min(o @ ETA @ (h @ p) for h in G) > 1 + 1e-6]; return np.array([o, far[0]])
def unit_with(F):
    n = F.shape[-1]; A = F.reshape(len(F), -1, n); w, v = np.linalg.eigh(np.einsum("pin,pim->nm", A, A) / len(F)); return v / np.sqrt(w)
def study(run, lmax=13, n=9000):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); P = O.inner_points(D, n, 9); Y = points(D) @ np.eye(4); Y[0, 1] += 1e-5; E, Ey = O.frames(P), O.frames(Y); out = []
    def bends(chi):
        F, d, _ = O.solve(D, chi, 3, lmax); f = lambda Z, e: np.einsum("pmnj,pma,pnb->pabj", O.field(D, F[:, :2], Z, 3, 2, lmax), e, e); a, y = f(P, E), f(Y, Ey); N = unit_with(a); return a @ N, y @ N, d
    B, By, d0 = bends((0, 0))
    for chi in ((0, 1), (1, 0), (1, 1)):
        if O.after(run, chi) != chi: continue
        A, Ay, d1 = bends(chi); C, dc, _ = O.solve(D, chi, 0, lmax); s, sy = (np.einsum("pmj,pma->paj", O.field(D, C[:, :1], Z, 0, 1, lmax), e) for Z, e in ((P, E), (Y, Ey))); N = unit_with(s); s, sy = (s @ N)[..., 0], (sy @ N)[..., 0]
        HA = np.einsum("pabi,pabj->ij", Ay, Ay); HB = np.einsum("pabi,pabj->ij", By, By); hw = (sy ** 2).sum(); c = np.einsum("abc,padi,pdbj,pc->ij", O.lev, A, B, s) / len(P); cc = (c ** 2).sum(); R = lambda a, b: a * HA @ c + b * c @ HB; ds = 2 * (c * (R(12 / 5, 18 / 5) - R(18 / 5, 12 / 5))).sum() / cc
        out.append((chi, hw, np.linalg.eigvalsh(HA), np.linalg.eigvalsh(HB), 2 + np.trace(HB) - hw - np.trace(HA), ds, d0[1], d1[1], dc[0]))
    return out
if __name__ == "__main__":
    for run in sys.argv[1:]:
        t = time.time()
        for chi, hw, a, b, tot, ds, e0, e1, ec in study(run): print("%-9s %s | at the two points together: step %.2f, bendings with the sign %.2f %.2f, without %.2f %.2f, size 2 | without less with: %+.2f | the bendings' own table, e beside d: %+.2f | the waves close to %.0e %.0e %.0e | %.0f s" % (run, "%d%d" % chi, hw, *a, *b, tot, ds, e0, e1, ec, time.time() - t), flush=True)
