"""beside the plain neutral pair M(x1) the doublet's plain pair: loops with v = 2 M D + e D'. By hand it has two thirds of what it needs when the law is strong, in the shape of M'."""
import numpy as np, after_the_neutral_pair as P
x, w, K = P.x, P.w, P.K
for L in (2., 3., 5.):
    row = []
    for b1 in (.3, 1., 2., .8 * L):
        b, t = P.settle(b1, L, one=True, cover=True); ln = P.Line(b); S, W = P.times(L); free = np.array([np.exp(-s * P.k2).sum() for s in S]) ** 2; ns = (0, 1, 2, 3, 4, 5, 6, 7); us = [np.cos(n * x) for n in ns]; du = [-n * np.sin(n * x) for n in ns]; Q = np.zeros((len(ns),) * 2); G = np.array([[(w * a * c).sum() for c in us] for a in us]) * (2 * np.pi) ** 2
        for e in (1, -1):
            l, v, p = ln.lev[e]; V = [v.T @ P.mat(2 * ln.M * u + e * d) @ v for u, d in zip(us, du)]; E0 = np.exp(-np.outer(S, l)); E1, E2 = np.exp(-np.outer(np.outer(S, P.U).ravel(), l)), np.exp(-np.outer(np.outer(S, 1 - P.U).ravel(), l))
            for i in range(len(ns)):
                for j in range(len(ns)):
                    F = S * (E0 @ np.einsum("im,ij,jm->m", v, P.mat(us[i] * us[j]), v)) - S ** 2 / 2 * ((((E1 @ (V[i] * V[j])) * E2).sum(1)).reshape(len(S), -1) @ P.WU); Q[i, j] += (W * S ** -3. * F * free * 2).sum() / 8 * 2
        c = np.linalg.inv(np.linalg.cholesky(G)); l, u = np.linalg.eigh(c @ Q @ c.T); sh = c.T @ u[:, -1]; d = np.array([0, b[0], 0, 3 * b[1], 0, 5 * b[2], 0, 7 * b[3]]); row.append("strength %.2f: %.5f (shape against M' %.0e)" % (P.start(L, one=True, cover=True) / t, l[-1] / t / 1.5, np.abs(sh / sh[1] - d / d[1]).max()))
    print("L = %.0f | " % L + " | ".join(row), flush=True)
