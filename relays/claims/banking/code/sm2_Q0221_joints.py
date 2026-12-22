#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0221 (the refile of Q0179). mpmath, numpy, scipy; main's frame C written in beside this script
(sm2_frame_kernel.py), L_2 from my own solver of Lame's equation.

    python3 relays/claims/banking/code/sm2_Q0221_joints.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0221_joints.py --control  # C03's section taken constant (1, 2, 3): it is not invariant, exit 1

  * L_2: c with both traces real, by Newton (c = 0 at i and rho by symmetry); the one constant C for which both monodromies keep conj(T) H T^T = H; L_2 = pi - C.
  * The eight countermodels at tau_A = 1/5 + 7i/5, tau_A + 1, -1/tau_A (L shifted by ln|tau|, checked against a live solve), over antipodal classes.
  * The cusp: slopes of the ratios from Im tau = 80 to 100 at Re tau = 1/7, ray by ray, in 340 digits; the overlap limits at 100.
  * The -15 Gram pair: the card does not say how z couples to the lattice vector nor how the 3 x 3 matrix is formed. Read as H_jk = sum over the
    probes of theta_j(z) conj theta_k(z), theta_j(z) = sum over v in Z^2 + j mu of exp(i pi tau v.Gv + 2 pi i z l.v), for l in a list of couplings.
"""
import sys, itertools
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
import sm2_frame_kernel as K

CONTROL = "--control" in sys.argv
mp.mp.dps = 30; I = mp.mpc(0, 1); pi = mp.pi; ok = {}; HF = Fr(1, 2)
_, QI, QJ, QK, EPS, _U, ED, BLOCKS = K.setup()
conj = lambda A: A.apply(mp.conj)
# ---------------------------------------------------------------- L_2 from Lame's equation
NT = 56
def sig(k, n): return sum(d ** k for d in range(1, n + 1) if n % d == 0)
class Curve:
    def __init__(s, t):
        q = mp.exp(2j * pi * t); e = lambda k: mp.fsum(sig(k, n) * q ** n for n in range(1, 24)); s.t = t; s.cache = {}
        s.g2, s.g3, s.E2 = 4 * pi ** 4 / 3 * (1 + 240 * e(3)), 8 * pi ** 6 / 27 * (1 - 504 * e(5)), 1 - 24 * e(1)
    def ptay(s, z):
        if z not in s.cache:
            u = d = mp.mpf(0)
            for n in range(-14, 15): x = pi * (z + n * s.t); sn = mp.sin(x); u += 1 / sn ** 2; d += -2 * mp.cos(x) / sn ** 3
            a = [pi ** 2 * (u - s.E2 / 3), pi ** 3 * d]
            for n in range(NT - 2): a.append((6 * mp.fdot(a[:n + 1], a[n::-1]) - (s.g2 / 2 if n == 0 else 0)) / ((n + 1) * (n + 2)))
            s.cache[z] = a
        return s.cache[z]
    def path(s, pts, c):
        M = mp.eye(2)
        for z, w in zip(pts, pts[1:]):
            a = s.ptay(z); S = mp.matrix(2, 2)
            for j, (u, v) in enumerate(((1, 0), (0, 1))):
                y = [mp.mpf(u), mp.mpf(v)]
                for n in range(NT - 2): y.append(-(mp.fdot(a[:n + 1], y[n::-1]) / 4 + c * y[n]) / ((n + 1) * (n + 2)))
                S[0, j] = mp.polyval(y[::-1], w - z); S[1, j] = mp.polyval([k * y[k] for k in range(NT - 1, 0, -1)], w - z)
            M = S * M
        return M
    def mono(s, c):
        z0 = (1 + s.t) / 2; n = max(8, int(mp.ceil(8 * abs(s.t)))); return s.path([z0 + mp.mpf(k) / 8 for k in range(9)], c), s.path([z0 + s.t * mp.mpf(k) / n for k in range(n + 1)], c)
    def solve(s, c):
        f = lambda c: [mp.im(M[0, 0] + M[1, 1]) for M in s.mono(c)]
        for _ in range(12):
            f0 = f(c); d = mp.mpf(10) ** -14; fx, fy = f(c + d), f(c + I * d); J = mp.matrix([[(fx[k] - f0[k]) / d, (fy[k] - f0[k]) / d] for k in (0, 1)])
            h = mp.lu_solve(J, mp.matrix(f0)); c -= h[0] + I * h[1]
            if mp.norm(h) < 1e-13: break
        return c
    def L2(s, c):
        P2 = {1: s.g2 / 20, 2: s.g3 / 28}; N = 50
        for n in range(3, N): P2[n] = mp.mpf(3) / ((2 * n + 3) * (n - 2)) * mp.fsum(P2[m] * P2[n - 1 - m] for m in range(1, n - 1))
        F, G = [mp.mpf(1)], [mp.mpf(0)]
        for n in range(1, N):
            src = lambda a: c * a[n - 1] + mp.fsum(P2[m] * a[n - 1 - m] for m in range(1, n)) / 4
            F.append(-src(F) / (4 * n * n)); G.append(-(src(G) + 4 * n * F[n]) / (4 * n * n))
        z = (1 + s.t) / 6; w = z * z; f, g = mp.polyval(F[::-1], w), mp.polyval(G[::-1], w); fp, gp = (2 * z * mp.polyval([k * a[k] for k in range(N - 1, 0, -1)], w) for a in (F, G))
        r = mp.sqrt(z); L = mp.log(z); y1 = r * f; d1 = r * fp + y1 / (2 * z); Fz = mp.matrix([[y1, y1 * L + r * g], [d1, d1 * L + y1 / z + r * gp + r * g / (2 * z)]])
        z0 = (1 + s.t) / 2; Q = mp.inverse(s.path([z0 + (z - z0) * mp.mpf(k) / 8 for k in range(9)], c)) * Fz
        T = [mp.inverse(Q) * M * Q for M in s.mono(c)]; H = lambda C: mp.matrix([[C, -mp.mpf(1) / 2], [-mp.mpf(1) / 2, 0]]); res = lambda M, C: conj(M) * H(C) * M.T - H(C)
        r0, r1 = res(T[1], 0), res(T[1], 1); k = max(itertools.product((0, 1), repeat=2), key=lambda ij: abs(r1[ij] - r0[ij])); C = mp.re(-r0[k] / (r1[k] - r0[k]))
        return pi - C, max(mp.mnorm(res(M, C), "f") for M in T)
tA, tB = mp.mpc(mp.mpf(1) / 5, mp.mpf(7) / 5), mp.mpc(mp.mpf(1) / 3, mp.mpf(11) / 4); SP = {"i": mp.mpc(0, 1), "rho": mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2), "Fricke apex": mp.mpc(mp.mpf(1) / 2, mp.sqrt(5) / 2)}
Lv = {}; bad = mp.mpf(0)
def live(name, t, c, fixed=False): C = Curve(t); c = c if fixed else C.solve(c); Lv[name], e = C.L2(c); globals().__setitem__("bad", max(bad, e)); return c
live("i", SP["i"], mp.mpc(0), True); live("rho", SP["rho"], mp.mpc(0), True);   # c = 0 there by the extra symmetry; the form is checked
c1 = live("Fricke apex", SP["Fricke apex"], mp.mpc(0)); cA = live("A", tA, mp.mpc("0.4"))
c = cA
for k in (1, 2, 3): c = Curve(tA + (tB - tA) * mp.mpf(k) / 3).solve(c)
live("B", tB, c); live("SA", -1 / tA, cA * tA ** 2)        # c has weight 2
ok["L_2"] = bad < 1e-14 and abs(Lv["SA"] - Lv["A"] - mp.log(abs(tA))) < 1e-14 and min(Lv.values()) > 1.5
print("L_2: %s; one form kept by both monodromies below 1e-14 and L_2(-1/tau) = L_2 + ln|tau|: %s" % ({k: mp.nstr(v, 10) for k, v in Lv.items()}, ok["L_2"]))
# ---------------------------------------------------------------- the frame
CH = {"C1": (1, -4), "C2": (1, 2), "C0": (1, 1)}
_c = {}
def parts(t, a, b, ch):                                     # per unit: the residue, c_s without the overlap term, |a_0|^2
    key = (mp.nstr(t, 25), a, b, ch)
    if key in _c: return _c[key]
    y = mp.im(t); q = mp.exp(I * pi * t); t1p = mp.pi * mp.jtheta(2, 0, q) * mp.jtheta(3, 0, q) * mp.jtheta(4, 0, q); ql, qr = CH[ch]
    ap, am, bp, bm = (ql + qr) * a, (ql - qr) * a, (ql + qr) * b, (ql - qr) * b; e = mp.exp(-2 * I * pi * K.f2m(ql * a))
    kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}; sh = {"1": (HF, HF), "i": (HF, 0), "j": (0, HF), "k": (0, 0)}; out = {}
    for s in K.UNITS:
        u, v = (ap + sh[s][0], bp + sh[s][1]), (am + sh[s][0], bm + sh[s][1])
        if K.is_zero(u) or K.is_zero(v): out[s] = None; continue
        r = kap[s] * K.thc_mp(K.f2m(u[0]), K.f2m(u[1]), 0, t) * K.thc_mp(K.f2m(v[0]), K.f2m(v[1]), 0, t) / t1p
        al, be = u[0] - HF, u[1] - HF; al -= round(al); be -= round(be); z = K.f2m(al) * t + K.f2m(be)
        a0 = 2 * I * pi * K.f2m(al) + pi * mp.jtheta(1, pi * z, q, 1) / mp.jtheta(1, pi * z, q)
        out[s] = (r, K.F_u(u[0] - HF, u[1] - HF, t, y) + pi * mp.log(y) - 2 * pi * (mp.euler + mp.log(pi)), abs(a0) ** 2)
    _c[key] = out; return out
def Mw(t, L, a, b, ch, omit=False):
    M = mp.zeros(2, 2)
    for s, p in parts(t, a, b, ch).items():
        if p is None: continue
        N = 2 * pi * L + p[1] - (0 if omit else pi * p[2] * mp.exp(-2 * L))
        if N > 0: M += mp.sqrt(N) * p[0] * ED[s]
    return M
S1 = [c * K.S.c(HF) for c in K.TRIPLET]; S2 = [K.serre(c, Fr(3, 2), K.e2) for c in S1]
def sec(which, t): return [mp.mpc(1), mp.mpc(2), mp.mpc(3)] if which == "const" else [K.ev(c, t) for c in (S1 if which == 1 else S2)]
def Y(M, c3, tilde):
    S_ = c3[0] * QI + c3[1] * QJ + c3[2] * QK; S_ = EPS * conj(S_) * EPS.T if tilde else S_
    return mp.matrix([[sum(((A.T * EPS * S_ * B)[m, n] * M[m, n] for m in (0, 1) for n in (0, 1)), mp.mpc(0)) for B in BLOCKS] for A in BLOCKS])
def svdU(Y_): U, s, _ = mp.svd_c(Y_); return [s[1] / s[0], s[2] / s[0]], mp.matrix([[U[r, 2 - c] for c in range(3)] for r in range(3)])
def vec(Yu, Yd): (a, U), (b, V) = svdU(Yu), svdU(Yd); W = U.H * V; return a + b + [abs(W[0, 1]), abs(W[1, 2]), abs(W[0, 2])]
def rays(N): return [p for p in ((Fr(i, N), Fr(j, N)) for i in range(N) for j in range(N)) if p != (0, 0) and p <= ((-p[0]) % 1, (-p[1]) % 1)]
def ihalf(H): w, U = mp.eighe(H); return U * mp.diag([1 / mp.sqrt(x) for x in w]) * U.H
def model(t, L, N=5, s=1, plus=False, omit=False, gram=False, dil=False):
    c3 = sec(s, t); P = rays(N); acc = [mp.mpf(0)] * 7; hl = hr = [None, None]
    if gram:
        hl, hr = [], []
        for tl in (not plus, plus):
            Gs = [Y(Mw(t, L, a, b, "C0"), c3, tl and gram == "own") for a, b in P]; GL = sum((G * G.H for G in Gs), mp.zeros(3, 3)); GR = sum((G.H * G for G in Gs), mp.zeros(3, 3))
            for l, G in ((hl, GL), (hr, GR)): l.append(ihalf(mp.eye(3) + 2 * G / (G[0, 0] + G[1, 1] + G[2, 2])))
    for a, b in P:
        ys = [Y(Mw(t, L, a, b, "C1", omit), c3, not plus), Y(Mw(t, L, *(((2 * a) % 1, (2 * b) % 1) if dil else (a, b)), "C2", omit), c3, plus)]
        if gram: ys = [hl[k] * ys[k] * hr[k] for k in (0, 1)]
        acc = [x + v for x, v in zip(acc, vec(*ys))]
    return [x / len(P) for x in acc]
dist = lambda u, v: max(abs(x - y) for x, y in zip(u, v)); T3 = [(tA, Lv["A"]), (tA + 1, Lv["A"]), (-1 / tA, Lv["A"] + mp.log(abs(tA)))]
cst = mp.euler + mp.log(pi); ford = lambda t: mp.log(mp.im(tA)) / 2 - mp.log(2) - mp.log(mp.im(t)) / 2 + cst       # L_2 from tilde-L_2 = Ford height
VAR = {"C02": dict(N=7), "C03": dict(s="const" if CONTROL else 2), "C04": dict(plus=True), "C05": None, "C06": dict(omit=True), "C07": dict(gram="one"), "C07, a metric per sector": dict(gram="own"), "C08": dict(dil=True)}
bs = [model(t, L) for t, L in T3]; inv = {"base": max(dist(bs[0], v) for v in bs[1:])}; shift = {}; rel = {}
for k, kw in VAR.items():
    vs = [model(t, ford(t)) if k == "C05" else model(t, L, **kw) for t, L in T3]; inv[k] = max(dist(vs[0], v) for v in vs[1:]); shift[k] = dist(vs[0], bs[0]); rel[k] = max(abs(x - y) / abs(y) for x, y in zip(vs[0], bs[0]))
vB = model(tB, Lv["B"]); w = [1 / mp.im(tA) ** 2, 1 / mp.im(tB) ** 2]; shift["C01"] = dist([(x + y) / 2 for x, y in zip(bs[0], vB)], [(w[0] * x + w[1] * y) / sum(w) for x, y in zip(bs[0], vB)])
ok["invariance"] = max(inv.values()) < 1e-10; ok["shifts"] = len(shift) == 9 and min(shift.values()) > 1e-3
print("invariance under T and S below 1e-10: %s; largest shift: %s" % ({k: bool(v < 1e-10) for k, v in inv.items()}, {k: mp.nstr(shift[k], 4) for k in sorted(shift)}))
ok["9.4 and 13.4 %"] = mp.mpf("0.094") <= shift["C03"] < mp.mpf("0.095") and abs(shift["C07"] - mp.mpf("0.134")) < 6e-4
print("C03 and C07 against 9.4 %% and 13.4 %% (largest entrywise shift): %s; relative shifts %s, %s" % (ok["9.4 and 13.4 %"], mp.nstr(rel["C03"], 4), mp.nstr(rel["C07"], 4)))
low = {k: min(v[1], v[3]) for k, t in SP.items() for v in [model(t, Lv[k])]}; lowp = {k: min(v[1], v[3]) for k, t in SP.items() for v in [model(t, Lv[k], plus=True)]}
ok["3/100"] = min(list(low.values()) + list(lowp.values())) > mp.mpf(3) / 100
print("lowest s_2/s_0 at the special points: W- %s, W+ %s" % ({k: mp.nstr(v, 4) for k, v in low.items()}, {k: mp.nstr(v, 4) for k, v in lowp.items()}))
# ---------------------------------------------------------------- the cusp
mp.mp.dps = 340; _c.clear(); I = mp.mpc(0, 1); pi = +mp.pi; Lc = pi + mp.log(pi) - 3 * mp.log(2); _, QI, QJ, QK, EPS, _U, ED, BLOCKS = K.setup(); sl = {k: [] for k in range(4)}; ov = {}
cusp = {}
for y_ in (80, 100):
    t = mp.mpc(mp.mpf(1) / 7, y_); c3 = sec(1, t)
    for a, b in rays(5):
        Ms = [Mw(t, Lc, a, b, ch) for ch in ("C1", "C2")]
        for plus in ((False,) if y_ == 80 else (False, True)): cusp[(y_, a, b, plus)] = vec(Y(Ms[0], c3, not plus), Y(Ms[1], c3, plus))
for a, b in rays(5):
    for k in range(4): sl[k].append(-mp.log(cusp[(100, a, b, False)][k] / cusp[(80, a, b, False)][k]) / (40 * pi))
want = [mp.mpf(1) / 10, mp.mpf(1) / 2, mp.mpf(1) / 5, mp.mpf(11) / 20]; mins = [min(sl[k]) for k in range(4)]; err = [abs(m - w_) for m, w_ in zip(mins, want)]
for plus, lim in ((False, (5, 5, 7)), (True, (7, 7, 5))): ov[plus] = max(abs(sum(cusp[(100, a, b, plus)][4 + j] for a, b in rays(5)) / 12 - mp.mpf(lim[j]) / 12) for j in range(3))
ok["exponents"] = max(err) < 1e-6; ok["limits"] = max(ov.values()) < 1e-9
print("smallest slopes over the 12 rays, 80 to 100: %s; distance from (1/10, 1/2, 1/5, 11/20): %s; all below 1e-6: %s; per-ray slopes of s_1/s_0(C1): %s" % ([mp.nstr(m, 9) for m in mins], [mp.nstr(e, 3) for e in err], ok["exponents"], sorted({mp.nstr(x, 6) for x in sl[0]})))
print("overlap limits at 100 within 1e-9: %s" % ok["limits"]); mp.mp.dps = 30; I = mp.mpc(0, 1); pi = +mp.pi
# ---------------------------------------------------------------- the walk moments, by integer traces: tr over B_j from the 216-point group
C_ = lambda v: (v[1], v[2], v[0]); s_ = lambda v: ((3 * v[1] * v[2] - v[0]) % 9, v[2], v[1]); O = [(1, 1, 1)]
for v in O: O += [u for u in {C_(v), s_(v)} if u not in O]
ix = {v: i for i, v in enumerate(O)}; cp, sp_ = (tuple(ix[f(v)] for v in O) for f in (C_, s_)); o_ = lambda p, q: tuple(p[i] for i in q); inv_ = lambda p: tuple(int(x) for x in np.argsort(p)); G = [tuple(range(72))]; seen = set(G)
for g in G:
    for f in (cp, sp_):
        h = o_(f, g)
        if h not in seen: seen.add(h); G.append(h)
Hs = [g for g in G if g[0] == 0]; h1 = next(g for g in Hs if g != G[0]); ex = {G[0]: 0, h1: 1, o_(h1, h1): 2}; sect = {}
for g in G: sect.setdefault(g[0], g)
WL, WR, WX = o_(sp_, o_(cp, cp)), o_(sp_, cp), o_(cp, o_(sp_, cp)); W = {j: np.zeros((72, 72), complex) for j in (0, 1)}
for x in range(72):
    for g in (WL, inv_(WL), WR, inv_(WR), WX, inv_(WX)):
        e = ex[o_(inv_(sect[g[x]]), o_(g, sect[x]))]
        for j in W: W[j][g[x], x] += np.exp(2j * np.pi * j * e / 3)
mom = [np.trace(np.linalg.matrix_power(W[0], r)) - np.trace(np.linalg.matrix_power(W[1], r)) for r in (2, 4, 6)]
Cm = np.zeros((72, 72)); Cm[list(cp), range(72)] = 1; pr = [(np.eye(72) + np.exp(-2j * np.pi * j / 3) * Cm + np.exp(2j * np.pi * j / 3) * Cm @ Cm) / 3 for j in (0, 1)]
Wt = W[0]; sm = [np.trace(np.linalg.matrix_power(Wt / 2, r) @ pr[0]) - np.trace(np.linalg.matrix_power(Wt, r) @ pr[1]) for r in (2, 4, 6)]    # W on functions, C-sectors
hit = lambda a, b: all(abs(m - w_) < 1e-6 for m, w_ in zip(a, b))
ok["moments"] = len(O) == 72 and len(G) == 216 and hit(sm, (18, 162, 1458)) and hit(mom, (54, 2430, 91854))
print("tr W_6(B_0)^r - tr W_6(B_1)^r, r = 2, 4, 6, for the bundles induced from Stab(1,1,1): %s; tr (W_6/2)^r on C = 1 less tr W_6^r on C = omega: %s" % tuple([int(round(m.real)) for m in v] for v in (mom, sm)))
om = np.exp(2j * np.pi / 3); T_ = np.diag([1, om ** 2, om]); S_ = np.array([[1, 1, 1], [1, om, om ** 2], [1, om ** 2, om]]) / np.sqrt(3); D = np.diag([0, 1, -1]).astype(complex)
gen = [U @ D @ U.conj().T for U in (np.eye(3), S_, T_ @ S_, T_ @ T_ @ S_)]; same = lambda a, b: np.linalg.norm(a @ b - b @ a) < 1e-10
ok["generators"] = all(np.linalg.norm(a - b) > 0.1 for a, b in itertools.combinations(gen, 2)) and [[same(a, b) for b in gen] for a in gen] == [[True, False, False, False]] + [[False, True, True, True]] * 3
# ---------------------------------------------------------------- the -15 Gram pair, natural readings
tq = 0.2 + 1.5j; zp = [(k + 1) / 7 + 1j * (k + 2) / 11 for k in range(3)]; P_ = (S_ @ S_).real; LAT = {"L": (np.array([[2, 1], [1, 8]]), (1 / 3, 1 / 3)), "L'": (np.array([[4, 1], [1, 4]]), (1 / 3, -1 / 3))}
n = np.arange(-9, 10); X0, X1 = np.meshgrid(n, n, indexing="ij")
def gram(name, l, viaG):
    g, mu = LAT[name]; l = g @ np.array(l) if viaG else np.array(l); M = np.zeros((3, 3), complex)
    for j in range(3):
        a, b = X0 + j * mu[0], X1 + j * mu[1]; Q = g[0, 0] * a * a + 2 * g[0, 1] * a * b + g[1, 1] * b * b
        for k, z in enumerate(zp): M[j, k] = np.exp(1j * np.pi * tq * Q + 2j * np.pi * z * (l[0] * a + l[1] * b)).sum()
    return M @ M.conj().T
dev = {}
for l in ((1, 0), (0, 1), (1, 1), (1, -1), (0, 0)):
    for viaG in (False, True):
        a, b = gram("L", l, viaG), gram("L'", l, viaG); key = (l, "G" if viaG else "1"); dev[key] = np.linalg.norm(P_ @ a @ P_ - b) / np.linalg.norm(b)
flip_fails = min(dev.values()) > 1e-3
print("P H(L_15) P against H(L'_15), relative distance by coupling: %s" % {str(k): "%.3f" % v for k, v in dev.items()})
print("DECISIVE: L_2 is live and covariant; the frame and the countermodels C02 to C08 are invariant under T and S and all eight shift the 7-vector by more than 1e-3; C03 and C07 by 9.4 %% and 13.4 %%: %s, %s" % (ok["L_2"] and ok["invariance"] and ok["shifts"], ok["9.4 and 13.4 %"]))
print("DECISIVE: s_2/s_0 exceeds 3/100 at i, rho and the Fricke apex; the overlap limits hold; four generators on two eigenbases: %s" % (ok["3/100"] and ok["limits"] and ok["generators"]))
print("DECISIVE: 18, 162, 1458 are the moments of W_6/2 on C = 1 less those of W_6 on C = omega; the induced bundles' trace differences are 54, 2430, 91854: %s" % ok["moments"])
print("DECISIVE: the smallest slopes from 80 to 100 agree with (1/10, 1/2, 1/5, 11/20) within 1e-6: %s" % ok["exponents"])
print("DECISIVE: P H(L_15) P = H(L'_15) fails in every reading tried: %s" % flip_fails)
good = all(ok.values()) and flip_fails and not CONTROL
print("RESULT: %s" % ("RETURN: the countermodels and the cusp reproduce; the walk moments are not those of the traces printed, and the discriminant -15 Gram pair is not defined on the card and its stated flip fails in every natural reading" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
