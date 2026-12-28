"""After M98 (sm3): neither half of the premise.  Matter's motion may be any of the 13: then the step is a mixture of its two shapes, label 1/2 and label 3/2, with any share, one for the ten and another for the five-bar.  The term that gives mass may join as it likes, 13 ways.  Do the long relation and the four relations for the neutral ones stand?  Real waves, everything else drawn at random.     python3 without_either_half.py"""
import numpy as np
import joined_terms as J
from joined_terms import O, R, unit, s2, eps2, sig, table, draw, long_one
rng = J.rng
def neutral(D, M1, M3, Me):
    """the light neutral table in the basis of the e-kinds, laid beside A l_i + (B (l_i + l_j) + G) s_i s_j; what is left, over the table"""
    n = D @ np.diag([1 / M1, 1 / M3, 1 / M3]) @ D.T; x, m, _ = np.linalg.svd(Me.T); l = m ** 2; n = x.conj().T @ n @ x.conj(); s = x[0].conj(); i, j = np.triu_indices(3); A = np.stack([l[i] * (i == j), (l[i] + l[j]) * s[i] * s[j], s[i] * s[j]], 1).astype(complex); y = n[i, j]; a = np.linalg.lstsq(A, y, rcond=None)[0]; wrong = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); wrong = (wrong + wrong.T)[i, j]; b = np.linalg.lstsq(A, wrong, rcond=None)[0]
    return np.linalg.norm(A @ a - y) / np.linalg.norm(y), np.linalg.norm(A @ b - wrong) / np.linalg.norm(wrong)
if __name__ == "__main__":
    for run, chi in (("LFLFFFF", (0, 1)), ("LLFLFFFF", (0, 1)), ("FFFFFL", (1, 1))):
        X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D, 12, 24, 6); w = w / w.sum(); F = O.frames(P); n = len(P); bend = lambda c: (lambda f: f @ unit(f, w))(np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, 15)[0][:, :2], P, 3, 2, 15), F, F)); up = lambda T: (np.einsum("pmiq,mta->ptaiq", T, sig) / 2 ** .5).reshape(n, 12, 2)
        s = np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, 15)[0][:, :1], P, 0, 1, 15), F); phi = (s @ unit(s, w))[..., 0]; size = (np.einsum("ita,p->ptai", sig, np.ones(n)) / 6 ** .5).reshape(n, 12, 1); half = (np.einsum("pm,mts,isu,ua->ptai", phi, s2, s2, eps2) / 6 ** .5).reshape(n, 12)
        # the other shape of the step.  With one one-form phi only two waves of whole spin 1 can be made, eps phi_i and (sigma_j eps) eps_jim phi_m; the label 1/2 is (first + i second) over the root of 6, so the label 3/2 is what is at right angles to it, 3 first - root 6 half
        three = 3 * np.einsum("pi,ta->ptai", phi, eps2).reshape(n, 12) - 6 ** .5 * half; three = three / np.sqrt(w @ (np.abs(three) ** 2).sum(1)); half = half / np.sqrt(w @ (np.abs(half) ** 2).sum(1))
        by_square = lambda f: float(w @ (np.abs(np.einsum("ab,pb->pa", J.LABEL, f)) ** 2).sum(1)) ** .5
        Bs, B0 = up(bend(chi)), up(bend((0, 0))); mix = lambda: (lambda a, b: a * half + b * three)(*(lambda z: z / np.linalg.norm(z))(rng.normal(size=2) + 1j * rng.normal(size=2))); r = []
        for _ in range(60):
            Q, L, N = np.concatenate([mix()[..., None], Bs], -1), np.concatenate([mix()[..., None], Bs], -1), np.concatenate([size, B0], -1); Tu, Td, Tn = draw(True)[0], draw(False)[0], draw(False)[0]; Mu, Md, Me, Dn = table(Tu, Q, N, phi, w), table(Td, Q, N, phi, w), table(Td, N, L, phi, w), table(Tn, L, N, phi, w); mu = np.linalg.svd(Mu, compute_uv=False); a, b = neutral(Dn, *(rng.normal(size=2) + 1j * rng.normal(size=2)), Me); r.append((mu[1] / mu[0], long_one(Mu, Md, Me)[0], long_one(Mu, Md, Me + .1 * np.abs(Me).max() * rng.normal(size=(3, 3)))[0], a, b))
        r = np.median(np.array(r), 0); print("%-9s %d%d | own spin and direction together, squared, on the two shapes of the step: %.4f and %.4f, at right angles to %.0e | second u-kind over the first %.0e | the long relation off by %.0e, control %.0e | the neutral table off its form by %.0e, a table at random by %.1f" % (run, *chi, by_square(half), by_square(three), abs(w @ (half.conj() * three).sum(1)), *r))
