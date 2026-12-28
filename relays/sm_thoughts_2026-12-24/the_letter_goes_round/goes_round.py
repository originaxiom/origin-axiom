"""THE_LETTER_GOES_ROUND.md: matter goes straight, x to z to y, the letter goes from x to y by every way that carries the sign: what does that put into the block of the bendings?  The chain of labels is 3/2 - 1/2 - 1/2 - 3/2, so the law's number for bending with bending is not in it.
The waves of label 1/2 with the history's spin are functions and one-forms, and the square of the motion is d d* + d* d on them; so is the letter's cost, with its light wave at nothing. So one function does for all three lines. By whole time T; the number is the sum of R(T) dT/T, over the square of the law's number over 16 pi pi.
python3 goes_round.py RUN chi T [samples] [seed]"""
import os, sys, itertools
import numpy as np
from scipy.special import erfc
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "the_letters_weight"), os.path.join(H, "..", "..", "sm_M146_P952")]
from the_letters_weight import O, A2, R, ETA, unit, frames, powers
import where_the_sign_is_heard as W_
s2, eps, lev, I3 = np.array(O.s2), O.eps2, O.lev, np.eye(3); FO = np.array([O.FORMS(e) for e in I3])
def scalar(t, r): return (4 * np.pi * t) ** -1.5 * r / np.sinh(r) * np.exp(-t - r * r / (4 * t))
def across_(t, r):
    e = np.exp(-r * r / (4 * t)); ct, sh = 1 / np.tanh(r), np.sinh(r); u, q = r / (2 * np.sqrt(t)), np.sqrt(t); m, p = np.exp(-r) * erfc(u - q), np.exp(r) * erfc(u + q); I0, dI = (m + p) / 2, (p - m) / 2 - np.exp(-t) * e / np.sqrt(np.pi * t)
    return (ct * e / np.sqrt(np.pi * t) + r * e / (2 * np.sqrt(np.pi) * t ** 1.5) + erfc(u) / sh ** 2 - (ct * I0 - dI) / sh) / (4 * np.pi)
def oneform(t, r, h=1e-4):
    """the spreading of a one-form for the time t: along the way, and across"""
    e = np.exp(-r * r / (4 * t)) / (2 * np.sqrt(np.pi) * t ** 1.5); P = -(r * e / np.tanh(r) - (1 - r * r / (2 * t)) * e) / (4 * np.pi); return (across_(t, r + h) - across_(t, r - h)) / (2 * h) - P, across_(t, r) / np.sinh(r)
one = -1j * lev; J = [np.kron(x / 2, I3) + np.kron(np.eye(2), y) for x, y in zip(s2, one)]; w_, v_ = np.linalg.eigh(sum(x @ x for x in J)); half = np.einsum("jba->bja", s2).reshape(6, 2) / 3 ** .5; P3 = (lambda u: u @ u.conj().T)(v_[:, w_ > 2])                                                                                     # own spin (b) and direction (j) joined to 1/2; the part 3/2
gen = np.einsum("f,kfaibj->kaibj", np.array([1., .3, .7, -.4]), FO).reshape(3, 6, 6); nrm = lambda M: M * np.sqrt(3) / np.linalg.norm(M); K31, K11 = nrm(np.array([P3.T @ g @ half for g in gen])), nrm(np.array([half.T @ g @ half for g in gen])); K13 = K31.transpose(0, 2, 1); bas = np.array([eps] + [x @ eps for x in s2]) / 2 ** .5      # function, one-form
PH = (lambda q: -1j * q / abs(q))(next(z for z in np.einsum("kia,ab,kbj->kij", K31, np.conj(K11[2]), K13).ravel() if abs(z) > 1e-3))          # the law's pieces have phases by chance; this one is taken off, up to a sign
V1 = np.einsum("ts,kpa,msa->ktpm", eps, K31, bas); V3 = np.einsum("mta,ts,kap->kspm", bas, eps, K13); M2 = np.conj(np.einsum("msa,st,kab,ntb->kmn", bas, eps, K11, bas))
def between(E, F, x, y, a, b):
    """the matrix that takes one-forms from y (frame F) to x (frame E): along the way a, across b"""
    c = np.einsum("...i,ij,...j->...", x, ETA, y); r = np.arccosh(np.maximum(c, 1 + 1e-12)); s = np.sinh(r)[..., None]; nx, ny = (y - c[..., None] * x) / s, (c[..., None] * y - x) / s; dot = lambda u, U: -np.einsum("...m,mn,...na->...a", u, ETA, U); al, be, nb = dot(nx, E), dot(ny, F), dot(nx, F); plain = -np.einsum("...ma,mn,...nb->...ab", E, ETA, F)
    return b[..., None, None] * (plain + al[..., :, None] * (be - nb)[..., None, :]) + ((a - b)[..., None, None] * al[..., :, None] * be[..., None, :])
def home(D, G, rec, y):
    y = y.copy(); g = np.broadcast_to(np.eye(4), (len(y), 4, 4)).copy(); sg = np.ones(len(y)); left = np.arange(len(y))
    for _ in range(80):
        c = np.einsum("jm,pm->pj", G[:, 0], y[left]); j = c.argmin(1); go = c[np.arange(len(left)), j] < y[left, 0] - 1e-10; left, j = left[go], j[go]
        if not len(left): return y, g, sg
        y[left] = np.einsum("pmn,pn->pm", G[j], y[left]); g[left] = np.einsum("pmn,pnk->pmk", G[j], g[left]); sg[left] *= 1 - 2 * rec[j]
    raise RuntimeError
def study(run, chi, T, N=30000, seed=1, lmax=13, deg=12):
    rng = np.random.default_rng(seed); X, sgn = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sgn); D = R.clean(O.cell(run, X, sgn)); vol, inner = O.volume(D, 60000, 5)[:2]; near = inner[:3500]; Fr = frames(near)
    ten = lambda c: np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], near, 3, 2, lmax), Fr, Fr, optimize=True); w = np.ones(len(near)) / len(near); A, B = ten(chi), ten((0, 0)); s = np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], near, 0, 1, lmax), Fr); A, B, s = A @ unit(A, w), B @ unit(B, w), (s @ unit(s, w))[..., 0]
    co = np.linalg.lstsq(powers(near, deg), np.concatenate([A.reshape(len(A), -1), B.reshape(len(B), -1), s], 1), rcond=None)[0]; at = lambda y: (lambda q: (q[:, :18].reshape(-1, 3, 3, 2), q[:, 18:36].reshape(-1, 3, 3, 2), q[:, 36:]))(powers(y, deg) @ co); G = np.array([ETA @ l.T @ ETA for l, _ in D["elems"]]); rec = np.array([(chi[0] * e[0] + chi[1] * e[1]) % 2 for _, e in D["elems"]])
    x = inner[rng.integers(0, len(inner), N)]; E = frames(x); f = rng.exponential(size=(N, 3)); f = f / f.sum(1, keepdims=True) * T; f = np.maximum(f, 1e-5); wt = np.ones(N)
    def go(x, E, t): r3 = rng.normal(size=(N, 3)) * np.sqrt(2 * t)[:, None]; r = np.maximum(np.linalg.norm(r3, axis=1), 1e-2); n = r3 / np.linalg.norm(r3, axis=1)[:, None]; return np.cosh(r)[:, None] * x + np.sinh(r)[:, None] * np.einsum("pma,pa->pm", E, n), r, (np.sinh(r) / r) ** 2 * (4 * np.pi * t) ** 1.5 * np.exp(r * r / (4 * t))
    def line(E, F, x, y, t, r): a, b = oneform(t, r); m = np.zeros((N, 4, 4)); m[:, 0, 0] = scalar(t, r); m[:, 1:, 1:] = between(E, F, x, y, a, b); return m
    inv = lambda g: np.einsum("mn,pkn,kl->pml", ETA, g, ETA)
    z, r1, q = go(x, E, f[:, 0]); wt *= q; z0, gz, sz = home(D, G, rec, z); Ez = inv(gz) @ frames(z0); y, r2, q = go(z, Ez, f[:, 1]); wt *= q; y0, gy, sy = home(D, G, rec, y); Ey0 = frames(y0); Ey = inv(gy) @ Ey0; L1, L2 = line(E, Ez, x, z, f[:, 0], r1), line(Ey, Ez, y, z, f[:, 1], r2)
    cut = min(3.2, np.sqrt(4 * T * 11)); els, er = W_.ball(D, cut + 2 * D["radius"] * .9, O.trace(run)); odd = (er @ np.array(chi)) % 2; Dl = np.zeros((N, 3, 3))
    for c in np.array_split(np.arange(N), max(1, N * len(els) // 6000000)):
        img = np.einsum("gmn,pn->pgm", els, y0[c]); ch = np.einsum("pm,mn,pgn->pg", x[c], ETA, img); want = (sy[c][:, None] * (1 - 2 * odd)[None] < 0) & (ch < np.cosh(cut)); p, g = np.nonzero(want); r = np.arccosh(np.maximum(ch[p, g], 1 + 1e-9)); a, b = oneform(f[c[p], 2], np.maximum(r, 1e-2)); np.add.at(Dl, c[p], between(E[c[p]], np.einsum("gmn,gna->gma", els[g], Ey0[c[p]]), x[c[p]], img[p, g], a, b))
    (Ax, Bx, _), (_, _, sz0), (Ay, By, _) = at(x), at(z0), at(y0); up = lambda M: np.einsum("pmi,mta->ptai", M, np.array([m @ eps for m in s2])) / 2 ** .5 if M.ndim == 3 else np.einsum("pmiq,mta->ptaiq", M, np.array([m @ eps for m in s2])) / 2 ** .5; flat = lambda M: up(M).reshape(N, 2, 6, 2); mid = np.einsum("pk,kmn->pmn", sz0 * sz[:, None], M2)
    def chain(P1, P2): a = np.einsum("ptcq,ktcm->pkmq", flat(P1), V1); b = np.einsum("pscu,kscm->pkmu", flat(P2), V3); return np.einsum("p,pkmq,pmn,pno,pro,plru,pkl->pqu", wt, a, L1, mid, L2, b, Dl, optimize=True)
    d, e = chain(Ax, By), chain(Bx, Ay * sy[:, None, None, None]); C = np.einsum("abc,padi,pdbj,pc->ij", lev, A, B, s) / len(near); p_ = np.einsum("pabj,pa,pb->j", B, s, s) / len(near); return vol, C, p_, d, e
if __name__ == "__main__":
    run, chi, T = sys.argv[1], tuple(int(c) for c in sys.argv[2]), float(sys.argv[3]); N = int(sys.argv[4]) if len(sys.argv) > 4 else 30000; vol, C, p, d, e = study(run, chi, T, N, int(sys.argv[5]) if len(sys.argv) > 5 else 1)
    u, x_, vt = np.linalg.svd(C); i = int(np.argmin(np.abs(vt @ p))); al, be = np.array([u[:, 1 - i], u[:, i]]), np.array([vt[1 - i], vt[i]]); turn = lambda q: np.einsum("aq,pqu,bu->pab", al, q, be) * vol / .7071 / PH; d, e = turn(d), -turn(e.transpose(0, 2, 1)); m = lambda q: (q.mean(0), q.std(0) / np.sqrt(len(q))); (dm, ds), (em, es) = m(d), m(e); show = lambda a, b: "  ".join("%+.3f%+.3fi (%.3f)" % (z.real, z.imag, s) for z, s in zip(a.ravel(), b.ravel()))
    print("%s %s T %.2f | ten with sign, five-bar without: other-other, other-lone, lone-other, lone-lone: %s | the bendings changed over, turned and with a minus: %s" % (run, sys.argv[2], T, show(dm, ds), show(em, es)))
