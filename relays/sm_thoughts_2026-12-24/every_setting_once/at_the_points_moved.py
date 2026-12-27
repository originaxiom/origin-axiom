"""EVERY_SETTING_ONCE.md, second part: the squares of the light waves at the two special points (at_the_two_points.py) with its settings moved.     python3 at_the_points_moved.py RUN ..."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, ".."), os.path.join(H, "..", "another_road")]
import one_alone as O, at_the_two_points as A2, another_road as R
def study(D, run, lmax, rule, h):
    if rule: P, wt = R.places(R.clean(D)); wt = wt / wt.sum()
    else: P = O.inner_points(D, 9000, 9); wt = np.ones(len(P)) / len(P)
    Y = A2.points(D) @ np.eye(4); Y[0, 1] += 1e-5; E, Ey = O.frames(P), O.frames(Y); out = []; U = lambda F: (lambda G: (lambda w, v: v / np.sqrt(w))(*np.linalg.eigh(G)))(np.einsum("p,pin,pim->nm", wt, F.reshape(len(F), -1, F.shape[-1]), F.reshape(len(F), -1, F.shape[-1])))
    def bends(chi):
        F = O.solve(D, chi, 3, lmax)[0]; f = lambda Z, e: np.einsum("pmnj,pma,pnb->pabj", O.field(D, F[:, :2], Z, 3, 2, lmax, h), e, e); a, y = f(P, E), f(Y, Ey); N = U(a); return a @ N, y @ N
    B, By = bends((0, 0))
    for chi in ((0, 1), (1, 0), (1, 1)):
        if O.after(run, chi) != chi: continue
        A, Ay = bends(chi); C = O.solve(D, chi, 0, lmax)[0]; s, sy = (np.einsum("pmj,pma->paj", O.field(D, C[:, :1], Z, 0, 1, lmax, h), e) for Z, e in ((P, E), (Y, Ey))); N = U(s); s, sy = (s @ N)[..., 0], (sy @ N)[..., 0]; HA, HB = (np.einsum("pabi,pabj->ij", y, y) for y in (Ay, By)); hw = (sy ** 2).sum()
        c = np.einsum("p,abc,padi,pdbj,pc->ij", wt, O.lev, A, B, s); Q = lambda a, b: a * HA @ c + b * c @ HB; out.append((chi, 2 + np.trace(HB) - hw - np.trace(HA), 2 * (c * (Q(12 / 5, 18 / 5) - Q(18 / 5, 12 / 5))).sum() / (c ** 2).sum()))
    return out
SET = (("as it is", 13, 0, 2e-3), ("17 partial waves", 17, 0, 2e-3), ("the rule for places", 13, 1, 2e-3), ("step 0.001", 13, 0, 1e-3), ("step 0.004", 13, 0, 4e-3), ("17, and the rule", 17, 1, 2e-3))
if __name__ == "__main__":
    for run in sys.argv[1:]:
        X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); res = [(n, study(D, run, l, r, h)) for n, l, r, h in SET]
        for i, (chi, _, _) in enumerate(res[0][1]): print("%-9s %d%d | D: %s | the bendings' own table, e beside d: %s" % (run, *chi, ", ".join("%s %+.3f" % (n, x[i][1]) for n, x in res), ", ".join("%+.3f" % x[i][2] for n, x in res)), flush=True)
