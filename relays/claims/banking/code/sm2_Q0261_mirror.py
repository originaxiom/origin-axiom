#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0261 (the refile of Q0247), rebuilt from the card's definitions. mpmath and numpy; no input file.

    python3 relays/claims/banking/code/sm2_Q0261_mirror.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0261_mirror.py --control  # c taken at the spurious 0.68861: no invariant form, exit 1

  * y'' + (P/4 + c) y = 0 on E_tau, tau = 2 i sqrt 3: transfer matrices by Taylor steps (P's coefficients from P'' = 6 P^2 - g_2/2).
  * At the puncture y_1 = z^(1/2) F, y_2 = y_1 ln z + z^(1/2) G. With h = y_2/y_1 the developing map's height is C - Re h, so
    exp(-phi) = |y_1|^2 (C - Re h) = v* H v, H = [[C, -1/2], [-1/2, 0]]; C is the one real number for which T_A and T_B keep H.
    A horocycle at height Y has length 2 pi / Y, so length 2 is Y = pi and L_2 = pi - C.
  * The integrals: |z| < 0.45 in Y = C - ln r (the tail beyond Y_0 + 40 in closed form for the area, below 1e-17 for K_L), and the rest of
    the quarter rectangle in polar panels; F, G and Taylor series at four centres give the density. phi is even and mirror symmetric.
  * B(0) = 0, B_even = 0 and B(+1) = -B(-1) are tested at 50 digits with K_L real and S_2 symmetric imposed, after that symmetry is seen in the integrals.
"""
import sys
import mpmath as mp
import numpy as np

CONTROL = "--control" in sys.argv
mp.mp.dps = 50; I = mp.mpc(0, 1); pi = mp.pi; TAU = 2 * I * mp.sqrt(3); ok = {}
def sig(k, n): return sum(mp.mpf(d) ** k for d in range(1, n + 1) if n % d == 0)
def lattice(t):
    q = mp.exp(2j * pi * t)
    E4 = 1 + 240 * mp.fsum(sig(3, n) * q ** n for n in range(1, 30)); E6 = 1 - 504 * mp.fsum(sig(5, n) * q ** n for n in range(1, 30))
    E2 = 1 - 24 * mp.fsum(sig(1, n) * q ** n for n in range(1, 30)); return 4 * pi ** 4 / 3 * E4, 8 * pi ** 6 / 27 * E6, E2
def wp(z, t, E2):                                           # P and P' by the q-series in cosecants
    s = mp.mpf(0); d = mp.mpf(0)
    for n in range(-14, 15): x = pi * (z + n * t); sn = mp.sin(x); s += 1 / sn ** 2; d += -2 * mp.cos(x) / sn ** 3
    return pi ** 2 * (s - E2 / 3), pi ** 3 * d
def ptay(z, t, g2, E2, N):
    p, d = wp(z, t, E2); a = [p, d]
    for n in range(N - 2): a.append((6 * mp.fdot(a[:n + 1], a[n::-1]) - (g2 / 2 if n == 0 else 0)) / ((n + 1) * (n + 2)))
    return a
def ytay(a, c, y0, y1, N):
    y = [y0, y1]
    for n in range(N - 2): y.append(-(mp.fdot(a[:n + 1], y[n::-1]) / 4 + c * y[n]) / ((n + 1) * (n + 2)))
    return y
NT = 80
class Curve:
    def __init__(s, t): s.t = t; s.g2, s.g3, s.E2 = lattice(t); s.cache = {}
    def step(s, z, w, c):
        if z not in s.cache: s.cache[z] = ptay(z, s.t, s.g2, s.E2, NT)
        a = s.cache[z]; h = w - z; M = mp.matrix(2, 2)
        for j, (u, v) in enumerate(((1, 0), (0, 1))):
            y = ytay(a, c, mp.mpf(u), mp.mpf(v), NT); M[0, j] = mp.polyval(y[::-1], h); M[1, j] = mp.polyval([k * y[k] for k in range(NT - 1, 0, -1)], h)
        return M
    def path(s, pts, c):
        M = mp.eye(2)
        for z, w in zip(pts, pts[1:]): M = s.step(z, w, c) * M
        return M
    def mono(s, c):                                         # T with Y(z + period) = Y(z) T, Y(z_0) = 1
        z0 = (1 + s.t) / 2; A = s.path([z0 + mp.mpf(k) / 6 for k in range(7)], c); B = s.path([z0 + s.t * mp.mpf(k) / 24 for k in range(25)], c); return A, B
tr = lambda M: M[0, 0] + M[1, 1]
E = Curve(TAU)
F1 = lambda c: mp.im(tr(E.mono(c)[0] * E.mono(c)[1]))
scan = [F1(mp.mpf(689 + k) / 1000) for k in range(4)]
cs = mp.findroot(F1, (mp.mpf("0.6905"), mp.mpf("0.6908")), solver="secant", tol=1e-70)
ok["one sign change on [0.689, 0.692]"] = sum(scan[k] * scan[k + 1] < 0 for k in range(3)) == 1
ok["c*"] = int(mp.nint(cs * 10 ** 12)) == 690675117568
cuse = mp.mpf("0.68861") if CONTROL else cs
A, B = E.mono(cuse); x, y, z = tr(A), tr(B), tr(A * B)
ok["Fricke"] = abs(tr(A * B * mp.inverse(A) * mp.inverse(B)) + 2) < 1e-35 and abs(x * x + y * y + z * z - x * y * z) < 1e-30 and max(abs(mp.im(v)) for v in (x, y, z)) < 1e-30
Ee = Curve(TAU + mp.mpf(1) / 400); c = mp.mpc(cs)            # the root with both traces real, just off the wall
for _ in range(3):
    f = lambda c: [mp.im(tr(M)) for M in Ee.mono(c)]; f0 = f(c); d = mp.mpf(10) ** -20; fx, fy = f(c + d), f(c + I * d)
    J = mp.matrix([[(fx[k] - f0[k]) / d, (fy[k] - f0[k]) / d] for k in (0, 1)]); s = mp.lu_solve(J, mp.matrix(f0)); c -= s[0] + I * s[1]
ok["limit from Re tau > 0"] = max(abs(v) for v in f(c)) < 1e-25 and abs(mp.re(c) - cs) < 5e-6
print("c* = %s; |Re c(1/400 + tau) - c*| = %s, Im c = %s" % (mp.nstr(cs, 18), mp.nstr(abs(mp.re(c) - cs), 3), mp.nstr(mp.im(c), 3)))
# ---------------------------------------------------------------- the puncture basis and the invariant form
NF = 90
pl = [mp.mpf(0)] * (2 * NF); pl[2], pl[4] = E.g2 / 20, E.g3 / 28   # P = z^-2 + sum pl[2k] z^2k
P2 = {1: E.g2 / 20, 2: E.g3 / 28}
for n in range(3, NF): P2[n] = mp.mpf(3) / ((2 * n + 3) * (n - 2)) * mp.fsum(P2[m] * P2[n - 1 - m] for m in range(1, n - 1))
Fc, Gc = [mp.mpf(1)], [mp.mpf(0)]                           # in z^2: (2n)^2 F_n + c F_(n-1) + (1/4) sum P2 F = 0; for G add 4 n F_n
for n in range(1, NF):
    src = lambda a: cuse * a[n - 1] + mp.fsum(P2[m] * a[n - 1 - m] for m in range(1, n)) / 4
    Fc.append(-src(Fc) / (4 * n * n)); Gc.append(-(src(Gc) + 4 * n * Fc[n]) / (4 * n * n))
def frob(z):
    w = z * z; f, g = mp.polyval(Fc[::-1], w), mp.polyval(Gc[::-1], w); fp, gp = (2 * z * mp.polyval([k * a[k] for k in range(NF - 1, 0, -1)], w) for a in (Fc, Gc))
    r = mp.sqrt(z); L = mp.log(z); y1 = r * f; d1 = r * fp + y1 / (2 * z); return mp.matrix([[y1, y1 * L + r * g], [d1, d1 * L + y1 / z + r * gp + r * g / (2 * z)]])
ok["printed puncture series"] = abs(Fc[1] + cuse / 4) < 1e-45 and abs(Gc[1] - cuse / 4) < 1e-45      # y_1 = z^(1/2)(1 - c z^2/4), y_2 = y_1 ln z + z^(1/2)(c z^2/4)
zt = mp.mpc("0.05", "0.03"); yy = lambda z, j: mp.sqrt(z) * mp.polyval(Fc[::-1], z * z) * (mp.log(z) if j else 1) + (mp.sqrt(z) * mp.polyval(Gc[::-1], z * z) if j else 0)
ok["series solves the equation"] = all(abs(mp.diff(lambda z: yy(z, j), zt, 2) + (wp(zt, TAU, E.E2)[0] / 4 + cuse) * yy(zt, j)) < 1e-15 for j in (0, 1))
print("puncture series: z^2 coefficients -c/4 and +c/4 as printed: %s; both solve y'' + (P/4 + c) y = 0: %s" % (ok["printed puncture series"], ok["series solves the equation"]))
zs = (1 + I) / 5; z0 = (1 + TAU) / 2
S = E.path([z0] + [z0 + (zs - z0) * mp.mpf(k) / 12 for k in range(1, 12)] + [zs], cuse); Q = mp.inverse(S) * frob(zs)     # Frobenius = Y Q
TA, TB = (mp.inverse(Q) * M * Q for M in (A, B)); Hc = lambda C: mp.matrix([[C, -mp.mpf(1) / 2], [-mp.mpf(1) / 2, 0]])
res = lambda T, C: T.apply(mp.conj) * Hc(C) * T.T - Hc(C)
r0, r1 = res(TB, 0), res(TB, 1); k = max(((i, j) for i in (0, 1) for j in (0, 1)), key=lambda ij: abs(r1[ij] - r0[ij])); C = mp.re(-r0[k] / (r1[k] - r0[k]))
def psd(T, C): return mp.mnorm(res(T, C), "f")
form = max(psd(TA, C), psd(TB, C)); L2 = pi - C
ok["invariant form"] = form < 1e-25; ok["L_2"] = int(mp.nint(L2 * 10 ** 7)) == 23137988
print("invariant form kept by T_A and T_B below 1e-25: %s; L_2 = %s" % (ok["invariant form"], mp.nstr(L2, 12)))
if CONTROL or not ok["invariant form"]:
    print("RESULT: the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]); sys.exit(1)
# ---------------------------------------------------------------- the density, in double precision
fF, fG, Cf = np.array([float(mp.re(v)) for v in Fc]), np.array([float(mp.re(v)) for v in Gc]), float(C)
pv = lambda a, w: np.polyval(a[::-1], w)
CEN = [mp.mpf("0.45") + I * mp.mpf("0.3")] + [mp.mpf(1) / 4 + I * mp.mpf(v) for v in ("0.55", "0.95", "1.45")]; TAY = []
for z_ in CEN:
    M = E.path([zs] + [zs + (z_ - zs) * mp.mpf(k) / 8 for k in range(1, 9)], cuse) * frob(zs); a = ptay(z_, TAU, E.g2, E.E2, NT)
    TAY.append([np.array([complex(v) for v in ytay(a, cuse, M[0, j], M[1, j], NT)]) for j in (0, 1)])
def dens(z):                                                # exp(phi) for 0 <= Re z <= 1/2, 0 <= Im z <= sqrt 3
    z = np.asarray(z, dtype=complex); out = np.zeros(z.shape); near = np.abs(z) < 0.5
    w = z[near] ** 2; f = pv(fF, w); out[near] = 1 / (np.abs(z[near]) * np.abs(f) ** 2 * (Cf - np.log(np.abs(z[near])) - (pv(fG, w) / f).real))
    which = np.argmin([np.abs(z - complex(c_)) for c_ in CEN], axis=0)
    for i, c_ in enumerate(CEN):
        m = ~near & (which == i); u = z[m] - complex(c_); y1, y2 = pv(TAY[i][0], u), pv(TAY[i][1], u); out[m] = 1 / (Cf * np.abs(y1) ** 2 - (np.conj(y1) * y2).real)
    return out
t = np.linspace(0, 1.5, 9); pz = 0.499999999 * np.exp(1j * t); pz2 = 0.500000001 * np.exp(1j * t)
patch = float(np.max(np.abs(dens(pz) / dens(pz2) - 1)))
gx, gw = np.polynomial.legendre.leggauss(24)
def panels(a, b, n): e = np.linspace(a, b, n + 1); return np.concatenate([(e[i + 1] - e[i]) / 2 * gx + (e[i + 1] + e[i]) / 2 for i in range(n)]), np.concatenate([(e[i + 1] - e[i]) / 2 * gw for i in range(n)])
TI = 2 * np.sqrt(3)
def psi(z, t=1j * TI): n = np.arange(-10, 11); return np.array([np.exp(3j * np.pi * t * (n + j / 3) ** 2 + 2j * np.pi * np.multiply.outer(np.asarray(z), 3 * n + j)).sum(-1) for j in range(3)])
Rc = 0.45; pts, wts, twoW = [], [], []
Y0 = Cf - np.log(Rc); ty, wy = panels(Y0, Y0 + 40, 12); th, wt = panels(0, np.pi / 2, 3)
rr = np.exp(Cf - ty); Z = np.multiply.outer(rr, np.exp(1j * th)); W = np.multiply.outer(wy * rr ** 2, wt); pts.append(Z.ravel()); wts.append(W.ravel())
al = np.arctan2(np.sqrt(3), 0.5)
for a, b, rm in ((0, al, lambda t: 0.5 / np.cos(t)), (al, np.pi / 2, lambda t: np.sqrt(3) / np.sin(t))):
    th, wt = panels(a, b, 5); u, wu = panels(0, 1, 6)
    for tt, ww in zip(th, wt): r = Rc + (rm(tt) - Rc) * u; pts.append(r * np.exp(1j * tt)); wts.append(ww * wu * (rm(tt) - Rc) * r)
zq, wq = np.concatenate(pts), np.concatenate(wts); dq = dens(zq)
area = 4 * float(np.sum(wq * dq ** 2)) + 2 * np.pi / (Y0 + 40); K = np.zeros((3, 3), complex)
for q in (zq, -zq, np.conj(zq), -np.conj(zq)):
    ps = psi(q); K += (np.conj(ps) * (wq * dq * np.exp(-6 * np.pi * q.imag ** 2 / TI))) @ ps.T
sym = max(np.abs(K.imag).max(), abs(K[0, 1] - K[0, 2]), abs(K[1, 1] - K[2, 2]), np.abs(K - K.conj().T).max())
ok["area 2 pi"] = abs(area - 2 * np.pi) < 1e-10; ok["K_L real, S_2 symmetric"] = bool(sym < 1e-13); ok["patches agree"] = patch < 1e-7
print("area - 2 pi below 1e-10: %s; K_L's imaginary part and S_2 asymmetry below 1e-13: %s" % (ok["area 2 pi"], ok["K_L real, S_2 symmetric"]))
# ---------------------------------------------------------------- the pencils (mpmath, 50 digits, K_L symmetrised)
Kr = K.real; a_, b_, d_, e_ = (mp.mpf(float(v)) for v in (Kr[0, 0], (Kr[0, 1] + Kr[0, 2] + Kr[1, 0] + Kr[2, 0]) / 4, (Kr[1, 1] + Kr[2, 2]) / 2, (Kr[1, 2] + Kr[2, 1]) / 2))
KL = mp.matrix([[a_, b_, b_], [b_, d_, e_], [b_, e_, d_]])
def J1(z, t): return mp.fsum(2 * (-1) ** n * mp.exp(I * pi * t * (n + mp.mpf(1) / 2) ** 2) * mp.sin((2 * n + 1) * pi * z) for n in range(22))
def dJ(t): return mp.fsum(2 * (-1) ** n * mp.exp(I * pi * t * (n + mp.mpf(1) / 2) ** 2) * (2 * n + 1) * pi for n in range(22))
Sz = lambda z, p, t: dJ(t) * J1(z + p, t) / (2 * pi * J1(z, t) * J1(p, t))
PSI = lambda j, z, t: mp.fsum(mp.exp(3 * I * pi * t * (n + mp.mpf(j) / 3) ** 2 + 2 * I * pi * (3 * n + j) * z) for n in range(-10, 11))
Pc = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
def fold(z):                                                # to the quarter cell, by the lattice, evenness and the mirror
    x = float(mp.re(z)) % 1; y = float(mp.im(z)) % TI; x, y = min(x, 1 - x), min(y, TI - y); return complex(x, y)
def pencil(s, t=TAU, tw=1, sh=0):
    zk = [(s * k + (k + 1) * t) / 6 + sh * t / 12 for k in range(3)]; p = (s + t) / 6 if s else (1 + t) / 2
    J3 = mp.diag([mp.exp(2 * I * pi * s * tw * k / 3) for k in range(3)]) * Pc; Ps = mp.matrix([[PSI(j, z, t) for z in zk] for j in range(3)])
    f = ((lambda z: Sz(-z - mp.mpf(s) / 12, p, t)), (lambda z: Sz(z + mp.mpf(1) / 2, p, t)), (lambda z: Sz(z + mp.mpf(s) / 6, p, t)))
    return [(J3 if a else mp.eye(3)) * Ps * mp.diag([f[a](z) for z in zk]) for a in range(3)], J3, zk
def KR(zk): return mp.diag([1 / mp.mpf(float(dens(np.array([fold(z)]))[0])) for z in zk])
def whit(K): L = mp.cholesky((K + K.H) / 2); return mp.inverse(L)
def ihalf(K): w, U = mp.eighe(K); return U * mp.diag([1 / mp.sqrt(v) for v in w]) * U.H
def ratios(As, KLs, KRs):
    out = []
    for A_, k1, k2 in zip(As, KLs, KRs):
        s = sorted((mp.sqrt(abs(v)) for v in mp.eighe((lambda M: M * M.H)(whit(k1) * A_ * whit(k2).H))[0]), reverse=True); out += [s[1] / s[0], s[2] / s[0]]
    return out
def barg(H1, H2): U1, U2 = mp.eighe(H1)[1], mp.eighe(H2)[1]; V = U1.H * U2; return mp.im(V[0, 0] * V[1, 1] * mp.conj(V[0, 1]) * mp.conj(V[1, 0]))
def Hs(As, k1, k2): w = ihalf(k1); wr = ihalf(k2); return [(lambda M: M * M.H)(w * A_ * wr) for A_ in As]
P = {s: pencil(s) for s in (1, -1, 0)}; R = {s: KR(P[s][2]) for s in P}; H = {s: Hs(P[s][0], KL, R[s]) for s in P}; Bv = {s: barg(H[s][0], H[s][1]) for s in P}
com = lambda a, b: a * b - b * a
Bev = barg(H[1][0] + H[-1][0], H[1][1] + H[-1][1]); d0 = abs(mp.det(I * com(H[0][0], H[0][1]))); dev = abs(mp.det(I * com(H[1][0] + H[-1][0], H[1][1] + H[-1][1])))
def disc(M): w = mp.eighe(M)[0]; return ((w[0] - w[1]) * (w[0] - w[2]) * (w[1] - w[2])) ** 2
dt = mp.re(mp.det(I * com(H[1][0], H[1][1])))
ok["mirror wall"] = max(abs(Bv[0]), abs(Bev), d0, dev) < 1e-40 and abs(Bv[1] + Bv[-1]) < 1e-40
ok["B(+1)"] = int(mp.nint(Bv[1] * 10 ** 11)) == 20383938 and abs(Bv[1] ** 2 - dt ** 2 / (4 * disc(H[1][0]) * disc(H[1][1]))) < 1e-35
base = ratios(P[1][0], [KL] * 3, [R[1]] * 3); flat = ratios(P[1][0], [mp.eye(3) * (2 * d_ + a_) / 3] * 3, [mp.eye(3)] * 3); shift = max(abs(f - b) / b for f, b in zip(flat, base)); shift2 = max(abs(f - b) / f for f, b in zip(flat, base))
wK = mp.eighe(KL)[0]; nums = [int(mp.nint(max(wK) / min(wK) * 10 ** 8)), int(mp.nint(mp.mnorm(com(KL, P[1][1]), "f") * 10 ** 8))] + [int(mp.nint(base[k] * 10 ** 9)) for k in (1, 3, 5)] + [int(mp.nint(abs(base[5] - base[3]) / base[3] * 10 ** 7))]
want = [209235291, 96837555, 222523, 686593, 713394, 390349]
six = [abs(b - f) / f for f, b in zip(flat, base)]; l2 = mp.sqrt(sum((b - f) ** 2 for f, b in zip(flat, base)) / sum(f ** 2 for f in flat))
six0 = [mp.mpf(v) for v in ("0.046", "0.148", "0.024", "0.429", "0.024", "0.429")]
ok["six shifts to three decimals"] = all(abs(a - b) <= mp.mpf("0.0005") for a, b in zip(six, six0)); ok["l_2 shift"] = int(l2 * 10 ** 4) == 351
# the flat ratio needs no metric: it is the singular-value ratio of A_2; again with library thetas and a direct SVD, against the card's own s_3/s_1(W_2)
qn = mp.exp(I * pi * TAU); th1 = lambda z: mp.jtheta(1, pi * z, qn); pp = (1 + TAU) / 6; zz = P[1][2]
A2 = mp.matrix([[PSI(j, z, TAU) for z in zz] for j in range(3)]) * mp.diag([pi * mp.jtheta(1, 0, qn, 1) * th1(z + mp.mpf(1) / 2 + pp) / (2 * pi * th1(z + mp.mpf(1) / 2) * th1(pp)) for z in zz])
sv = sorted(mp.svd_c(A2, compute_uv=False), reverse=True); f2 = sv[2] / sv[0]; own2 = [mp.mpf(686593 + e) / 10 ** 9 / f2 - 1 for e in (-mp.mpf(1) / 2, mp.mpf(1) / 2)]
ok["the printed curved ratio is wrong"] = abs(base[3] - mp.mpf("0.000686592537572")) < mp.mpf("1e-14") and not mp.mpf("0.0006865935") <= base[3] < mp.mpf("0.0006865936")
print("s_3/s_1(W_2), curved: %s; the card prints 0.0006865935..." % mp.nstr(base[3], 12))
ok["printed flat ratio"] = int(flat[3] * 10 ** 10) == 4803886
ok["0.42924 is the value"] = abs(f2 - flat[3]) < 1e-30 and max(six) == six[3] and own2[0] < six[3] < own2[1] and mp.mpf("0.42924") < own2[0] and own2[1] < mp.mpf("0.42925") and mp.mpf("0.300325") < shift < mp.mpf("0.300335")
print("the largest shift is at s_3/s_1(W_2); from the card's own printed curved ratio, with its rounding, it lies in [%s, %s]" % tuple(mp.nstr(v, 7) for v in own2))
print("the six shifts relative to the flat values: %s; relative l_2 shift %s; flat ratios %s, curved %s" % ([mp.nstr(v, 8) for v in six], mp.nstr(l2, 6), [mp.nstr(v, 10) for v in flat], [mp.nstr(v, 10) for v in base]))
ok["shift above 17 %"] = shift > 0.17 and shift2 > 0.17; ok["printed digits"] = all(abs(a - b) <= 1 for a, b in zip(nums, want))
print("B(+1) = %s; largest relative shift from the flat metric %s (of the curved), %s (of the flat); digits %s" % (mp.nstr(Bv[1], 10), mp.nstr(shift, 5), mp.nstr(shift2, 5), nums))
rng = np.random.default_rng(220); drift = mp.mpf(0)          # frames: my own random ones
for _ in range(12):
    G = [mp.matrix((rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)) + 2 * np.eye(3)).tolist()) for _ in range(5)]
    A3 = [G[0] * P[1][0][0] * G[2].H, G[0] * P[1][0][1] * G[3].H, G[1] * P[1][0][2] * G[4].H]; kl = [G[0] * KL * G[0].H, G[1] * KL * G[1].H]; kr = [G[2 + m] * R[1] * G[2 + m].H for m in range(3)]
    rt = ratios(A3, [kl[0], kl[0], kl[1]], kr); h = [(lambda M: M * M.H)(whit(kl[0]) * A3[m] * whit(kr[m]).H) for m in (0, 1)]
    drift = max(drift, abs(barg(*h) - Bv[1]), *(abs(u - v) for u, v in zip(rt, base)))
own = drift; drift = mp.mpf(0); d64 = 0.0; npa = lambda M: np.array([[complex(M[i, j]) for j in range(3)] for i in range(3)])
def seed(t, sl): return 97 * t + 31 * sl + 7
def frame(t, sl):
    s = seed(t, sl); return mp.matrix(3, 3) + mp.matrix([[(1 if r == c else 0) + (mp.mpf((s * (3 * r + c + 2) + 5) % 19 - 9) + I * ((s * (5 * r + 2 * c + 3) + 11) % 17 - 8)) / 40 for c in range(3)] for r in range(3)])
def np64(A3, kl, kr):                                       # the same in binary64
    H_ = []; out = []
    for m in range(3):
        k1 = kl[0] if m < 2 else kl[1]; W_ = np.linalg.inv(np.linalg.cholesky(npa(k1))) @ npa(A3[m]) @ np.linalg.inv(np.linalg.cholesky(npa(kr[m]))).conj().T
        s_ = np.linalg.svd(W_, compute_uv=False); out += [s_[1] / s_[0], s_[2] / s_[0]]; H_.append(W_ @ W_.conj().T)
    V_ = np.linalg.eigh(H_[0])[1].conj().T @ np.linalg.eigh(H_[1])[1]; return out + [(V_[0, 0] * V_[1, 1] * np.conj(V_[0, 1] * V_[1, 0])).imag]
ref64 = [float(v) for v in base] + [float(Bv[1])]; nonunit = True
for t_ in range(1, 73):
    G = [frame(t_, sl) for sl in range(5)]; nonunit &= all(mp.mnorm(g * g.H - mp.eye(3), "f") > 0.01 and abs(mp.det(g)) > 0.01 for g in G)
    A3 = [G[0] * P[1][0][0] * G[2].H, G[0] * P[1][0][1] * G[3].H, G[1] * P[1][0][2] * G[4].H]; kl = [G[0] * KL * G[0].H, G[1] * KL * G[1].H]; kr = [G[2 + m] * R[1] * G[2 + m].H for m in range(3)]
    rt = ratios(A3, [kl[0], kl[0], kl[1]], kr); h = [(lambda M: M * M.H)(whit(kl[0]) * A3[m] * whit(kr[m]).H) for m in (0, 1)]
    drift = max(drift, abs(barg(*h) - Bv[1]), *(abs(u - v) for u, v in zip(rt, base))); d64 = max(d64, max(abs(u - v) for u, v in zip(np64(A3, kl, kr), ref64)))
ok["frame invariance"] = max(own, drift) < 1e-34 and nonunit; ok["binary64 drift"] = d64 < 1e-12
print("the card's 72 frames: invertible and not unitary %s; ratios and B unchanged below 1e-34: %s, in binary64 below 1e-12: %s" % (nonunit, drift < 1e-34, ok["binary64 drift"]))
vec = lambda As, kr, h: ratios(As, [KL] * 3, [kr] * 3) + [abs(barg(h[0], h[1]))]
v0 = base + [abs(Bv[1])]; tog = {}
a1 = pencil(1, t=2 * I)[0]; tog["R1"] = (a1, R[1]); a2 = pencil(1, tw=0)[0]; tog["R2"] = (a2, R[1]); a3, _, z3 = pencil(1, sh=1); tog["R3"] = (a3, KR(z3)); tog["R4"] = (P[0][0], R[0])
moves = {k: max(abs(u - v) for u, v in zip(vec(As, kr, Hs(As, KL, kr)), v0)) for k, (As, kr) in tog.items()}
ok["four toggles active"] = all(v > 1e-4 for v in moves.values())
print("toggles move the vector by %s" % {k: mp.nstr(v, 3) for k, v in moves.items()})
print("DECISIVE: c* = 0.690675117568 is the one root on [0.689, 0.692], with the printed puncture series, the limit from Re tau > 0, with Markoff's relation, an invariant form, L_2 = 2.3137988 and area 2 pi: %s"
      % all(ok[k] for k in ("one sign change on [0.689, 0.692]", "c*", "Fricke", "limit from Re tau > 0", "invariant form", "L_2", "area 2 pi")))
print("DECISIVE: K_L is real and S_2 symmetric; B(0), B_even and their commutator determinants vanish, and B(+1) = -B(-1) = 0.00020383938: %s" % (ok["K_L real, S_2 symmetric"] and ok["mirror wall"] and ok["B(+1)"]))
print("DECISIVE: the metric shifts the ratios by over 17 %%, the printed digits agree, ratios and B are frame independent: %s" % (ok["shift above 17 %"] and ok["printed digits"] and ok["frame invariance"]))
print("DECISIVE: all four toggles stay active: %s" % ok["four toggles active"])
print("DECISIVE: the largest componentwise shift is 0.42924 of the flat value and 0.30033 of the curved, as printed, attained on s_3/s_1(W_2), flat 0.0004803886; the six to three decimals and the l_2 shift 0.0351 are as printed: %s" % (ok["0.42924 is the value"] and ok["printed flat ratio"] and ok["six shifts to three decimals"] and ok["l_2 shift"]))
good = all(ok.values())
print("DECISIVE: the curved ratio there is 0.0006865925, not 0.0006865935 as the card prints: %s" % ok["the printed curved ratio is wrong"])
print("RESULT: %s" % ("RETURN: everything reproduces but one printed value, the curved ratio 0.0006865925 and not 0.0006865935" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
