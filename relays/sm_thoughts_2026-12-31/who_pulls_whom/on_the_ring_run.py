"""WHO_PULLS_WHOM on the ring run's own waves, at every distance (EXPECT_ON_THE_RING_RUN.md). Ratios of pulls only, no size.
Needs one_alone.py beside it (the even shape and its cell).   python3 on_the_ring_run.py [terms in the waves] [terms in the pull] [--at=0.01,0.1,inf] [--run=another closed run with a cube root]      --control: the two parted exchanges are taken with the wrong sign"""
import itertools, sys, time
import numpy as np
from scipy.special import hyp2f1, sph_harm_y
import one_alone as O
t0 = time.time(); BAD = "--control" in sys.argv; num = [int(x) for x in sys.argv[1:] if x.isdigit()]; LW = num[0] if num else 21; LU = num[1] if len(num) > 1 else 24; AT = next(([float(y) for y in x[5:].split(",")] for x in sys.argv if x.startswith("--at=")), [1e-2, .1, .5, 2., 8., 30., 120., 500., np.inf])
ETA, run = O.ETA, next((x[6:] for x in sys.argv if x.startswith("--run=")), "LLFLLFLLF"); X0, sg = O.FOUND[run]; X0, _ = O.polish(run, np.array(X0), sg); D = O.cell(run, X0, sg); t = O.trace(run); R = D["radius"] * 1.0005; walls = [(np.array(L), np.array(e)) for L, e in D["elems"]]; rng = np.random.default_rng(4)
def polar(X): r = np.arccosh(np.maximum(X[:, 0], 1)); n = X[:, 1:] / np.maximum(np.sinh(r), 1e-300)[:, None]; return r, np.arccos(np.clip(n[:, 2], -1, 1)), np.arctan2(n[:, 1], n[:, 0])
# places near the walls, on both sides
near = []
for L, e in walls:
    B = O.boost_to(L[:, 0]); mid = L[:, 0] + np.array([1., 0, 0, 0]); mid /= np.sqrt(mid @ ETA @ mid); Y = rng.normal(size=(500, 3)); Y *= (np.abs(rng.normal(size=500)) * R * .7 + .03)[:, None] / np.linalg.norm(Y, axis=1)[:, None]
    n = np.linalg.norm(Y, axis=1); X = np.column_stack([np.cosh(n), Y / n[:, None] * np.sinh(n)[:, None]]) @ O.boost_to(mid).T; Z = X @ (ETA @ L.T @ ETA).T; ok = (X[:, 0] <= np.cosh(R)) & (Z[:, 0] <= np.cosh(R)); near.append((e, X[ok][:30], Z[ok][:30]))
PX, PZ = [polar(np.vstack([p[k] for p in near])) for k in (1, 2)]; E = np.vstack([np.tile(p[0], (len(p[1]), 1)) for p in near]); which = np.concatenate([np.full(len(p[1]), j) for j, p in enumerate(near)])
# the light steps: potentials with odd terms
lw = [(l, m) for l in range(1, LW + 1, 2) for m in range(-l, l + 1)]; rad = lambda l, r: np.tanh(r) ** l * hyp2f1(l / 2, (l + 1) / 2, l + 1.5, np.tanh(r) ** 2); scale = np.array([rad(l, R) for l, _ in lw])
Yw = lambda P: np.column_stack([rad(l, P[0]) * sph_harm_y(l, m, P[1], P[2]) for l, m in lw]) / scale; WX, WZ = Yw(PX), Yw(PZ); jump = np.zeros((len(which), len(near))); jump[np.arange(len(which)), which] = -1
def step(q):
    M = np.hstack([WX - np.exp(2j * np.pi * (E @ q) / t)[:, None] * WZ, jump]); _, d, v = np.linalg.svd(M, full_matrices=False); return v[-1].conj()[:len(lw)] / scale, d[-1] / d[0], d[-2] / d[0]
signs = [np.array(x) * (t // 2) for x in ((1, 0), (0, 1), (1, 1))]; tw = [np.array(x) * (t // 3) for x in itertools.product(range(3), repeat=2) if x != (0, 0)]; root = next(q for q in tw if (lambda s: s[1] < 1e-2 * s[2])(step(q))); C1, C0 = [step(s + root) for s in signs], [step(s) for s in signs]
print("the light steps fit the walls to %.0e, the next would to %.0e (%.0f s)" % (max(c[1] for c in C1 + C0), min(c[2] for c in C1 + C0), time.time() - t0))
def slopes(cs, r, th, ph):
    """the three slopes of several steps at places on rays: r (rays, places), directions th, ph; in the frame of the ray"""
    out = np.zeros((len(cs), 3) + r.shape, complex); h = 1e-5; Cm = np.array(cs).T; sh, sth = np.sinh(r), np.sin(th)[:, None]
    for l in range(1, LW + 1, 2):
        i = [lw.index((l, m)) for m in range(-l, l + 1)]; y = [sph_harm_y(l, m, th, ph, diff_n=1) for m in range(-l, l + 1)]; y0 = np.column_stack([a for a, _ in y]); a = y0 @ Cm[i], np.column_stack([b[..., 0] for _, b in y]) @ Cm[i], (y0 * (1j * np.arange(-l, l + 1))) @ Cm[i] / sth
        f = rad(l, r); df = (rad(l, r + h) - rad(l, r - h)) / (2 * h)
        for n in range(len(cs)): out[n, 0] += a[0][:, n, None] * df; out[n, 1] += a[1][:, n, None] * f / sh; out[n, 2] += a[2][:, n, None] * f / sh
    return out
# the cell cut into rays: its faces into triangles from their middle
g, gw = np.polynomial.legendre.leggauss(5); g, gw = (g + 1) / 2, gw / 2; gr, grw = np.polynomial.legendre.leggauss(14); gr, grw = (gr + 1) / 2, grw / 2; dirs, far, wt = [], [], []
for L, _ in walls:
    nrm = np.array([*L[1:, 0], -(L[0, 0] - 1)]); q = D["V"][np.abs(D["V"] @ nrm[:3] + nrm[3]) < 1e-7]; c = q.mean(0); nn = nrm[:3] / np.linalg.norm(nrm[:3]); e1 = q[0] - c; e1 = e1 / np.linalg.norm(e1); e2 = np.cross(nn, e1); o = np.argsort(np.arctan2((q - c) @ e2, (q - c) @ e1)); q = q[o]
    for i in range(len(q)):
        a, b = q[i] - c, q[(i + 1) % len(q)] - c; Jac = np.linalg.norm(np.cross(a, b)); S, U = np.meshgrid(g, g, indexing="ij"); P = c + (S * (1 - U))[..., None] * a + (S * U)[..., None] * b; P = P.reshape(-1, 3); n = np.linalg.norm(P, axis=1)
        dirs.append(P / n[:, None]); far.append(np.arctanh(n)); wt.append((np.outer(gw, gw) * S).ravel() * Jac * abs(c @ nn) / n ** 3)
dirs, far, wt = np.vstack(dirs), np.concatenate(far), np.concatenate(wt); cr = far[:, None] * gr; cw = wt[:, None] * far[:, None] * grw * np.sinh(cr) ** 2; cth, cph = np.arccos(np.clip(dirs[:, 2], -1, 1)), np.arctan2(dirs[:, 1], dirs[:, 0]); vol = cw.sum()
# a ball round the cell, on which the clouds are taken apart into spherical parts
nth = LU + 8; x, xw = np.polynomial.legendre.leggauss(nth); bth, bph = [a.ravel() for a in np.meshgrid(np.arccos(x), np.arange(2 * nth) * np.pi / nth, indexing="ij")]; bw = np.repeat(xw, 2 * nth) * np.pi / nth; NR = 17; br = R * np.cos(np.pi * (np.arange(NR) + .5) / (2 * NR))[::-1]; brg = np.tile(br, (len(bth), 1))
def clouds(r, th, ph):
    w = slopes([c[0] for c in C1 + C0], r, th, ph); return list(w[:3]), list(w[3:])
cell, ball = clouds(cr, cth, cph), clouds(brg, bth, bph); N1 = [np.sqrt((cw * (np.abs(w) ** 2).sum(0)).sum()) for w in cell[0]]; N0 = []; ph0 = []
for w in cell[1]: z = (cw * (w * w).sum(0)).sum(); ph0.append(np.exp(-.5j * np.angle(z))); N0.append(np.sqrt((cw * (np.abs(w) ** 2).sum(0)).sum()))      # e's step is a real one: its phase taken off
real = max(np.abs((w * p).imag).max() / np.abs(w).max() for w, p in zip(cell[1], ph0)); mk = lambda part: ([w / n for w, n in zip(part[0], N1)], [(w * p).real / n for w, p, n in zip(part[1], ph0, N0)])
cell, ball = mk(cell), mk(ball); dot = lambda a, b: (a * b).sum(0)
def made(part): w1, w0 = part; return [dot(w, w.conj()).real for w in w1], [dot(w, w) for w in w0], [dot(w, w) for w in w1], [dot(a, b) for a, b in zip(w0, w1)], [None, dot(w0[1], w0[2]), dot(w0[2], w0[1])]
r1, r0, f, h, fs = made(cell); R1, R0, F, H, Fs = made(ball); I = lambda a: (cw * a).sum()
print("rays %d, cell's volume %.4f, e's step is real to %.0e; how round Q's step is: the sum of |f| over the cell is %.3f of the sum of rho, for each family %s (%.0f s)" % (len(far), vol, real, I(np.abs(f[0])), np.round([I(np.abs(x)) for x in f], 3), time.time() - t0))
# the law of the pull, solved: a part for the cloud on the ball, and free waves that make it fit at the walls
lu = [(l, m) for l in range(0, LU + 1, 2) for m in range(-l, l + 1)]; Yb = np.column_stack([sph_harm_y(l, m, bth, bph) for l, m in lu]); YX, YZ, Yc = [np.column_stack([sph_harm_y(l, m, a, b) for l, m in lu]) for a, b in ((PX[1], PX[2]), (PZ[1], PZ[2]), (cth, cph))]; ls = np.array([l for l, _ in lu])
even = lambda r: np.cos(2 * np.arange(NR)[None] * np.arccos(np.clip(np.ravel(r)[:, None] / R, -1, 1))); hh = 1e-4; B0 = even(br); B1 = (even(np.minimum(br + hh, R)) - even(br - hh)) / (np.minimum(br + hh, R) - br + hh)[:, None]; k = 2 * np.arange(NR); th_ = np.arccos(br / R)
B1 = k * np.sin(k * th_[:, None]) / np.sin(th_)[:, None] / R; B2 = (-k ** 2 * np.cos(k * th_[:, None]) / np.sin(th_)[:, None] ** 2 + k * np.sin(k * th_[:, None]) * (np.cos(th_) / np.sin(th_) ** 3)[:, None]) / R ** 2
def pulls(q2, phase, sources):
    """for each cloud on the ball: the wave that it makes, on the cell's places"""
    s = 1 + np.sqrt(1 + q2); free = lambda l, r: np.tanh(r) ** l * np.cosh(r) ** -s * hyp2f1((l + s) / 2, (l + s + 1) / 2, l + 1.5, np.tanh(r) ** 2); FX, FZ, Fc = [np.stack([free(l, r) / free(l, R) for l in range(0, LU + 1, 2)], -1) for r in (PX[0], PZ[0], cr)]
    ch = np.exp(2j * np.pi * (E @ phase) / t); M = FX[:, ls // 2] * YX - ch[:, None] * FZ[:, ls // 2] * YZ; out = []; BX, BZ, Bc = even(PX[0]), even(PZ[0]), even(cr).reshape(cr.shape + (NR,)); part = []
    for S in sources:
        a = (Yb.conj() * bw[:, None]).T @ S; U = np.zeros((NR, len(lu)), complex)
        for l in range(0, LU + 1, 2):
            i = ls == l; A = B2 + 2 / np.tanh(br)[:, None] * B1 - (l * (l + 1) / np.sinh(br) ** 2 + q2)[:, None] * B0; w = 1 / (1 + q2 + l * (l + 1) / np.sinh(br) ** 2); end = a[i][:, -1] / (1 + q2 + l * (l + 1) / np.sinh(R) ** 2); U[:, i] = np.linalg.lstsq(np.vstack([A * w[:, None], np.ones((1, NR))]), np.vstack([-(a[i] * w).T, end[None]]), rcond=None)[0]
        part.append(U)
    rhs = np.column_stack([-(((BX @ U) * YX).sum(1) - ch * ((BZ @ U) * YZ).sum(1)) for U in part]); sol, *_ = np.linalg.lstsq(M, rhs, rcond=1e-12); miss = np.abs(M @ sol - rhs).max(0)
    W = np.zeros((len(part),) + cr.shape, complex); P = np.stack(part)
    for l in range(0, LU + 1, 2): i = ls == l; W += (Yc[:, i] @ sol[i]).T[:, :, None] * Fc[None, :, :, l // 2]
    low = np.einsum("dl,snl->sdn", Yc, P, optimize=True); W += np.stack([(low[j][:, None, :] @ Bc.transpose(0, 2, 1))[:, 0] for j in range(len(part))]); out = [(W[j], miss[j] / np.abs(W[j]).max()) for j in range(len(part))]
    return out
nought = np.zeros(2, int); sigma = signs[0]; at = lambda i, j: 3 * i + j; two = [(i, j) for i in range(3) for j in range(i, 3)]
def top(M): M = (M + M.conj().T) / 2; w, v = np.linalg.eigh(M); return w[-1], v[:, -1]
def contest(Jqq, Jqu, Jue, Juue, K, Kp, Kh, Jqd, JeL):
    A = np.zeros((9, 9), complex); T = np.zeros((15, 15), complex); N = np.zeros((18, 18), complex)
    for i in range(3):
        for j in range(3): A[at(i, j), at(i, j)] += 14 / 5 * Jqu[i, j]; A[at(i, j), at(j, i)] += (-2 if BAD else 2) * K[i, j]; T[6 + at(i, j), 6 + at(i, j)] = 4 / 5 * Jue[i, j]; N[at(i, j), at(i, j)] = 13 / 5 * Jqd[i, j]; N[9 + at(i, j), 9 + at(i, j)] = 3 / 5 * JeL[i, j]; N[at(i, j), 9 + at(i, j)] = np.sqrt(3) * Kh[i, j]; N[9 + at(i, j), at(i, j)] = np.conj(N[at(i, j), 9 + at(i, j)])
    for a, (i, j) in enumerate(two):
        T[a, a] = 14 / 5 * Jqq[i, j]
        for p, q in {(i, j), (j, i)}: z = (2 * np.sqrt(2) if i == j else 2) * Kp[p, q]; T[6 + at(p, q), a] = z; T[a, 6 + at(p, q)] = np.conj(z)
    return top(A), top(T), top(N)
print("\nsquare of the motion | with a cube root: doublet / partner, doublet / (Q with d), the doublet is of each Q with its own u | with a sign: doublet / partner, crosswise | checks")
good, lead = True, []
for q2 in AT:
    if np.isfinite(q2):
        u = pulls(q2, nought, R1 + R0); v = pulls(q2, root, [x.conj() for x in F] + H); w = pulls(q2, sigma, [Fs[1]]); J = np.array([[I(a * x[0]).real for x in u] for a in r1 + r0]) * vol; Kij = np.array([[I(a * x[0]) for x in v[:3]] for a in f]) * vol; Kpq = np.array([[I(a * x[0]) for x in v[3:]] for a in f]) * vol; Khh = np.array([[I(b.conj() * x[0]) for b in h] for x in v[3:]]) * vol; Ks = I(fs[1] * w[0][0]).real * vol; c = 1 / q2
        chk = "sum rule %.0e, both ways %.0e, walls %.0e" % (max(abs(I(x[0]).real * q2 - 1) for x in u), np.abs(J - J.T).max() / J.max(), max(x[1] for x in u + v + w))
    else: a = r1 + r0; J = np.array([[I(x * y) for y in a] for x in a]) * vol; Kij = np.array([[I(x * y.conj()) for y in f] for x in f]) * vol; Kpq = np.array([[I(x * y) for y in h] for x in f]) * vol; Khh = np.array([[I(x * y.conj()) for y in h] for x in h]) * vol; Ks = I(fs[1] ** 2) * vol; c = 1.; chk = "only places where both are"
    J = J.real
    if "--keep" in sys.argv: np.savez("tables_%s_%g.npz" % (run, q2), J=J, K=Kij, Kp=Kpq, Kh=Khh)
    (d, vd), (p, _), (n, _) = contest(J[:3, :3], J[:3, :3], J[:3, 3:], None, Kij, Kpq, Khh, J[:3, :3], J[3:, 3:]); own = sum(abs(vd[at(i, i)]) ** 2 for i in range(3))
    # the same room with a sign on the two letters: Q of family 1 is the same everywhere, Q of 2 and 3 are u of 3 and 2
    Q = np.full((3, 3), c); u_ = J[3:, 3:]; sw = [None, 2, 1]; Jqq = np.array([[c if 0 in (i, j) else u_[sw[i], sw[j]] for j in range(3)] for i in range(3)]); Jqu = np.array([[c if i == 0 else u_[sw[i], j] for j in range(3)] for i in range(3)]); Kx = np.zeros((3, 3)); Kx[1:, 1:] = Ks
    (ds, vs), (ps, _), _ = contest(Jqq, Jqu, u_, None, Kx, Kx, Kx, Jqu, Jqq); cross = abs(vs[at(1, 2)]) ** 2 + abs(vs[at(2, 1)]) ** 2; lead.append(d / p); good &= d > p and d > n and own > .99
    print("  %-8s | %.4f, %.4f, %.2f | %.4f, %.2f | %s | %.0f s" % ("%g" % q2 if np.isfinite(q2) else "largest", d / p, d / n, own, ds / ps, cross, chk, time.time() - t0))
fits = max(c[1] for c in C1 + C0) < 1e-3; good &= bool(fits)
if not fits: print("the light steps do not fit the walls: this run does not keep the three signs each by itself, and the question is not for it")
print("with a cube root the doublet, of each Q with its own u, is ahead of both at every distance:", "yes" if good else "NO"); sys.exit(0 if good else 1)
