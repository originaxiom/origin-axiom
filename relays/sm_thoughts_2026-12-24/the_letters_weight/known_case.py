"""THE_LETTERS_WEIGHT.md: the same sums where the answer is known. For u = B w the thing that it comes from is S = 3 u - 2 D B . D w (cost of B 3, of w 2, and the curving -2); so (G S)(x) has to be u(x) less its part of the light wave.
python3 known_case.py RUN chi"""
import sys
import numpy as np
from the_letters_weight import O, A2, R, ETA, unit, frames, powers, thrown, carried, TIMES
def known(run, chi, lmax=15, m=17, deg=13, h=1e-2):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D, 14, 28, 6); w = w / w.sum(); Y = A2.points(D) @ np.eye(4); Y[0, 1] += 1e-5; Y /= np.sqrt(np.einsum("pi,ij,pj->p", Y, ETA, Y))[:, None]; near = O.inner_points(D, 6000, 5)[:2600]; Z = np.concatenate([P, Y, near]); F = frames(Z); n = len(P); cB, cw = O.solve(D, (0, 0), 3, lmax)[0][:, :2], O.solve(D, chi, 0, lmax)[0][:, :1]
    def waves(Z, F): return np.einsum("pmnj,pma,pnb->pabj", O.field(D, cB, Z, 3, 2, lmax), F, F, optimize=True), np.einsum("pmj,pma->paj", O.field(D, cw, Z, 0, 1, lmax), F)
    B, s = waves(Z, F); nB, ns = unit(B[:n], w), unit(s[:n], w); B, s = B @ nB, (s @ ns)[..., 0]; S = 3 * np.einsum("pabj,pb->paj", B, s); u = np.einsum("pabj,pb->paj", B, s)
    for k in range(3):
        q = []
        for r in (h, -h): Zk = np.cosh(r) * Z + np.sinh(r) * F[:, :, k]; Fk = F.copy(); Fk[:, :, k] = np.sinh(r) * Z + np.cosh(r) * F[:, :, k]; q.append(waves(Zk, Fk))
        S -= 2 * np.einsum("pabj,pb->paj", (q[0][0] - q[1][0]) @ nB / (2 * h), ((q[0][1] - q[1][1]) @ ns)[..., 0] / (2 * h))
    co = np.linalg.lstsq(powers(Z[n + 2:], deg), S[n + 2:].reshape(-1, 6), rcond=None)[0]; print("%s, %s | the mean of S along the light wave (nothing): %s" % (" ".join(run), "%d%d" % chi, np.round(np.einsum("p,paj,pa->j", w, S[:n], s[:n]), 3))); K, r, dens, cum, rho, nn = thrown(m, 1)
    for x in (0, 1):
        f = s[n + x]; y, a, b, al = carried(D, chi, Y[x], F[n + x], f, rho, nn); Sy = (powers(y, deg) @ co).reshape(-1, 3, 2); d = np.interp(rho, r, dens); want = np.einsum("aj,a->j", u[n + x], f) - (f @ f) * np.einsum("p,paj,pa->j", w, u[:n], s[:n])
        for T in TIMES: k1, k2 = (np.interp(rho, r, q) for q in K[T]); wt = 4 * np.pi * cum[-1] * np.sinh(rho) ** 2 / d / len(y); got = np.einsum("p,pa,paj->j", wt, (k1 * al)[:, None] * a + k2[:, None] * b, Sy); print("     point %d, up to time %.1f: %s, known %s" % (x + 1, T, np.round(got, 3), np.round(want, 3)))
if __name__ == "__main__": known(sys.argv[1], tuple(int(c) for c in sys.argv[2]))
