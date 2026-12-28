"""THE_LETTER_GOES_ROUND.md, with the right law: on the leg a bending (label 3/2) gives off the letter and becomes a five-bar (or ten) of label 1/2, takes the letter up again when that has gone round, and is then of label 1/2; as such, a heavy wave, it meets the other bending by the law's row.  E(P; Q): the leg of the wave P, meeting Q.  Numbers y(3/2,1/2) y(1/2,1/2)* y(1/2,3/2) over 16 pi pi, over the size with the step.
On label 1/2 with the history's spin the waves are (function, one-form) and the motion is D (f, v) = (div v, grad f + i curl v), D D = - (d d* + d* d).  With U = (the inverse of the cost) of Q w the last line is (- div U, i curl U).
python3 on_the_leg.py prep RUN chi file.npz | leg RUN chi file.npz T [samples] [seed]"""
import os, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import qmc
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "the_letter_goes_round"), os.path.join(H, "..", "the_letters_weight")]
import goes_round as G
from goes_round import O, R, ETA, unit, frames, powers, lev, s2, W_
from the_letters_weight import spread
def cell(run): X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); return R.clean(O.cell(run, X, sg))
def moves(D, chi): return np.array([ETA @ l.T @ ETA for l, _ in D["elems"]]), np.array([(chi[0] * e[0] + chi[1] * e[1]) % 2 for _, e in D["elems"]])
inv = lambda g: np.einsum("mn,pkn,kl->pml", ETA, g, ETA)
def prep(run, chi, out, lmax=13, deg=12, many=560, m=13, T=1.):
    D = cell(run); vol, inner = O.volume(D, 60000, 5)[:2]; near = inner[:3200]; F = frames(near); n = len(near); w = np.ones(n) / n; ten = lambda c: np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], near, 3, 2, lmax), F, F, optimize=True); A, B = ten(chi), ten((0, 0)); s = np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], near, 0, 1, lmax), F); A, B, s = A @ unit(A, w), B @ unit(B, w), (s @ unit(s, w))[..., 0]
    src = np.concatenate([np.einsum("pabj,pb->paj", q, s).reshape(n, 6) for q in (B, A)], 1); co = np.linalg.lstsq(powers(near, deg), np.concatenate([A.reshape(n, -1), B.reshape(n, -1), s, src], 1), rcond=None)[0]; Gm, rec = moves(D, chi)
    r = np.concatenate([np.geomspace(3e-3, .1, 200), np.linspace(.1, 8, 1300)[1:]]); k1, k2 = spread(T, r); dens = (np.abs(k1) + 2 * np.abs(k2)) * np.sinh(r) ** 2; cum = np.concatenate([[0], np.cumsum((dens[1:] + dens[:-1]) / 2 * np.diff(r))]); q = qmc.Sobol(3, seed=7).random_base2(m); rho = np.interp(q[:, 0] * cum[-1], cum, r); ct, ph = 2 * q[:, 1] - 1, 2 * np.pi * q[:, 2]; nn = np.stack([np.sqrt(1 - ct ** 2) * np.cos(ph), np.sqrt(1 - ct ** 2) * np.sin(ph), ct], 1); wt = 4 * np.pi * cum[-1] * np.sinh(rho) ** 2 / np.interp(rho, r, dens) / len(rho); f1, f2 = np.interp(rho, r, k1), np.interp(rho, r, k2)
    pts = inner[-many:]; Fp = frames(pts); val = np.zeros((many, 12)); mean = np.einsum("pa,pak->k", s, src.reshape(n, 3, 4, order="F") if False else np.concatenate([src[:, :6].reshape(n, 3, 2), src[:, 6:].reshape(n, 3, 2)], 2)) / n; rot = np.random.default_rng(3)
    for i in range(many):
        Qr, _ = np.linalg.qr(rot.normal(size=(3, 3))); d = nn @ Qr; e = d @ Fp[i].T; y = np.cosh(rho)[:, None] * pts[i] + np.sinh(rho)[:, None] * e; a = np.sinh(rho)[:, None] * pts[i] + np.cosh(rho)[:, None] * e; y0, g, sg = G.home(D, Gm, rec, y); E0 = frames(y0); S = powers(y0, deg) @ co[:, 39:]; S = np.concatenate([S[:, :6].reshape(-1, 3, 2) * sg[:, None, None], S[:, 6:].reshape(-1, 3, 2)], 2); al = -np.einsum("pm,mn,pna->pa", np.einsum("pmn,pn->pm", g, a), ETA, E0); Ey = np.einsum("pmn,nk->pmk", g, Fp[i]); plain = -np.einsum("pma,mn,pnb->pab", Ey, ETA, E0); 
        # frame vectors of the point carried along the way: e_a goes to e_a + (e_a . n)(n there - n here)
        here = np.einsum("pmn,pn->pm", g, e); trans = plain + d[:, :, None] * (al + np.einsum("pm,mn,pnb->pb", here, ETA, E0))[:, None, :]; W = f2[:, None, None] * trans + (f1 - f2)[:, None, None] * d[:, :, None] * al[:, None, :]; val[i] = np.einsum("p,pab,pbj->aj", wt, W, S).ravel()
    val = val.reshape(many, 3, 4); sp = np.einsum("pa,pb->pab", *(powers(pts, deg) @ co[:, 36:39],) * 2)[..., 0] * 0 + 0; val[:, :, :2] -= T * (powers(pts, deg) @ co[:, 36:39])[:, :, None] * mean[None, None, :2]; val = val.reshape(many, 12); d2 = 8; cu, res = np.linalg.lstsq(powers(pts, d2), val, rcond=None)[:2]; miss = np.sqrt(np.mean((powers(pts, d2) @ cu - val) ** 2)) / np.sqrt(np.mean(val ** 2)); C = np.einsum("abc,padi,pdbj,pc->ij", lev, A, B, s) / n; p = np.einsum("pabj,pa,pb->j", B, s, s) / n
    np.savez(out, vol=vol, inner=inner, co=co[:, :39], cu=cu, C=C, p=p, deg=deg, d2=d2); print("%s %s | U = (inverse of the cost) of B w and of A w, at %d places: mean size %s; the smooth copy misses %.1e of it" % (run, chi, many, np.round(np.sqrt((val.reshape(many, 3, 4) ** 2).sum(1).mean(0)), 3), miss))
def leg(run, chi, src, T, N=12000, seed=1, h=2e-3):
    D = cell(run); z_ = np.load(src); vol, inner, co, cu, C, p_, deg, d2 = (z_[k] for k in ("vol", "inner", "co", "cu", "C", "p", "deg", "d2")); deg, d2 = int(deg), int(d2); Gm, rec = moves(D, chi); rng = np.random.default_rng(seed); x = inner[rng.integers(0, len(inner) - 600, N)]; E = frames(x); f = np.clip(rng.uniform(size=N), 2e-3, 1 - 2e-3); s, t = f * T, (1 - f) * T
    r3 = rng.normal(size=(N, 3)) * np.sqrt(2 * s)[:, None]; r = np.maximum(np.linalg.norm(r3, axis=1), 5e-3); n = r3 / np.linalg.norm(r3, axis=1)[:, None]; en = np.einsum("pma,pa->pm", E, n); z = np.cosh(r)[:, None] * x + np.sinh(r)[:, None] * en; wt = (np.sinh(r) / r) ** 2 * (4 * np.pi * s) ** 1.5 * np.exp(r * r / (4 * s)); z0, g, sz = G.home(D, Gm, rec, z); Ez0 = frames(z0); Ez = inv(g) @ Ez0; away = np.sinh(r)[:, None] * x + np.cosh(r)[:, None] * en; dot = lambda u, F: -np.einsum("pm,mn,pna->pa", u, ETA, F)
    k = G.scalar(s, r); dk = k * (1 / r - 1 / np.tanh(r) - r / (2 * s)); e_ = np.exp(-r * r / (4 * s)) / (2 * np.sqrt(np.pi) * s ** 1.5); Pf = -(r * e_ / np.tanh(r) - (1 - r * r / (2 * s)) * e_) / (4 * np.pi)
    # the motion at x on what spreads from z: n points at x away from z, at z towards x
    nx, nz = -n, -dot(away, Ez); PT = G.between(E, Ez, x, z, np.ones(N), np.ones(N)); Nn = np.zeros((N, 4, 4), complex); Nn[:, 0, 1:] = dk[:, None] * nz; Nn[:, 1:, 0] = dk[:, None] * nx; Nn[:, 1:, 1:] = 1j * (Pf / np.sinh(r))[:, None, None] * np.einsum("kab,pa,pbl->pkl", lev, nx, PT)
    U = lambda y: (powers(y, d2) @ cu).reshape(len(y), 3, 4); dU = np.stack([(U(np.cosh(h) * z0 + np.sinh(h) * Ez0[:, :, q]) - U(np.cosh(h) * z0 - np.sinh(h) * Ez0[:, :, q])) / (2 * h) for q in range(3)], 1)          # differences in the frame of the place; the frame's own turning is of the order of the step and drops out of the middle difference
    turn = np.stack([np.einsum("pma,mn,pnb->pab", -(np.cosh(h) * 0 + 1) * frames(np.cosh(h) * z0 + np.sinh(h) * Ez0[:, :, q]), ETA, Ez0) - np.einsum("pma,mn,pnb->pab", -frames(np.cosh(h) * z0 - np.sinh(h) * Ez0[:, :, q]), ETA, Ez0) for q in range(3)], 1) / (2 * h); dU = dU + np.einsum("pqab,paj->pqbj", turn, U(z0)); eta = np.concatenate([-np.einsum("pqqj->pj", dU)[:, None], 1j * np.einsum("kqa,pqaj->pkj", lev, dU)], 1); eta[:, :, :2] *= sz[:, None, None]
    cut = min(3.2, np.sqrt(4 * T * 11)); els, er = W_.ball(D, cut + 1.8 * D["radius"], O.trace(run)); odd = (er @ np.array(chi)) % 2; Dl = np.zeros((3, N, 3, 3))
    for c in np.array_split(np.arange(N), max(1, N * len(els) // 5000000)):
        img = np.einsum("gmn,pn->pgm", els, z0[c]); ch = np.einsum("pm,mn,pgn->pg", x[c], ETA, img); p, q = np.nonzero(ch < np.cosh(cut)); rr = np.maximum(np.arccosh(np.maximum(ch[p, q], 1 + 1e-12)), 1e-2); a, b = G.oneform(t[c[p]], rr); W = G.between(E[c[p]], np.einsum("gmn,gna->gma", els[q], Ez0[c[p]]), x[c[p]], img[p, q], a, b); same = np.abs(img[p, q] - z[c[p]]).max(1) < 1e-6; sg = sz[c[p]] * (1 - 2 * odd[q]); np.add.at(Dl[0], c[p[~same]], W[~same]); np.add.at(Dl[1], c[p[~same]], (W * sg[:, None, None])[~same]); np.add.at(Dl[2], c[p[same]], W[same])
    q = powers(x, deg) @ co; Ax, Bx = q[:, :18].reshape(N, 3, 3, 2), q[:, 18:36].reshape(N, 3, 3, 2); up = lambda M: (np.einsum("pmiq,mta->ptaiq", M, np.array([k_ @ O.eps2 for k_ in s2])) / 2 ** .5).reshape(N, 2, 6, 2)
    # what the row makes of a bending and the outer letter: a number times Q w
    b0, f0 = np.diag([1., 1., -2.]) / 6 ** .5, np.array([.3, -.5, .8]); kap = np.einsum("tc,ktcm,k->m", (np.einsum("mi,mta->tai", b0, np.array([k_ @ O.eps2 for k_ in s2])) / 2 ** .5).reshape(2, 6), G.V3, f0); assert abs(kap[0]) < 1e-12; kap = (kap[1:] / (b0 @ f0))[0]
    out = []
    for P, jj in ((Ax, slice(0, 2)), (Bx, slice(2, 4))): a = np.einsum("ptcq,ktcm->pkmq", up(P), G.V1); out.append(np.einsum("p,pkmq,pmn,lon,poj,wpkl->wpqj", wt, a, Nn, G.M2, eta[:, :, jj] * kap, Dl, optimize=True) * vol / .7071)
    return C, p_, out
if __name__ == "__main__":
    what, run, chi, f = sys.argv[1], sys.argv[2], tuple(int(c) for c in sys.argv[3]), sys.argv[4]
    if what == "prep": prep(run, chi, f)
    else:
        T = float(sys.argv[5]); N = int(sys.argv[6]) if len(sys.argv) > 6 else 12000; C, p, (AB, BA) = leg(run, chi, f, T, N, int(sys.argv[7]) if len(sys.argv) > 7 else 1); u, _, vt = np.linalg.svd(C); i = int(np.argmin(np.abs(vt @ p))); al, be = np.array([u[:, 1 - i], u[:, i]]), np.array([vt[1 - i], vt[i]]); AB, BA = np.einsum("aq,wpqj,bj->wpab", al, AB, be), np.einsum("aj,wpqj,bq->wpab", al, BA, be)          # both as (with the sign, without); other, lone
        sh = lambda q: " ".join("%+.4f%+.4fi(%.4f)" % (m.real, m.imag, s) for m, s in zip(q.mean(0).ravel(), (q.std(0) / len(q) ** .5).ravel())); print("%s %s T %.4f" % (run, sys.argv[3], T))
        for nm, k in (("straight back (has to be nothing)", 2), ("E+", 0), ("E-", 1)): print("   %-34s (A; B): %s | (B; A) turned: %s" % (nm, sh(AB[k]), sh(BA[k])))
        print("   unlike, - 2 [E+(A; B) + E+(B; A) turned]: %s" % sh(-2 * (AB[0] + BA[0])))
