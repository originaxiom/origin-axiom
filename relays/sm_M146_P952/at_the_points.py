"""M146, second question: what can a term of the law at the two special points put into the tables of the d- and the e-kinds? The histories' own waves; the law's four numbers drawn at random. No measured number.
python3 at_the_points.py RUN ..."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); T_ = os.path.join(H, "..", "sm_thoughts_2026-12-24"); sys.path[:0] = [T_, os.path.join(T_, "another_road")]
import one_alone as O, at_the_two_points as A2, another_road as R
rng = np.random.default_rng(146); cx = lambda n: rng.normal(size=n) + 1j * rng.normal(size=n); s2, eps2 = np.array(O.s2), O.eps2; sig = np.array([x @ eps2 for x in s2]); BASE = np.array([O.FORMS(e) for e in np.eye(3)])
def tab(Q, U, phi, c, w): return np.einsum("p,ptaiq,ts,kaibj,pk,psbju->qu", w, Q, eps2, np.einsum("f,kfaibj->kaibj", c, BASE), phi, U, optimize=True)
def unit(F, w): A = F.reshape(len(F), -1, F.shape[-1]); x, v = np.linalg.eigh(np.einsum("p,pin,pim->nm", w, A, A)); return v / np.sqrt(x)
def look(run, lmax=17):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D); w = w / w.sum(); Y = A2.points(D) @ np.eye(4); Y[0, 1] += 1e-5; Z = np.concatenate([P, Y]); F = O.frames(Z); n = len(P)
    bend = lambda c: (lambda f: f @ unit(f[:n], w))(np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], Z, 3, 2, lmax), F, F)); B = bend((0, 0))
    up = lambda T: np.einsum("pmiq,mta->ptaiq", T, sig) / 2 ** .5; size = np.einsum("ita,p->ptai", sig, np.ones(len(Z))) / 6 ** .5
    for chi in ((0, 1), (1, 0), (1, 1)):
        if O.after(run, chi) != chi: continue
        A = bend(chi); s = np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], Z, 0, 1, lmax), F); phi = (s @ unit(s[:n], w))[..., 0]; st = np.einsum("pm,mts,isu,ua->ptai", phi, s2, s2, eps2) / 6 ** .5
        Q, U = np.concatenate([st[..., None], up(A)], -1), np.concatenate([size[..., None], up(B)], -1); along, at = slice(0, n), slice(n, n + 2); half = np.ones(2) / 2; worst = [0, 0]
        for _ in range(4):
            c = cx(4); Md, Me = tab(Q[at], U[at], phi[at], c, half), tab(U[at], Q[at], phi[at], c, half); big = np.abs(Md[1:, 1:]).max(); worst = [max(worst[0], np.abs(Md[1:, 0]).max() / big, np.abs(Me[0, 1:]).max() / big), max(worst[1], np.abs(Me[1:, 1:] + Md[1:, 1:].T).max() / big)]
        p = np.einsum("p,pabj,pa,pb->j", w, B[along], phi[along], phi[along]); k = np.einsum("pabj,pa,pb->j", B[at], phi[at], phi[at]) / 2; d1 = tab(Q[at], U[at], phi[at], cx(4), half)[0, 1:]; e1 = tab(U[at], Q[at], phi[at], cx(4), half)[1:, 0]; par = max(abs(d1[0] * k[1] - d1[1] * k[0]) / np.linalg.norm(d1), abs(e1[0] * k[1] - e1[1] * k[0]) / np.linalg.norm(e1)) / np.linalg.norm(k); perp = abs(p[0] * k[1] - p[1] * k[0]) / np.linalg.norm(p)
        print("%-9s %d%d | at the points, over the block of the bendings: the corner %.0e, the e-block and the d-block turned over with a minus %.0e, the rows along one direction in both tables to %.0e | the row along the history %.3f, at the points %.3f, across it %.3f: so a term of the size t (beside 1 along the history) turns the row by %.1f t" % (run, *chi, *worst, par, np.linalg.norm(p), np.linalg.norm(k), perp, perp / np.linalg.norm(p)), flush=True)
if __name__ == "__main__":
    for r in sys.argv[1:]: look(r)
