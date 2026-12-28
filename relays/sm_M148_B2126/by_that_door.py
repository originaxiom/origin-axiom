"""M148: matter's own law has a term at a special point p that turns the label 3/2 into 1/2, m q q q with one difference. What comes to the block of the bendings, beside m q q q?
The bending with the sign moved:  X = A_ak(p) D_k u_a(p), u = G curl(B w);  the one without:  Y = B_ak(p) D_k u'_a(p), u' = G curl(A w).  G is the inverse of d d* + d* d: what spreads from p on the space without ends, summed over time, carried into the cell (THE_LETTERS_WEIGHT.md), here with its difference at p.  curl(B w)_c = eps_cka (D_k w_b) B_ba, for the waves are light.
Known case: u = grad f, f = tr A B, which comes from grad (6 f - 2 D A . D B).     python3 by_that_door.py RUN chi"""
import os, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import qmc
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "sm_thoughts_2026-12-24", "the_letters_weight")]
from the_letters_weight import O, A2, R, ETA, unit, frames, powers, spread
lev = O.lev; TIMES = (.4, .7, 1.)
def study(run, chi, m=16, lmax=13, deg=12, h=1e-2, seed=1):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); vol, inner = O.volume(D, 60000, 5)[:2]; Y = A2.points(D) @ np.eye(4); Y[0, 1] += 1e-5; Y /= np.sqrt(np.einsum("pi,ij,pj->p", Y, ETA, Y))[:, None]; Z = np.concatenate([Y, inner[:2600]]); F = frames(Z); n = len(Z) - 2
    cA, cB, cw = O.solve(D, chi, 3, lmax)[0][:, :2], O.solve(D, (0, 0), 3, lmax)[0][:, :2], O.solve(D, chi, 0, lmax)[0][:, :1]
    def waves(Z, F): t = lambda c: np.einsum("pmnj,pma,pnb->pabj", O.field(D, c, Z, 3, 2, lmax), F, F, optimize=True); return t(cA), t(cB), np.einsum("pmj,pma->paj", O.field(D, cw, Z, 0, 1, lmax), F)
    A, B, s = waves(Z, F); w = np.ones(n) / n; nA, nB, ns = unit(A[2:], w), unit(B[2:], w), unit(s[2:], w); A, B, s = A @ nA, B @ nB, (s @ ns)[..., 0]; dA, dB, dw = (np.zeros((len(Z), 3) + q.shape[1:]) for q in (A, B, s))
    for k in range(3):
        q = []
        for r in (h, -h): Zk = np.cosh(r) * Z + np.sinh(r) * F[:, :, k]; Fk = F.copy(); Fk[:, :, k] = np.sinh(r) * Z + np.cosh(r) * F[:, :, k]; q.append(waves(Zk, Fk))
        dA[:, k], dB[:, k], dw[:, k] = (q[0][0] - q[1][0]) @ nA / (2 * h), (q[0][1] - q[1][1]) @ nB / (2 * h), ((q[0][2] - q[1][2]) @ ns)[..., 0] / (2 * h)
    f = np.einsum("pabi,pabj->pij", A, B); src = np.concatenate([np.einsum("cka,pkb,pbaj->pcj", lev, dw, B).reshape(-1, 6), np.einsum("cka,pkb,pbaj->pcj", lev, dw, A).reshape(-1, 6), (6 * f - 2 * np.einsum("pkabi,pkabj->pij", dA, dB)).reshape(-1, 4), f.reshape(-1, 4)], 1); co = np.linalg.lstsq(powers(Z[2:], deg), src[2:], rcond=None)[0]; fit = lambda y: powers(y, deg) @ co
    def grad(y, E, c, r=1e-3): return np.stack([(fit(np.cosh(r) * y + np.sinh(r) * E[:, :, k])[:, c] - fit(np.cosh(r) * y - np.sinh(r) * E[:, :, k])[:, c]) / (2 * r) for k in range(3)], 1)
    r = np.concatenate([np.geomspace(3e-3, .1, 200), np.linspace(.1, 8, 1300)[1:]]); K = {T: [CubicSpline(r, q) for q in spread(T, r)] for T in TIMES}; Fr, Gr = K[TIMES[-1]]; dens = (np.abs(Fr(r)) + 2 * np.abs(Gr(r))) * np.sinh(r) ** 2 * (1 + 1 / r); cum = np.concatenate([[0], np.cumsum((dens[1:] + dens[:-1]) / 2 * np.diff(r))]); q = qmc.Sobol(3, seed=seed).random_base2(m); rho = np.interp(q[:, 0] * cum[-1], cum, r); ct, ph = 2 * q[:, 1] - 1, 2 * np.pi * q[:, 2]; nn = np.stack([np.sqrt(1 - ct ** 2) * np.cos(ph), np.sqrt(1 - ct ** 2) * np.sin(ph), ct], 1); wt = 4 * np.pi * cum[-1] * np.sinh(rho) ** 2 / np.interp(rho, r, dens) / len(rho)
    G = np.array([ETA @ l.T @ ETA for l, _ in D["elems"]]); rec = np.array([(chi[0] * e[0] + chi[1] * e[1]) % 2 for _, e in D["elems"]]); dot = lambda u, U: -np.einsum("...m,mn,...na->...a", u, ETA, U); res = []
    for p in (0, 1):
        x, E = Y[p], F[p]; y = np.cosh(rho)[:, None] * x + np.sinh(rho)[:, None] * (nn @ E.T); y0 = y.copy(); g = np.broadcast_to(np.eye(4), (len(y), 4, 4)).copy(); sgn = np.ones(len(y)); left = np.arange(len(y))
        while len(left):
            c = np.einsum("jm,pm->pj", G[:, 0], y0[left]); j = c.argmin(1); go = c[np.arange(len(left)), j] < y0[left, 0] - 1e-10; left, j = left[go], j[go]; y0[left] = np.einsum("pmn,pn->pm", G[j], y0[left]); g[left] = np.einsum("pmn,pnk->pmk", G[j], g[left]); sgn[left] *= 1 - 2 * rec[j]
        E0 = frames(y0); Ey = np.einsum("mn,pkn,kl,pla->pma", ETA, g, ETA, E0); S = fit(y0); gr = grad(y0, E0, slice(12, 16)); S = [S[:, :6].reshape(-1, 3, 2) * sgn[:, None, None], S[:, 6:12].reshape(-1, 3, 2), gr * sgn[:, None, None]]
        def kern(T, k, e):                                                              # what spreads, from the point moved by e along k, frame carried along
            xx = np.cosh(e) * x + np.sinh(e) * E[:, k]; Ex = E.copy(); Ex[:, k] = np.sinh(e) * x + np.cosh(e) * E[:, k]; c = np.einsum("m,mn,pn->p", xx, ETA, y); d = np.arccosh(np.maximum(c, 1 + 1e-12)); sh = np.sinh(d)[:, None]; nx, ny = (y - c[:, None] * xx) / sh, (c[:, None] * y - xx) / sh; al, be, nb = dot(nx, Ex), dot(ny, Ey), dot(nx, Ey); a, b = K[T][0](np.clip(d, r[0], r[-1])), K[T][1](np.clip(d, r[0], r[-1]))
            return b[:, None, None] * (-np.einsum("ma,mn,pnb->pab", Ex, ETA, Ey) + al[:, :, None] * (be - nb)[:, None, :]) + (a - b)[:, None, None] * al[:, :, None] * be[:, None, :]
        near = rho > 6e-3; one = {}
        for T in TIMES:
            dK = np.stack([(kern(T, k, 1e-3) - kern(T, k, -1e-3)) / 2e-3 for k in range(3)], 1) * (wt * near)[:, None, None, None]; du = [np.einsum("pkab,pbj->kaj", dK, q) for q in S]
            one[T] = (np.einsum("aki,kaj->ij", A[p], du[0]), np.einsum("akj,kai->ij", B[p], du[1]), np.einsum("aki,kaj->ij", A[p], du[2]))
        e = .05; steps = [np.zeros(3)] + [q * e * np.eye(3)[k] for k in range(3) for q in (1, -1)] + [e * (a * np.eye(3)[k] + b * np.eye(3)[l]) for k in range(3) for l in range(k) for a, b in ((1, 1), (-1, -1), (1, -1), (-1, 1))]; ln = np.array([max(np.linalg.norm(v), 1e-12) for v in steps]); ys = np.cosh(ln)[:, None] * x + (np.sinh(ln) / ln)[:, None] * (np.array(steps) @ E.T); aa, bb, _ = waves(ys, frames(ys)); ff = np.einsum("pabi,pabj->pij", aa @ nA, bb @ nB).reshape(len(ys), 4)          # f around p from the waves themselves (the second point lies on the wall of the cell)
        hess = np.zeros((3, 3, 4)); n_ = 7
        for k in range(3):
            hess[k, k] = (ff[1 + 2 * k] + ff[2 + 2 * k] - 2 * ff[0]) / e ** 2
            for l in range(k): hess[k, l] = hess[l, k] = (ff[n_] + ff[n_ + 1] - ff[n_ + 2] - ff[n_ + 3]) / (4 * e ** 2); n_ += 4
        res.append((one, np.einsum("aki,kaj->ij", A[p], hess)))
    C = np.einsum("abc,padi,pdbj,pc->ij", lev, A[2:], B[2:], s[2:]) / n; pp = np.einsum("pabj,pa,pb->j", B[2:], s[2:], s[2:]) / n; u, _, vt = np.linalg.svd(C); i = int(np.argmin(np.abs(vt @ pp))); return vol, res, np.array([u[:, 1 - i], u[:, i]]), np.array([vt[1 - i], vt[i]])
if __name__ == "__main__":
    run, chi = sys.argv[1], tuple(int(c) for c in sys.argv[2]); vol, res, al, be = study(run, chi); turn = lambda M: al @ M @ be.T; sh = lambda M: " ".join("%+.3f" % v for v in M.ravel())
    for p, (one, known) in enumerate(res):
        for T in TIMES: print("%s %s point %d, time %.1f | X (other-other, other-lone, lone-other, lone-lone): %s | Y: %s | known case: %s, has to be %s" % (run, sys.argv[2], p + 1, T, sh(turn(one[T][0])), sh(turn(one[T][1])), sh(one[T][2]), sh(known.reshape(2, 4) if known.ndim == 2 else known)))
    X_, Y_ = (sum(turn(one[1.][q]) for one, _ in res) * 1.2247 / vol for q in (0, 1)); print("%s %s volume %.2f | both points together, over m q q q and the size with the step: X %s | Y %s | X + Y %s" % (run, sys.argv[2], vol, sh(X_), sh(Y_), sh(X_ + Y_)))
