"""A history's own numbers in the tables, all waves with mean square 1: p = <step . b . step>, C = <step . [bending with the sign, bending without]>; |p|^2, s = |C|^2, n = |C on the direction that p does not have|^2, d = det(C)^2.   numbers.py RUN sign_a sign_b [lmax] [seed]"""
import sys, json
sys.path.insert(0, "..")
import numpy as np, one_alone as O
from scipy.stats import qmc
def even_points(D, m, seed):
    '''points laid evenly in the cell (Sobol), 2^m thrown into the ball about it'''
    q = qmc.Sobol(3, seed=seed).random_base2(m); R = D["radius"]; grid = np.linspace(0, R, 8001); cum = (np.sinh(2 * grid) / 2 - grid) / 2; r = np.interp(q[:, 0] * cum[-1], cum, grid); z = 2 * q[:, 1] - 1; f = 2 * np.pi * q[:, 2]; h = np.sqrt(1 - z * z); X = np.column_stack([np.cosh(r), np.sinh(r) * h * np.cos(f), np.sinh(r) * h * np.sin(f), np.sinh(r) * z]); ok = np.ones(len(X), bool)
    for L, _ in D["elems"]: ok &= X @ ETA @ L[:, 0] >= X[:, 0] - 1e-12
    return 4 * np.pi * cum[-1] * ok.mean(), X[ok]
ETA = O.ETA
rows = json.load(open("../../sm_M136_B2122/rows.json"))
for r, (X, sg) in rows.items(): O.FOUND.setdefault(r, ([complex(*z) for z in X], tuple(sg)))
run, chi = sys.argv[1], (int(sys.argv[2]), int(sys.argv[3])); lmax = int(sys.argv[4]) if len(sys.argv) > 4 else 13; seed = int(sys.argv[5]) if len(sys.argv) > 5 else 9; more = int(sys.argv[6]) if len(sys.argv) > 6 else 15; assert O.after(run, chi) == chi
if run in O.FOUND and "--sharp" not in sys.argv: X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg)
else:
    import cell_sharp; Z, sg = json.load(open("shape_%s.json" % run)); D = next(D for D in (cell_sharp.cell(run, [complex(*z) for z in Z], tuple(sg), r, short=3.2, say=lambda *a, **k: None) for r in (4.8, 5.4, 6.)) if D)
vol, Y = even_points(D, more, seed); E = O.frames(Y); N = len(Y)
def unit(F): S = F.shape; F = F.reshape(N, -1, S[-1]); w, v = np.linalg.eigh(np.einsum("pin,pim->nm", F, F) / N); return (F @ (v / np.sqrt(w))).reshape(S)
s = unit(np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], Y, 0, 1, lmax), E))[..., 0]; bend = lambda c: unit(np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], Y, 3, 2, lmax), E, E)); b0, b1 = bend((0, 0)), bend(chi)
p = np.einsum("pi,pj,pijk->k", s, s, b0) / N; C = np.einsum("ikl,pijm,pjkn,pl->mn", O.lev, b1, b0, s) / N; P2 = p @ p; e = p / np.sqrt(P2); o = np.array([-e[1], e[0]]); S = (C ** 2).sum(); n = ((C @ o) ** 2).sum(); d = np.linalg.det(C) ** 2
quart = lambda f: float((f ** 2).mean()); s2 = (s ** 2).sum(1); B0, B1 = (b0 ** 2).sum((1, 2)), (b1 ** 2).sum((1, 2)); u = np.linalg.eigvalsh(np.einsum("pn,pm->nm", np.einsum("pi,pj,pijk->pk", s, s, b0), np.einsum("pi,pj,pijk->pk", s, s, b0)) / N)
out = dict(run=run, sign="%d%d" % chi, vol=vol, p2=P2, s=S, n=n, d=d, C=C.tolist(), p=p.tolist(), s4=float((s2 ** 2).mean())); json.dump(out, open("num_%s_%d%d%s.json" % (run, *chi, ("" if seed == 9 else "_again") + ("" if lmax == 13 else "_l%d" % lmax)), "w"))
print("%-10s %d%d  volume %6.3f | |p|^2 %.4f  s %.4f  n %.4f  s - n %.4f  root d %.4f | (s - n) n / d %.3f | <step^4> %.3f | s + 2 |p|^2 %.4f  s + |p|^2 %.4f" % (run, *chi, vol, P2, S, n, S - n, np.sqrt(d), (S - n) * n / d, out["s4"], S + 2 * P2, S + P2), flush=True)
