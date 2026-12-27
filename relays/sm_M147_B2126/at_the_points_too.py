"""M147: the same two sentences, and the lone d-kind's share, with a term of the law at the two special points: the histories' own waves there (relays/sm_M146_P952/at_the_points.py), laws at random, masses far apart, nothing going round.
python3 at_the_points_too.py RUN ..."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "sm_M146_P952"))
from at_the_points import O, A2, R, tab, unit, sig, s2, eps2
rng = np.random.default_rng(152); K = 80000; C4 = np.array([1., .3, .7, -.4])
def shape(run, lmax=17):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D); w = w / w.sum(); Y = A2.points(D) @ np.eye(4); Y[0, 1] += 1e-5; Z = np.concatenate([P, Y]); F = O.frames(Z); n = len(P)
    bend = lambda c: (lambda f: f @ unit(f[:n], w))(np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], Z, 3, 2, lmax), F, F)); B = bend((0, 0)); up = lambda T: np.einsum("pmiq,mta->ptaiq", T, sig) / 2 ** .5; size = np.einsum("ita,p->ptai", sig, np.ones(len(Z))) / 6 ** .5
    for chi in ((1, 1), (1, 0), (0, 1)):
        if O.after(run, chi) != chi: continue
        A = bend(chi); s = np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], Z, 0, 1, lmax), F); phi = (s @ unit(s[:n], w))[..., 0]; st = np.einsum("pm,mts,isu,ua->ptai", phi, s2, s2, eps2) / 6 ** .5; Qw, U = np.concatenate([st[..., None], up(A)], -1), np.concatenate([size[..., None], up(B)], -1)
        L, M = tab(Qw[:n], U[:n], phi[:n], C4, w), tab(Qw[n:], U[n:], phi[n:], C4, np.ones(2) / 2); u, x, vt = np.linalg.svd(L[1:, 1:]); row = L[0, 1:]; i = int(np.argmin(np.abs(vt.conj() @ row))); al = np.array([u[:, 1 - i], u[:, i]]); be = np.array([vt[1 - i], vt[i]])                # first the other one, then the lone one
        n0 = abs(L[0, 0]); f = lambda T: (abs(T[0, 0]) / n0, (be.conj() @ T[0, 1:]) / n0, (al.conj() @ T[1:, 1:] @ be.conj().T) / n0); yield chi, f(L), f(M)
law = lambda wide: 10 ** rng.uniform(-wide, 0, K) * np.exp(2j * np.pi * rng.uniform(size=K)); sv = lambda M: np.linalg.svd(M, compute_uv=False)[:, ::-1]; Q = lambda x: " ".join("%.3f" % v for v in np.quantile(x, (.5, .9, .99)))
if __name__ == "__main__":
    for run in sys.argv[1:]:
        for chi, (a, p, C), (a_, k, M) in shape(run):
            q = np.linalg.norm(p); lone_left = abs(p[1]) / q; p = np.array([p[0], 0]); C = np.diag(np.diag(C)); print("%s, %d%d | the row at the points: along %.2f, across %.2f; the block there, over the size with the step: other-other %.2f, lone-lone %.2f, joining the two %.2f %.2f (the law's block: %.2f, %.2f)" % (" ".join(run), *chi, abs(k[0]), abs(k[1]), abs(M[0, 0]), abs(M[1, 1]), abs(M[0, 1]), abs(M[1, 0]), abs(C[0, 0]), abs(C[1, 1])), flush=True)
            for wide in (2, 3):
                y1, y2, y3, y4, ye = (law(wide) for _ in range(5)); w1, w2, w3, w4 = (law(.5) for _ in range(4)); z1, z2 = law(wide), law(wide)
                def both(t):
                    D, E = np.zeros((K, 3, 3), complex), np.zeros((K, 3, 3), complex); D[:, 0, 0] = y1 * a + t * w1 * a_; D[:, 0, 1:] = y2[:, None] * p + t * w2[:, None] * k; B_ = y4[:, None, None] * C + t * w4[:, None, None] * M; D[:, 1:, 1:] = B_; E[:, 0, 0] = ye * a + t * w1 * a_; E[:, 1:, 0] = y3[:, None] * p + t * w3[:, None] * k; E[:, 1:, 1:] = -B_.transpose(0, 2, 1); return D, E
                D, E = both(0.); m, l = sv(D), sv(E); far = (m[:, 1] > 4 * m[:, 0]) & (m[:, 2] > 8 * m[:, 1]) & (l[:, 1] > 4 * l[:, 0]) & (l[:, 2] > 8 * l[:, 1]); heavy, light = m[far, 2], m[far, 0]
                for t in (0., .0003, .001, .003, .01, .03):
                    D, E = both(t); D, E = D[far], E[far]; m, l = sv(D), sv(E); r = np.log(l[:, :2] / m[:, :2]); off = np.abs(r).min(1); win = (r[:, 0] * r[:, 1] < 0) & (off > np.log(1.1)); w = np.linalg.svd(D)[0][:, :, ::-1]; j = np.argmax(np.abs(w[:, 2, :2]), 1); sh = np.abs(w[np.arange(len(w)), 0, j])
                    print("     laws over %d powers of ten (%5d far apart), the term %.4f beside a law's number of one (in the middle %.4f of the heaviest, %.2f of the lightest) | the nearer pair off the rule by more than 1.03, 1.1, 1.3 in %3.0f %3.0f %3.0f of a thousand | looks like a no to the second sentence in %.1f | root of the lone one's share over the term: %s" % (wide, far.sum(), t, np.median(t / heavy), np.median(t / light), *(1000 * (off > np.log(f)).mean() for f in (1.03, 1.1, 1.3)), 1000 * win.mean(), Q(sh / t) if t else "-"), flush=True)
