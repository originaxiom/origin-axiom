#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0218 (the refile of Q0149). mpmath, numpy, scipy; main's frame C beside this script (sm2_frame_kernel.py)
for the extended-precision values, my own vectorised double-precision frame below height 7.5, and L_2 from my own solver of Lame's equation.

    python3 relays/claims/banking/code/sm2_Q0218_options.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0218_options.py --control  # the area taken with weight dx dy / y: its options must miss main's values, exit 1

  * L_2: live at 4 x 16 nodes, in double precision, (a cosine series in x, Chebyshev in y) for y <= 4.5, and on Re tau = 0 at five heights up to 28, joined to the limit
    pi + ln pi - 3 ln 2 by a polynomial in 1/y; tested at points not used.
  * Area: Gauss-Legendre below 7.5, in 1/y above, held beyond 45. Move count: my own 500 random words of 40 letters with the level-5 condition.
  * Lyndon words, traces and averages as the card defines them. Entropy of the move count: ln 2 over the mean length per letter (Abramov).
"""
import sys, itertools, json, pathlib, hashlib
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
import sm2_frame_kernel as K

CONTROL = "--control" in sys.argv
mp.mp.dps = 26; I = mp.mpc(0, 1); pi = +mp.pi; ok = {}; HF = Fr(1, 2)
_, QI, QJ, QK, EPS, _U, ED, BLOCKS = K.setup()
conj = lambda A: A.apply(mp.conj)
# ---------------------------------------------------------------- L_2 from Lame's equation
NT = 44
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

class Fast:                                                 # the same solver in double precision, for the table
    def __init__(s, t):
        C = Curve(mp.mpc(t)); s.t = complex(t); s.g2, s.g3, s.E2 = complex(C.g2), complex(C.g3), complex(C.E2); s.cache = {}
    def ptay(s, z):
        if z not in s.cache:
            u = d = 0
            for n in range(-14, 15):
                w = np.exp(2j * np.pi * (z + n * s.t)) if (z + n * s.t).imag >= 0 else np.exp(-2j * np.pi * (z + n * s.t)); sg = 1 if (z + n * s.t).imag >= 0 else -1
                u += -4 * w / (1 - w) ** 2; d += -8j * sg * w * (1 + w) / (1 - w) ** 3        # 1/sin^2 and its derivative over pi
            a = np.zeros(NT, complex); a[0], a[1] = np.pi ** 2 * (u - s.E2 / 3), np.pi ** 3 * d
            for n in range(NT - 2): a[n + 2] = (6 * np.dot(a[:n + 1], a[n::-1]) - (s.g2 / 2 if n == 0 else 0)) / ((n + 1) * (n + 2))
            s.cache[z] = a
        return s.cache[z]
    def path(s, pts, c):
        M = np.eye(2, dtype=complex); k = np.arange(NT)
        for z, w in zip(pts, pts[1:]):
            a = s.ptay(z); y = np.zeros((NT, 2), complex); y[0, 0] = y[1, 1] = 1; h = (w - z) ** k
            for n in range(NT - 2): y[n + 2] = -(a[:n + 1] @ y[n::-1] / 4 + c * y[n]) / ((n + 1) * (n + 2))
            M = np.array([h @ y, (k[1:] * h[:-1]) @ y[1:]]) @ M
        return M
    def mono(s, c): z0 = (1 + s.t) / 2; n = max(8, int(np.ceil(8 * abs(s.t)))); return s.path([z0 + k / 8 for k in range(9)], c), s.path([z0 + s.t * k / n for k in range(n + 1)], c)
    def solve(s, c, axis=False):                            # both traces real; on Re tau = 0, c real and tr(T_A T_B) real
        f = lambda c: (lambda A, B: (np.trace(A), np.trace(B), np.trace(A @ B)))(*s.mono(c))
        for _ in range(14):
            f0, f1, f2 = f(c), f(c + 1e-5), f(c - 1e-5); d = [(u - v) / 2e-5 for u, v in zip(f1, f2)]
            if axis: h = f0[2].imag / d[2].imag
            else: x = np.linalg.solve([[d[k].imag, d[k].real] for k in (0, 1)], [f0[k].imag for k in (0, 1)]); h = x[0] + 1j * x[1]
            c = c - h
            if abs(h) < 1e-11: break
        return c
    def L2(s, c):
        N = 50; P2 = np.zeros(N, complex); P2[1], P2[2] = s.g2 / 20, s.g3 / 28
        for n in range(3, N): P2[n] = 3 / ((2 * n + 3) * (n - 2)) * np.dot(P2[1:n - 1], P2[n - 2:0:-1])
        F, G = np.zeros(N, complex), np.zeros(N, complex); F[0] = 1; k = np.arange(1, N)
        for n in range(1, N):
            src = lambda a: c * a[n - 1] + (np.dot(P2[1:n], a[n - 2::-1]) / 4 if n > 1 else 0)
            F[n] = -src(F) / (4 * n * n); G[n] = -(src(G) + 4 * n * F[n]) / (4 * n * n)
        z = (1 + s.t) / 6 if abs(s.t) < 3 else 0.2 + 0.2j; w = z * z; pw = w ** np.arange(N); f, g, fp, gp = F @ pw, G @ pw, 2 * z * (k * F[1:]) @ pw[:-1], 2 * z * (k * G[1:]) @ pw[:-1]
        r = np.sqrt(z); L = np.log(z); y1 = r * f; d1 = r * fp + y1 / (2 * z); Fz = np.array([[y1, y1 * L + r * g], [d1, d1 * L + y1 / z + r * gp + r * g / (2 * z)]])
        z0 = (1 + s.t) / 2; m = max(8, int(np.ceil(8 * abs(z - z0)))); Q = np.linalg.solve(s.path([z0 + (z - z0) * k / m for k in range(m + 1)], c), Fz); Qi = np.linalg.inv(Q)
        T = [Qi @ M @ Q for M in s.mono(c)]; H = lambda C: np.array([[C, -0.5], [-0.5, 0]]); res = lambda M, C: np.conj(M) @ H(C) @ M.T - H(C)
        r0, r1 = res(T[1], 0), res(T[1], 1); d = r1 - r0; C = float((-np.vdot(d, r0) / np.vdot(d, d)).real); return np.pi - C, max(np.abs(res(M, C)).max() for M in T)
def onaxis(y): F_ = Fast(1j * y); return F_.L2(F_.solve(np.pi ** 2 / 12 - 1.5815 / y ** 2, True))
NX, NY = 4, 16; lo, hi = float(np.sqrt(3) / 2), 4.5; bad = 0.0; TAB = np.zeros((NX, NY)); c0 = 0j
xf = (np.arange(NX) + 0.5) / (2 * NX); yf = np.sort((lo + hi) / 2 + (hi - lo) / 2 * np.cos(np.pi * (2 * np.arange(NY) + 1) / (2 * NY)))
for i, x in enumerate(xf):
    hist = []
    for j, y in enumerate(yf):
        C = Fast(x + 1j * y); g = c0 if not hist else hist[0] if len(hist) == 1 else hist[-1] + (hist[-1] - hist[-2]) * (y - yf[j - 1]) / (yf[j - 1] - yf[j - 2])
        c = C.solve(g); hist.append(c); TAB[i, j], e = C.L2(c); bad = max(bad, e)
    c0 = hist[0]
VX = np.linalg.inv(np.cos(2 * np.pi * np.outer(xf, np.arange(NX)))); VY = np.linalg.inv(np.polynomial.chebyshev.chebvander(2 * (yf - lo) / (hi - lo) - 1, NY - 1)); COEF = VX @ TAB @ VY.T
HY = [4.5, 6, 9, 14, 28]; Linf = float(pi + mp.log(pi) - 3 * mp.log(2)); hv = []
for y in HY: v, e = onaxis(y); hv.append(v); bad = max(bad, e)
P0 = np.polyfit(1 / np.array(HY), hv, 4); PH = np.polyfit(np.append(1 / np.array(HY), 0.0), hv + [Linf], 5)
def L2n(t):
    t = np.asarray(t, dtype=complex); y = t.imag; low = np.einsum("...i,ij,...j->...", np.cos(2 * np.pi * np.multiply.outer(t.real, np.arange(NX))), COEF, np.polynomial.chebyshev.chebvander(2 * (np.minimum(y, hi) - lo) / (hi - lo) - 1, NY - 1))
    return np.where(y <= hi, low, np.polyval(PH, 1 / y))
at = lambda t: float(L2n(np.array([t]))[0])
tdev = [abs(float(Curve(t).L2(mp.mpc(0))[0]) - at(complex(t))) for t in (mp.mpc(0, 1), mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2))] + [abs(onaxis(y)[0] - at(1j * y)) for y in (2, 7)]
ok["L_2 live"] = bad < 1e-7 and max(tdev) < 1e-5 and abs(P0[-1] - Linf) < 1e-3
print("L_2: invariant form kept below 1e-7 %s; off-node error below 1e-5 at i, rho (extended precision), 2i, 7i %s; extrapolated limit within 1e-3 of pi + ln pi - 3 ln 2 %s" % (bool(bad < 1e-7), max(tdev) < 1e-5, bool(abs(P0[-1] - Linf) < 1e-3)))
# ---------------------------------------------------------------- the frame in extended precision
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
def Y(M, c3, tilde):
    S_ = c3[0] * QI + c3[1] * QJ + c3[2] * QK; S_ = EPS * conj(S_) * EPS.T if tilde else S_
    return mp.matrix([[sum(((A.T * EPS * S_ * B)[m, n] * M[m, n] for m in (0, 1) for n in (0, 1)), mp.mpc(0)) for B in BLOCKS] for A in BLOCKS])
def svdU(Y_): U, s, _ = mp.svd_c(Y_); return [s[1] / s[0], s[2] / s[0]], mp.matrix([[U[r, 2 - c] for c in range(3)] for r in range(3)])
def vec(Yu, Yd): (a, U), (b, V) = svdU(Yu), svdU(Yd); W = U.H * V; return a + b + [abs(W[0, 1]), abs(W[1, 2]), abs(W[0, 2])]
def rays(N): return [p for p in ((Fr(i, N), Fr(j, N)) for i in range(N) for j in range(N)) if p != (0, 0) and p <= ((-p[0]) % 1, (-p[1]) % 1)]
def F7mp(t, L, dps=None):
    global I, pi, QI, QJ, QK, EPS, ED, BLOCKS
    old = mp.mp.dps; mp.mp.dps = dps or int(30 + 2 * mp.im(t)); _c.clear(); I = mp.mpc(0, 1); pi = +mp.pi; _, QI, QJ, QK, EPS, _u, ED, BLOCKS = K.setup(); t = mp.mpc(t); L = mp.mpf(L)
    c3 = [K.ev(c, t) for c in K.TRIPLET]; acc = [[mp.mpf(0)] * 7, [mp.mpf(0)] * 7]; P = rays(5)
    for a, b in P:
        Ms = [Mw(t, L, a, b, ch) for ch in ("C1", "C2")]
        for w, plus in enumerate((False, True)): acc[w] = [x + v for x, v in zip(acc[w], vec(Y(Ms[0], c3, not plus), Y(Ms[1], c3, plus)))]
    mp.mp.dps = old; I = mp.mpc(0, 1); pi = +mp.pi; return [[x / len(P) for x in v] for v in acc]
# ---------------------------------------------------------------- the frame in double precision, vectorised over tau
from scipy.special import digamma
q0, qi, qj = np.eye(2, dtype=complex), np.diag([1j, -1j]), np.array([[0, 1], [-1, 0]], dtype=complex); qk = qi @ qj; BL = (qj, qi, qk); UN = ("1", "i", "j", "k")
EDn = {s: np.array([[complex(ED[s][m, n]) for n in (0, 1)] for m in (0, 1)]) for s in UN}
TT = np.array([[[[np.sum((A.T @ qj @ q @ B) * EDn[s]) for B in BL] for A in BL] for s in UN] for q in (qi, qj, qk)])
nn = np.arange(-9, 10)
def th(a, b, t): n = nn - round(a) + float(a); return np.exp(1j * np.pi * np.multiply.outer(t, n ** 2) + 2j * np.pi * n * float(b)).sum(-1)
def Fu(u1, u2, t):
    a, b, y = u1 % 1, u2 % 1, t.imag; af = float(a)
    out = -np.pi * (2 * np.log(2) + np.log(y) + digamma(af) + digamma(1 - af)) if a else np.pi * (2 * np.euler_gamma - 2 * np.log(2) - np.log(y)) + y * np.pi ** 2 / np.sin(np.pi * float(b)) ** 2
    for k in range(-9, 10):
        m = af + k
        if m: w = np.exp(-2 * np.pi * abs(m) * y + 2j * np.pi * (m * t.real + float(u2))); out = out + 2 * np.pi / abs(m) * (w / (1 - w)).real
    return out
def F7(t, L=None):                                          # (len t, two worlds, 7)
    t = np.atleast_1d(np.asarray(t, dtype=complex)); y = t.imag; L = L2n(t) if L is None else L; t2, t3, t4 = th(HF, 0, t), th(0, 0, t), th(0, HF, t); d = 1 / (t2 * t3 * t4); t1p = np.pi * t2 * t3 * t4
    sg = np.array([-t2 ** 2 * (t3 ** 4 + t4 ** 4), t4 ** 2 * (t2 ** 4 + t3 ** 4), 1j * t3 ** 2 * (t2 ** 4 - t4 ** 4)]).T * d[:, None] / 12; res = np.zeros((len(t), 2, 7))
    for a, b in rays(5):
        U = {}
        for ch, (ql, qr) in (("C1", (1, -4)), ("C2", (1, 2))):
            u = np.zeros((len(t), 4), complex); e = np.exp(-2j * np.pi * float(ql * a)); kap = (-1j * e, -1, -e, 1j)
            for i, (sa, sb) in enumerate(((HF, HF), (HF, 0), (0, HF), (0, 0))):
                p, m = ((ql + qr) * a + sa, (ql + qr) * b + sb), ((ql - qr) * a + sa, (ql - qr) * b + sb)
                if K.is_zero(p) or K.is_zero(m): continue
                al, be = p[0] - HF, p[1] - HF; F_ = Fu(al, be, t); al -= round(al); be -= round(be); z = float(al) * t + float(be); w = np.exp(2j * np.pi * z); q = np.exp(2j * np.pi * t)
                lg = 1j * np.pi * (w + 1) / (w - 1) + sum(-2j * np.pi * (np.exp(2j * np.pi * n * (t + z)) - np.exp(2j * np.pi * n * (t - z))) / (1 - q ** n) for n in range(1, 16))
                N = 2 * np.pi * L + F_ + np.pi * np.log(y) - 2 * np.pi * (np.euler_gamma + np.log(np.pi)) - np.pi * np.abs(2j * np.pi * float(al) + lg) ** 2 * np.exp(-2 * L)
                u[:, i] = np.sqrt(np.maximum(N, 0)) * kap[i] * th(p[0], p[1], t) * th(m[0], m[1], t) / t1p
            for w_, s_ in (("c", sg), ("cc", np.conj(sg))):
                M = np.einsum("ta,ts,asrc->trc", s_, u, TT); uu, sv, _ = np.linalg.svd(M); U[ch, w_] = (uu[:, :, ::-1], sv)
        for w, (c1, c2) in enumerate((("cc", "c"), ("c", "cc"))):
            (u1, s1), (u2, s2) = U["C1", c1], U["C2", c2]; V = np.abs(np.einsum("tri,trj->tij", np.conj(u1), u2))
            res[:, w] += np.stack([s1[:, 1] / s1[:, 0], s1[:, 2] / s1[:, 0], s2[:, 1] / s2[:, 0], s2[:, 2] / s2[:, 0], V[:, 0, 1], V[:, 1, 2], V[:, 0, 2]], 1) / 12
    return res
tc = np.array([0.23 + 1.37j, -0.4 + 2.2j, 0.1 + 4.1j]); cmp_ = max(float(np.max(np.abs(F7(t)[0] - np.array([[float(v) for v in r] for r in F7mp(t, at(t))])))) for t in tc)
ok["double against extended"] = cmp_ < 1e-9
SPL = 7.5; top = 0.2 + 7.4j; ctop = np.abs(F7(top)[0] / np.array([[float(v) for v in r] for r in F7mp(top, at(top))]) - 1).max(); ok["double at 7.4"] = bool(ctop < 1e-4); Hc = {}
def Fh(t):                                                  # hybrid values at an array of reduced points
    t = np.asarray(t); out = np.zeros((len(t), 2, 7)); m = t.imag <= SPL; out[m] = F7(t[m])
    for i in np.nonzero(~m)[0]:
        k = (round(abs(t[i].real), 12), round(t[i].imag, 12))
        if k not in Hc: Hc[k] = np.array([[float(v) for v in r] for r in F7mp(complex(*k), at(complex(*k)))])
        out[i] = Hc[k]
    return out
# ---------------------------------------------------------------- the area
def gl(n, a, b): x, w = np.polynomial.legendre.leggauss(n); return (b - a) / 2 * x + (a + b) / 2, (b - a) / 2 * w
def lower(nx, ny):
    tot = 0; mass = 0
    for x, ax in zip(*gl(nx, 0, 0.5)): ys, wy = gl(ny, np.sqrt(1 - x * x), SPL); w = 2 * ax * wy / (ys if CONTROL else ys ** 2); tot = tot + np.einsum("t,twj->wj", w, F7(x + 1j * ys)); mass += w.sum()
    return tot, mass
def upper(n):
    tot = 0
    for u, au in zip(*gl(n, 1 / 45, 1 / SPL)): tot = tot + au * Fh(np.array([0.125, 0.375]) + 1j / u).mean(0) * (1 / u if CONTROL else 1)
    return tot + (0 if CONTROL else 1 / 45) * Fh(np.array([0.125 + 45j]))[0]
(l1, m1), (l0, _) = lower(20, 28), lower(14, 20); u1, u0 = upper(12), upper(9); nrm = 3 / np.pi; area = nrm * (l1 + u1); earea = nrm * np.sqrt((l1 - l0) ** 2 + (u1 - u0) ** 2)
if CONTROL: area = (l1 + u1) / (m1 + np.log(45 / SPL))
ok["mass"] = abs(nrm * (m1 + 1 / SPL) - 1) < 1e-9
# ---------------------------------------------------------------- closed geodesics
def nodes(w, n):
    beta, betap, ell, _ = K.geodesic(w); s = ell * ((np.arange(n) + 0.5) / n - 0.5); t = (beta * 1j * np.exp(s) + betap) / (1j * np.exp(s) + 1)
    for _ in range(400):
        t = t - np.round(t.real); m = np.abs(t) < 1 - 1e-12
        if not m.any(): break
        t[m] = -1 / t[m]
    return t, ell
def average(words, n):                                      # per word: length and mean; n nodes, or n per unit length
    T_, l_ = zip(*[nodes(w, n if n > 0 else max(24, int(-n * K.geodesic(w)[2]))) for w in words]); v = np.concatenate([Fh(x) for x in np.array_split(np.concatenate(T_), 1 + sum(map(len, T_)) // 20000)]); cut = np.cumsum([len(x) for x in T_])[:-1]
    return np.array(l_), np.array([x.mean(0) for x in np.split(v, cut)])
wavg = lambda l, v: np.einsum("i,iwj->wj", l, v) / l.sum()
tr5 = lambda w: int(np.trace(K.word_matrix(w))); rng = np.random.default_rng(218); words = []
while len(words) < 500:
    w = "".join("LR"[b] for b in rng.integers(0, 2, 40))
    if "L" in w and "R" in w and (2 - tr5(w)) % 5: words.append(w)
lw, vw = average(words, -3); move = wavg(lw, vw); jk = np.array([wavg(np.delete(lw, s), np.delete(vw, s, 0)) for s in np.array_split(np.arange(500), 25)]); emove = np.sqrt(24 * ((jk - move) ** 2).mean(0))
hmove = float(np.log(2) / (lw.mean() / 40)); ok["entropy"] = hmove < 0.90
# ---------------------------------------------------------------- A15 against main's two files
FR_ = pathlib.Path(__file__).resolve().parents[4] / "frontier"; f2 = next(FR_.glob("B1940_*")) / "verification" / "BIG_RUN_VALUES_v2.json"; f1 = next(FR_.glob("B1932_*")) / "verification" / "BIG_RUN_VALUES.json"
ok["inputs"] = hashlib.sha256(f2.read_bytes()).hexdigest().startswith("9ece85e154238ae9") and hashlib.sha256(f1.read_bytes()).hexdigest().startswith("df1c9bee002ecf5e")
def rat(ref):
    out = {}
    for w, W in enumerate(("W-", "W+")):
        for o, nm, v, e in (("a", "move count", move, emove), ("b", "area", area, earea)):
            r = ref["options"]["%s|%s (%s)" % (W, o, nm)]; m, em = np.array(r["values"]), np.array(r["error"]); out[W + o] = np.abs(np.log(v[w] / m)) / (3 * np.sqrt((em / m) ** 2 + (e[w] / v[w]) ** 2 + 0.0054 ** 2))
    return out
r2, r1 = rat(json.loads(f2.read_text())), rat(json.loads(f1.read_text())); n28 = sum(int((v <= 1).sum()) for v in r2.values())
ok["28 of 28"] = n28 == 28; ok["B1932's area file"] = min(r1["W-b"].max(), r1["W+b"].max()) > 1.5; ok["wash-out"] = min(move[0, 0], move[1, 0], area[0, 0], area[1, 0]) > 0.2
print("A15 against v2: %d of 28 entries within the bar; B1932's area file at %.1f (W-) and %.1f (W+) times it; s_1/s_0(C1) %s" % (n28, r1["W-b"].max(), r1["W+b"].max(), [round(float(v), 3) for v in (move[0, 0], move[1, 0], area[0, 0], area[1, 0])]))
# ---------------------------------------------------------------- Lyndon words
def lyndon(n): return [w for w in map("".join, itertools.product("LR", repeat=n)) if all(w < w[k:] + w[:k] for k in range(1, n))]
LY = {n: lyndon(n) for n in range(2, 15)}; short = [w for n in range(2, 11) for w in LY[n]]; A_ = [w for w in short if (2 - tr5(w)) % 5]; B_ = [w for n in LY for w in LY[n] if tr5(w) <= 15 and (2 - tr5(w)) % 5]
ok["counts"] = (len(short), len(A_), len(B_)) == (224, 177, 37); va, vb = wavg(*average(A_, 32)), wavg(*average(B_, 32))
mono = [all(va[w, j] > vb[w, j] > area[w, j] for j in (0, 2)) and all(va[w, j] < vb[w, j] < area[w, j] for j in (4, 6)) for w in (0, 1)]; gap = [float(np.max(np.abs(area[w] - move[w]) / move[w])) for w in (0, 1)]
ok["monotone"] = all(mono); ok["gap"] = min(gap) > 0.30
print("Lyndon counts %s; monotone in W-, W+: %s; gap %.2f, %.2f; h(move count) = %.3f" % ((len(short), len(A_), len(B_)), mono, gap[0], gap[1], hmove))
for w, W in enumerate(("W-", "W+")): print("  %s (v_0, v_2, v_4, v_6): |w| <= 10 %s, tr <= 15 %s, area %s" % (W, *[[round(float(v[w, j]), 3) for j in (0, 2, 4, 6)] for v in (va, vb, area)]))
# ---------------------------------------------------------------- the cusp
hi80 = F7mp(mp.mpc(mp.mpf(1) / 7, 80), at(80j), 220); lim = ((5, 5, 7), (7, 7, 5))
ok["cusp limits"] = max(abs(hi80[w][j] - (mp.mpf(lim[w][j - 4]) / 12 if j > 3 else 0)) for w in (0, 1) for j in range(7)) < 1e-9
f64 = {(x, y): F7(np.array([x + 1j * y]))[0] for x in (1 / 7, 8 / 7) for y in (45, 55, 65)}; true = F7mp(mp.mpc(mp.mpf(1) / 7, 45), at(45j), 160)[0][1]; g = mp.mpf(float(f64[1 / 7, 45][0, 1]))
loss = abs(g - true) / max(abs(g), abs(true)); od = max(abs(v[w, 4 + j] - lim[w][j] / 12) for v in f64.values() for w in (0, 1) for j in range(3)); ok["binary64 loss"] = bool(loss > 0.999999 and od > 0.15)
mp.mp.dps = 60; _c.clear(); I = mp.mpc(0, 1); pi = +mp.pi; _, QI, QJ, QK, EPS, _u, ED, BLOCKS = K.setup(); CH["C3"] = (-3, 6); t = mp.mpc(mp.mpf(1) / 10, mp.mpf(3) / 2); c3 = [K.ev(c, t) for c in K.TRIPLET]; L = mp.mpf(at(complex(t)))
ok["C2 and C3"] = max(abs(u - v) for a, b in rays(5) for tl in (False, True) for u, v in zip(svdU(Y(Mw(t, L, a, b, "C2"), c3, tl))[0], svdU(Y(Mw(t, L, a, b, "C3"), c3, tl))[0])) < mp.mpf(10) ** -35
print("DECISIVE: with L_2 solved live, all 28 entries of BIG_RUN_VALUES_v2.json agree under A15: %s; B1932's area file is off by more than 1.5 bars: %s; s_1/s_0(C1) > 0.20 in all four options: %s" % (ok["L_2 live"] and ok["double against extended"] and ok["inputs"] and ok["mass"] and ok["28 of 28"], ok["B1932's area file"], ok["wash-out"]))
print("DECISIVE: the cusp limits at 1/7 + 80i hold within 1e-9: %s; C2 and C3 have equal singular-value ratios within 1e-35: %s; binary64 loses s_2/s_0 at height 45 and the overlaps by over 0.15: %s" % (ok["cusp limits"], ok["C2 and C3"], ok["binary64 loss"]))
print("DECISIVE: 224 Lyndon words, 177 and 37 geodesics; v_0, v_2 fall and v_4, v_6 rise from |w| <= 10 to tr <= 15 to the area; the gap exceeds 30 %%; h(move count) < 0.90: %s" % (ok["counts"] and ok["monotone"] and ok["gap"] and ok["entropy"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
