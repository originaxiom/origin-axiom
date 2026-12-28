"""M150: ten - letter - ten - outer letter - ten - letter - five-bar with nothing going round: the letter comes straight back. Is it of the law's own form C, alike in d and e, and does it go with 1/T^(3/2)?  And the two numbers c1, c2 of the chains 3/2 - 1/2 - 1/2 - 3/2 and 3/2 - 3/2 - 1/2 - 3/2 at one place.
python3 at_one_place.py [RUN chi T ...]"""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "sm_thoughts_2026-12-24", "the_letter_goes_round")]
import goes_round as G
from goes_round import O, R, ETA, unit, frames, powers, lev, s2
def numbers():
    P1, P3 = G.half @ G.half.conj().T, G.P3; g = G.gen; pc = lambda a, b: (lambda M: M * 3 ** .5 / np.linalg.norm(M))(np.array([a.T @ x @ b for x in g])); K11, K31, K33 = pc(P1, P1), pc(P3, P1), pc(P3, P3); K13 = K31.transpose(0, 2, 1); out = []
    for first, mid in ((K31, K11), (K33, K31)):
        M = np.array([sum(first[a] @ np.conj(mid[k]) @ K13[a] for a in range(3)) for k in range(3)]); c = np.vdot(K33, M) / np.vdot(K33, K33); out.append((abs(c), np.linalg.norm(M - c * K33) / np.linalg.norm(M)))
    return out
def straight(run, chi, T, N=40000, seed=3, lmax=13, deg=12):
    rng = np.random.default_rng(seed); X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); vol, inner = O.volume(D, 60000, 5)[:2]; near = inner[:3000]; F = frames(near); w = np.ones(len(near)) / len(near); ten = lambda c: np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], near, 3, 2, lmax), F, F, optimize=True); A, B = ten(chi), ten((0, 0)); s = np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], near, 0, 1, lmax), F); A, B, s = A @ unit(A, w), B @ unit(B, w), (s @ unit(s, w))[..., 0]
    co = np.linalg.lstsq(powers(near, deg), np.concatenate([A.reshape(len(A), -1), B.reshape(len(B), -1), s], 1), rcond=None)[0]; at = lambda y: (lambda q: (q[:, :18].reshape(-1, 3, 3, 2), q[:, 18:36].reshape(-1, 3, 3, 2), q[:, 36:]))(powers(y, deg) @ co); Gm = np.array([ETA @ l.T @ ETA for l, _ in D["elems"]]); rec = np.array([(chi[0] * e[0] + chi[1] * e[1]) % 2 for _, e in D["elems"]])
    x = inner[rng.integers(0, len(inner), N)]; E = frames(x); f = np.maximum(rng.dirichlet(np.ones(3), N) * T, 1e-6); wt = np.ones(N); inv = lambda g: np.einsum("mn,pkn,kl->pml", ETA, g, ETA)
    # x to z freely; y between z and x, drawn after the two ways that are left, so that the letter's straight way back is short
    def go(x, E, t): r3 = rng.normal(size=(N, 3)) * np.sqrt(2 * t)[:, None]; r = np.maximum(np.linalg.norm(r3, axis=1), 1e-4); n = r3 / r[:, None]; return np.cosh(r)[:, None] * x + np.sinh(r)[:, None] * np.einsum("pma,pa->pm", E, n), (np.sinh(r) / r) ** 2 * (4 * np.pi * t) ** 1.5 * np.exp(r * r / (4 * t))
    a, b, c = f.T; tz = a * (b + c) / T; ty = b * c / (b + c); z, q = go(x, E, tz); wt *= q; ch = np.einsum("pm,mn,pn->p", x, ETA, z); d = np.arccosh(np.maximum(ch, 1 + 1e-13)); lam = b / (b + c); mid = (np.sinh((1 - lam) * d)[:, None] * z + np.sinh(lam * d)[:, None] * x) / np.sinh(d)[:, None]; mid /= np.sqrt(np.einsum("pm,mn,pn->p", mid, ETA, mid))[:, None]; y, q = go(mid, frames(mid), ty); wt *= q
    z0, gz, sz = G.home(D, Gm, rec, z); y0, gy, sy = G.home(D, Gm, rec, y); Ez, Ey = inv(gz) @ frames(z0), inv(gy) @ frames(y0); dist = lambda u, v: np.arccosh(np.maximum(np.einsum("pm,mn,pn->p", u, ETA, v), 1 + 1e-13))
    def line(E, F, x, y, t): r = np.maximum(dist(x, y), 2e-3); a_, b_ = G.oneform(t, r); m = np.zeros((N, 4, 4)); m[:, 0, 0] = G.scalar(t, r); m[:, 1:, 1:] = G.between(E, F, x, y, a_, b_); return m
    L1, L2, Dl = line(E, Ez, x, z, a), line(Ey, Ez, y, z, b), line(E, Ey, x, y, c)[:, 1:, 1:]; (Ax, Bx, _), (_, _, sz0), (Ay, By, _) = at(x), at(z0), at(y0); up = lambda M: np.einsum("pmiq,mta->ptaiq", M, np.array([m @ O.eps2 for m in s2])) / 2 ** .5; flat = lambda M: up(M).reshape(N, 2, 6, 2); mid_ = np.einsum("pk,kmn->pmn", sz0 * sz[:, None], G.M2)
    chain = lambda P1, P2: np.einsum("p,pkmq,pmn,pno,pro,plru,pkl->pqu", wt, np.einsum("ptcq,ktcm->pkmq", flat(P1), G.V1), L1, mid_, L2, np.einsum("pscu,kscm->pkmu", flat(P2), G.V3), Dl, optimize=True); C = np.einsum("abc,padi,pdbj,pc->ij", lev, A, B, s) / len(near); return vol, C, chain(Ax, By) / G.PH, chain(Bx, Ay * sy[:, None, None, None]) / G.PH
if __name__ == "__main__":
    for (c, off), nm in zip(numbers(), ("3/2 - 1/2 - 1/2 - 3/2", "3/2 - 3/2 - 1/2 - 3/2")): print("the chain %s at one place is %.4f of the law's own term, and something else by %.0e" % (nm, c, off))
    if len(sys.argv) > 2:
        run, chi = sys.argv[1], tuple(int(c) for c in sys.argv[2])
        for T in [float(t) for t in sys.argv[3:]]:
            vol, C, d, e = straight(run, chi, T); d, e = d.real * T ** 1.5 * vol, -e.real.transpose(0, 2, 1) * T ** 1.5 * vol; n = len(d) ** .5; fit = lambda q: np.sum(q * C) / np.sum(C * C); k, l = fit(d.mean(0)), fit(e.mean(0)); print("%s %s T %.3f | T^(3/2) times it, over C: d %.3f, e turned %.3f | what is not C: d %s, e %s (errors %.3f)" % (run, sys.argv[2], T, k, l, np.round((d.mean(0) - k * C).ravel(), 3), np.round((e.mean(0) - l * C).ravel(), 3), max(d.std(0).max(), e.std(0).max()) / n), flush=True)
