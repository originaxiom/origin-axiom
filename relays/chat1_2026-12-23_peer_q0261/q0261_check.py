#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0261 (fam3-v1-high-02; refiles Q0247, returned): the punctured rectangular torus at tau_c =
2 i sqrt(3), its uniformisation, the spin-1/2 Gramian K_L, the mirror wall and the four replacement choices. This seat's own
code and method; nothing of the producer's, its referee's or the banking seats' was read or run. Data-free.

    python3 relays/chat1_2026-12-23_peer_q0261/q0261_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0261/q0261_check.py --control    # each plant in turn; exits 1 if all are caught

METHOD (not the card's). y'' = -(wp/4 + c) y is carried by Taylor series from the puncture's Frobenius basis f1 = z^(1/2)(1 +
...), f2 = f1 ln z + ... The hyperbolic metric is exp(-phi) = |sum conj(f_i) H_ij f_j| with H = [[C, -1/2], [-1/2, 0]], the only form the
puncture allows; C is fixed by invariance under one period and tested on the other. So no developing map is formed. The
collar is L_2 = pi - C. The area is the integral outside a small disc plus 2 pi plus the disc's boundary term, by
Gauss-Bonnet. K_L is integrated in polar coordinates with r = R exp(-s).

THE CONDITION, written before the first run at tau_c. The card holds where this seat checks it iff all of these hold:
  D1. c_star, the root of Im tr(T_A T_B) = 0, rounds to 690675117568e-12; |tr P_0 + 2| and the Markoff residual < 1e-25; H is
      invariant under both periods to 1e-20; at tau_eps = 1/400 + 2 i sqrt(3) the root of Im tr T_A = Im tr T_B = 0 near it is
      within 5e-6; every trace is above 2 in modulus. Among the roots on [-1, 2] exactly one uniformises: H invariant and
      exp(-phi) of one sign on the torus (a real holonomy alone also allows structures whose metric blows up on curves).
  D2. L_2 rounds to 23137988e-7; the area is 2 pi to 1e-10.
  D3. K_L is real and symmetric under j = 1 <-> 2 to 1e-12; cond(K_L) rounds to 209235291e-8, ||[K_L, J_3^(+1)]||_F to
      96837555e-8.
  D4. |B(0)|, |B_even| and |B(+1) + B(-1)| are < 1e-12; det(i[H_1, H_2]) at s = 0 and on the even sum, over (|H_1| |H_2|)^3,
      is < 1e-12, and there H_1 and H_2 are real to 1e-12 of their size (the reason: a real antisymmetric 3 x 3 matrix has
      determinant 0); B(+1) rounds to 20383938e-11; B^2 = det(i[H_1, H_2])^2 / (4 disc disc) to 1e-6 relative.
  D5. s_3/s_1 of W_1, W_2, W_3 round to 222523, 686593, 713394 e-9; the relative gap of the last two to 390349e-7.
  D6. Over the 72 frame quintuples the ratio vector and B drift by < 1e-12.
  D7. The four toggles R1 to R4 each move (r, |B|) by more than 1e-4 (R3 read both with and without moving K_R's points).
  Reported, not judged: the l2 form of the shift from the flat baseline.
D1 to D7 are the lines of this seat's Q0247 script and hold there. NEW FOR Q0261, the lines the refile corrects, written before the first run:
  D8. The largest componentwise relative shift from the flat baseline starts with 0.42924, over the curved value it starts with 0.30032 or rounds to
      0.30033, and it is attained on s_3/s_1(W_2).
  D9. The printed series solve y'' + (wp/4 + c) y = 0: with y_1 = z^(1/2)(1 - (c/4) z^2) and y_2 = y_1 ln z + (c/4) z^(5/2), the residual over z^(1/2) at
      z = 1e-6 is below 1e-10 (it is 4 a + c, and 4 b + 4 a, plus terms in z^2). Known by hand beforehand.
  D10. The digits printed for c_star (18 decimals, then dots) and B(+1) (12 decimals, then dots). This seat's Q0247 note gave c_star = 0.690675117568020739...
      and B(+1) = 0.000203839383.... The card prints ...738 and ...384 again (compared by a script). D10 holds iff the card's digits are right, cut or
      rounded. B with three quadratures that agree to 1e-13. EXPECTED: D10 fails, both by one unit in the last place.
READINGS. The psi sum runs over n = -10..10 as written; the card's "net unconditional reduction" is its own bookkeeping and
is not judged beyond D7. The interval on which the card calls its root unique is not used; [-1, 2] is this seat's.
BEFORE THE RUN. The code was debugged at tau = 3i only; D1's test of the roots and D4's scaling were settled there, since two
roots with invariant H and a determinant of large raw size appeared. Reported: the raw determinants at tau_c. This seat has read the card (decimals masked) and Q0220's history
lines; the rounding locks above are the card's. Not blind to the mass ratios (W-L1); nothing here uses them.
"""
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 40
PLANT = None
ORDER = 72


def say(*a):
    print("DECISIVE:", *a, flush=True)


class Torus:
    def __init__(s, tau):
        s.tau, s.memo = mp.mpc(tau), {}
        q = mp.expjpi(2 * s.tau)
        s.q = q
        s.g2 = 4 * mp.pi ** 4 / 3 * (1 + 240 * sum(n ** 3 * q ** n / (1 - q ** n) for n in range(1, 60)))
        s.g3 = 8 * mp.pi ** 6 / 27 * (1 - 504 * sum(n ** 5 * q ** n / (1 - q ** n) for n in range(1, 60)))

    def wp(s, z):
        w = mp.expjpi(2 * z)
        a = b = mp.mpc(0)
        for m in range(-40, 41):
            x = s.q ** m * w
            if abs(x) > mp.mpf(10) ** 60 or abs(x) < mp.mpf(10) ** -60:
                continue
            a += x / (1 - x) ** 2
            b += x * (1 + x) / (1 - x) ** 3
        k = 2j * mp.pi
        return k ** 2 * (a + mp.mpf(1) / 12 - 2 * sum(s.q ** n / (1 - s.q ** n) ** 2 for n in range(1, 60))), k ** 3 * b

    def wp_series(s, z):
        key = (mp.nstr(z, 45))
        if key not in s.memo:
            s.memo[key] = s._series(z)
        return s.memo[key]

    def _series(s, z):
        p0, p1 = s.wp(z)
        p = [p0, p1]
        for n in range(ORDER):
            p.append((6 * sum(p[i] * p[n - i] for i in range(n + 1)) - (s.g2 / 2 if n == 0 else 0)) / ((n + 2) * (n + 1)))
        return p

    def step(s, z, c):
        """Taylor coefficients at z of the two solutions with values (1, 0) and (0, 1) there"""
        p = s.wp_series(z)
        out = []
        for y in ([mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]):
            y = list(y)
            for n in range(ORDER):
                y.append(-(sum(p[i] * y[n - i] for i in range(n + 1)) / 4 + c * y[n]) / ((n + 2) * (n + 1)))
            out.append(y)
        return out

    def carry(s, a, b, c, h=mp.mpf("0.125")):
        """the matrix taking (y, y') at a to (y, y') at b along the segment"""
        M, n = mp.eye(2), int(mp.ceil(abs(b - a) / h))
        d = (b - a) / n
        for k in range(n):
            S = s.step(a + k * d, c)
            ev = lambda y, e: mp.polyval(y[::-1], e)
            de = lambda y, e: mp.polyval([j * y[j] for j in range(len(y) - 1, 0, -1)], e)
            M = mp.matrix([[ev(S[0], d), ev(S[1], d)], [de(S[0], d), de(S[1], d)]]) * M
        return M

    def frobenius(s, c, N=80):
        """series a_n, b_n: f1 = z^(1/2) sum a_n z^(2n), f2 = f1 ln z + z^(1/2) sum b_n z^(2n)"""
        cc = [None, None, s.g2 / 20, s.g3 / 28]                              # wp = z^-2 + sum_{k>=2} cc_k z^(2k-2)
        for k in range(4, N + 2):
            cc.append(mp.mpf(3) / ((2 * k + 1) * (k - 3)) * sum(cc[m] * cc[k - m] for m in range(2, k - 1)))
        v = [c] + [cc[k] / 4 for k in range(2, N + 2)]                       # wp/4 + c - 1/(4 z^2) = sum v_i z^(2i)
        a, b = [mp.mpc(1)], [mp.mpc(0)]
        for n in range(1, N):
            a.append(-sum(v[i] * a[n - 1 - i] for i in range(n)) / (2 * n) ** 2)
            b.append((-sum(v[i] * b[n - 1 - i] for i in range(n)) - 4 * n * a[n]) / (2 * n) ** 2)
        return a, b

    def frob_at(s, ab, z):
        a, b = ab
        r = mp.sqrt(z)
        A = sum(x * z ** (2 * n) for n, x in enumerate(a))
        dA = sum((2 * n + mp.mpf(1) / 2) * x * z ** (2 * n - 1) for n, x in enumerate(a))
        B = sum(x * z ** (2 * n) for n, x in enumerate(b))
        dB = sum((2 * n + mp.mpf(1) / 2) * x * z ** (2 * n - 1) for n, x in enumerate(b))
        L = mp.log(z)
        return mp.matrix([[r * A, r * (A * L + B)], [r * dA, r * (dA * L + A / z + dB)]])


def traces(T, c):
    z0 = (1 + T.tau) / 2
    return T.carry(z0, z0 + 1, c), T.carry(z0, z0 + T.tau, c)


tr = lambda M: M[0, 0] + M[1, 1]


def form(T, c):
    """C from the period 1 in the Frobenius basis; the largest failure of invariance over both periods"""
    ab = T.frobenius(c)
    zs, z0 = (1 + mp.mpc(0, 1)) / 5, (1 + T.tau) / 2
    F0 = T.carry(zs, z0, c) * T.frob_at(ab, zs)                              # columns f1, f2 at z0
    A, B = traces(T, c)
    MA, MB = F0 ** -1 * A * F0, F0 ** -1 * B * F0
    H0, H1 = mp.matrix([[0, -0.5], [-0.5, 0]]), mp.matrix([[1, 0], [0, 0]])
    d = lambda M, H: M.conjugate() * H * M.T - H                             # f -> f M on rows, so H -> conj(M) H M^T
    X, Y = d(MA, H1), d(MA, H0)
    C = -sum(mp.conj(u) * v for u, v in zip(X, Y)) / sum(abs(u) ** 2 for u in X)
    H = H0 + mp.re(C) * H1
    return ab, mp.re(C), max(abs(x) for M in (MA, MB) for x in d(M, H)) + abs(mp.im(C)), F0


def root(T, lo, hi):
    f = lambda c: mp.im(tr(traces(T, c)[0] * traces(T, c)[1]))
    a, b = mp.mpf(lo), mp.mpf(hi)
    return mp.findroot(f, (a, b), solver="anderson", tol=mp.mpf(10) ** -50, verify=False)


class Metric:
    """exp(-phi) in the closed quarter 0 <= x <= 1/2, 0 <= y <= Im tau / 2, by local series in double precision"""

    def __init__(s, T, c, ab, C, F0):
        s.C, s.T, s.signed = float(C), T, False
        s.a, s.b = [np.array([complex(x) for x in v]) for v in ab]
        s.top = float(T.tau.imag) / 2
        zs = (1 + mp.mpc(0, 1)) / 5
        s.cen = [mp.mpc("0.42", "0.15")] + [mp.mpc("0.25", mp.mpf("0.45") + mp.mpf("0.3") * k) for k in range(int(s.top / 0.3) + 1)]
        base, at, s.loc = T.frob_at(ab, zs), zs, []
        for z in s.cen:
            base = T.carry(at, z, c) * base
            at = z
            S = T.step(z, c)
            f = [[sum(S[i][n] * base[i, j] for i in (0, 1)) for n in range(ORDER)] for j in (0, 1)]
            s.loc.append([np.array([complex(x) for x in g]) for g in f])

    def expm(s, z):
        z = np.abs(z.real) + 1j * np.abs(z.imag)
        out = np.empty(z.shape)
        near = np.abs(z) <= 0.5
        w = z[near]
        if w.size:
            A, B = np.polynomial.polynomial.polyval(w * w, s.a), np.polynomial.polynomial.polyval(w * w, s.b)
            out[near] = np.abs(w) * (s.C * np.abs(A) ** 2 - np.real(np.conj(A) * (A * np.log(w) + B)))
        k = np.where(z.imag < 0.3, 0, 1 + np.floor((z.imag - 0.3) / 0.3).astype(int))
        k = np.minimum(k, len(s.cen) - 1)
        for i in range(len(s.cen)):
            m = (~near) & (k == i)
            if m.any():
                e = z[m] - complex(s.cen[i])
                f1, f2 = (np.polynomial.polynomial.polyval(e, g) for g in s.loc[i])
                out[m] = s.C * np.abs(f1) ** 2 - np.real(np.conj(f1) * f2)
        return out if s.signed else np.abs(out)


def one_sign(M):
    x, y = np.meshgrid(np.linspace(0, .5, 41), np.linspace(0, M.top, 141))
    z = (x + 1j * y).ravel()[1:]
    M.signed = True
    v = M.expm(z)
    M.signed = False
    return bool((v > 0).all() or (v < 0).all())


def polar(M, smax, nth=48, ns=28):
    """nodes in the quarter: z, weight r dr dtheta, with r = R(theta) exp(-s), s in [0, smax]"""
    xg, wg = np.polynomial.legendre.leggauss(nth)
    xs, ws = np.polynomial.legendre.leggauss(ns)
    tc, Z, Wt, Rth, Wth = np.arctan2(M.top, 0.5), [], [], [], []
    cuts = [c for c in (0, .3, .7, 1.2, 2, 3, 5, 8, 13, 21, 45) if c < smax] + [smax]
    for a, b in ((0, tc / 2), (tc / 2, tc), (tc, (tc + np.pi / 2) / 2), ((tc + np.pi / 2) / 2, np.pi / 2)):
        th, wt = (b - a) / 2 * xg + (a + b) / 2, (b - a) / 2 * wg
        R = np.where(th <= tc, 0.5 / np.cos(th), M.top / np.sin(th))
        for lo, hi in zip(cuts[:-1], cuts[1:]):
            sv, sw = (hi - lo) / 2 * xs + (lo + hi) / 2, (hi - lo) / 2 * ws
            r = R[:, None] * np.exp(-sv)[None, :]
            Z.append((r * np.exp(1j * th)[:, None]).ravel())
            Wt.append((wt[:, None] * sw[None, :] * r * r).ravel())
        Rth.append((th, R))
        Wth.append(wt)
    return np.concatenate(Z), np.concatenate(Wt), Rth, Wth


def psi(z, tau):
    n = np.arange(-10, 11)[:, None]
    z = np.atleast_1d(np.asarray(z, complex))[None, :]
    return np.array([np.sum(np.exp(3j * np.pi * tau * (n + j / 3) ** 2 + 2j * np.pi * (3 * n + j) * z), 0) for j in range(3)])


def szego(z, p, tau):
    n = np.arange(22)
    J = lambda u: np.sum(2 * (-1.0) ** n * np.exp(1j * np.pi * tau * (n + .5) ** 2) * np.sin((2 * n + 1) * np.pi * u))
    d = np.sum(2 * (-1.0) ** n * np.exp(1j * np.pi * tau * (n + .5) ** 2) * (2 * n + 1) * np.pi)
    return d * J(z + p) / (2 * np.pi * J(z) * J(p))


PCYC = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], complex)


def pencils(M, s, tau, tau_metric=None, twist=1, shift=0, shift_metric=True):
    k = np.arange(3)
    z = (s * k + (k + 1) * tau) / 6 + shift
    zm = (s * k + (k + 1) * (tau if tau_metric is None else tau_metric)) / 6 + (shift if shift_metric else 0)
    if s:
        p, J3 = (s + tau) / 6, np.diag(np.exp(2j * np.pi * s * twist * k / 3)) @ PCYC
        u = (-z - s / 12, z + .5, z + s / 6)
    else:
        p, J3 = (1 + tau) / 2, PCYC
        u = (-z, z + .5, z)
    P = psi(z, tau)
    D = [np.diag([szego(x, p, tau) for x in v]) for v in u]
    tauc = complex(M.T.tau)
    red = zm - np.round(zm.imag / tauc.imag) * tauc                          # into the centred rectangle
    KR = np.diag(M.expm(red - np.round(red.real))).astype(complex)
    return [P @ D[0], J3 @ P @ D[1], J3 @ P @ D[2]], KR, J3


def isq(K):
    w, U = np.linalg.eigh((K + K.conj().T) / 2)
    return U @ np.diag(w ** -0.5) @ U.conj().T


def reading(A, KL, KR):
    """the ratio vector and the Bargmann invariant; KL a pair for the slots (a, b), KR a triple"""
    W = [isq(KL[0]) @ A[0] @ isq(KR[0]), isq(KL[0]) @ A[1] @ isq(KR[1]), isq(KL[1]) @ A[2] @ isq(KR[2])]
    r = []
    for w in W:
        sv = np.linalg.svd(w, compute_uv=False)
        r += [sv[1] / sv[0], sv[2] / sv[0]]
    H = [w @ w.conj().T for w in W[:2]]
    return np.array(r), bargmann(H), H


def bargmann(H):
    U = [np.linalg.eigh(h)[1] for h in H]
    V = U[0].conj().T @ U[1]
    return float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))


def commdet(H):
    return float(np.real(np.linalg.det(1j * (H[0] @ H[1] - H[1] @ H[0]))))


def disc(H):
    e = np.linalg.eigvalsh(H)
    return ((e[0] - e[1]) * (e[1] - e[2]) * (e[2] - e[0])) ** 2


def frames(t, slot):
    s = 97 * t + 31 * slot + 7
    return np.array([[(1 if r == c else 0) + ((((s * (3 * r + c + 2) + 5) % 19) - 9) + 1j * (((s * (5 * r + 2 * c + 3) + 11) % 17) - 8)) / 40
                      for c in range(3)] for r in range(3)])


LOCK = {"c": 690675117568, "L2": 23137988, "B": 20383938, "cond": 209235291, "comm": 96837555, "s3": [222523, 686593, 713394], "gap": 390349}


MEMO = {}


def run(tau, bracket, lock, plant=None):
    res, rep = {}, {}
    if "T" not in MEMO:
        MEMO["T"] = Torus(tau)
        MEMO["c"] = root(MEMO["T"], *bracket)
    T, c = MEMO["T"], MEMO["c"]
    if plant == "c":
        c += mp.mpf(10) ** -8
    A, B = traces(T, c)
    x, y, z = tr(A), tr(B), tr(A * B)
    P0 = tr(A * B * A ** -1 * B ** -1)
    mark = abs(mp.re(x) ** 2 + mp.re(y) ** 2 + mp.re(z) ** 2 - mp.re(x) * mp.re(y) * mp.re(z))
    if plant == "c":
        return {"D1": form(T, c)[2] < 1e-20}, rep
    if "form" not in MEMO:
        MEMO["form"] = form(T, c)
    ab, C, inv, F0 = MEMO["form"]
    if plant:
        return rest(T, c, ab, C, F0, lock, plant, res, rep)
    Te = Torus(T.tau + mp.mpf(1) / 400)

    def two(u, v):
        X, Y = traces(Te, mp.mpc(u, v))
        return [mp.im(tr(X)), mp.im(tr(Y))]
    e = mp.findroot(two, (c, mp.mpf(0)), tol=mp.mpf(10) ** -40, verify=False)
    dc = abs(mp.mpc(e[0], e[1]) - c)
    # the roots on [-1, 2]
    grid = [mp.mpf(-1) + mp.mpf(3) * k / 60 for k in range(61)]
    with mp.workdps(20):
        vals = [mp.im(tr(traces(T, g)[0] * traces(T, g)[1])) for g in grid]
    roots = [root(T, grid[k], grid[k + 1]) for k in range(60) if vals[k] * vals[k + 1] < 0]
    forms = [(r,) + form(T, r) for r in roots]
    real = [f for f in forms if f[3] < mp.mpf(10) ** -15]
    fuchs = [f for f in real if one_sign(Metric(T, f[0], f[1], f[2], f[4]))]
    rep["D1"] = "tr P_0 + 2: %s; Markoff residual %s; H invariant to %s; the root at tau_eps is %s away; roots on [-1, 2]: %d, with invariant H: %d, uniformising: %d" % (
        mp.nstr(abs(P0 + 2), 2), mp.nstr(mark, 2), mp.nstr(inv, 2), mp.nstr(dc, 3), len(roots), len(real), len(fuchs))
    res["D1"] = (not lock or int(mp.nint(c * 10 ** 12)) == lock["c"]) and abs(P0 + 2) < 1e-25 and mark < 1e-25 and inv < 1e-20 and dc < 5e-6 \
        and len(fuchs) == 1 and min(abs(x), abs(y), abs(z)) > 2
    return rest(T, c, ab, C, F0, lock, plant, res, rep)


def printed_series(T, c, k=4):
    """D9: the residuals of the two printed series, over z^(1/2)"""
    z = mp.mpf(10) ** -6
    a, b = -c / k, c / k
    y1 = lambda x: mp.sqrt(x) * (1 + a * x ** 2)
    d1 = -mp.mpf(1) / 4 * z ** mp.mpf(-1.5) + a * mp.mpf(15) / 4 * mp.sqrt(z)
    d2 = d1 * mp.log(z) + 2 * (mp.mpf(1) / 2 / mp.sqrt(z) + a * mp.mpf(5) / 2 * z ** mp.mpf(1.5)) / z - y1(z) / z ** 2 + b * mp.mpf(15) / 4 * mp.sqrt(z)
    w = T.wp(z)[0] / 4 + c
    r1, r2 = (d1 + w * y1(z)) / mp.sqrt(z), (d2 + w * (y1(z) * mp.log(z) + b * z ** mp.mpf(2.5))) / mp.sqrt(z)
    return bool(max(abs(r1), abs(r2)) < 1e-10), "residuals over z^(1/2): %s, %s" % (mp.nstr(abs(r1), 2), mp.nstr(abs(r2), 2))


def rest(T, c, ab, C, F0, lock, plant, res, rep):
    if "M" not in MEMO:
        MEMO["M"] = Metric(T, c, ab, C, F0)
    M = MEMO["M"]
    L2 = mp.pi - C
    # the area: outside r = R exp(-s0), plus 2 pi plus the boundary term of the inside
    s0 = 3.0
    Z, Wt, Rth, Wth = polar(M, s0)
    out = 4 * np.sum(Wt * M.expm(Z) ** -2)
    bd = 0.0
    for (th, R), w in zip(Rth, Wth):
        # inside the curve r = R exp(-s0): flux of grad phi; the curve is scaled from the rectangle, so use the rectangle's normal
        e0 = np.exp(-s0)
        zz, h = R * e0 * np.exp(1j * th), 1e-4
        gx = (np.log(M.expm(zz - 2 * h)) - 8 * np.log(M.expm(zz - h)) + 8 * np.log(M.expm(zz + h)) - np.log(M.expm(zz + 2 * h))) / (12 * h)
        gy = (np.log(M.expm(zz - 2j * h)) - 8 * np.log(M.expm(zz - 1j * h)) + 8 * np.log(M.expm(zz + 1j * h)) - np.log(M.expm(zz + 2j * h))) / (12 * h)
        tc = np.arctan2(M.top, 0.5)
        side = th <= tc                                                     # x = 1/2 side: normal x, dl = dy = R0 / cos^2; top: normal y
        dl = np.where(side, 0.5 / np.cos(th) ** 2, M.top / np.sin(th) ** 2) * e0
        bd += 4 * np.sum(w * dl * np.where(side, -gx, -gy))
    area = out + 2 * np.pi + bd
    rep["D2"] = "area - 2 pi: %.1e" % (area - 2 * np.pi)
    res["D2"] = (not lock or int(mp.nint(L2 * 10 ** 7)) == lock["L2"]) and abs(area - 2 * np.pi) < 1e-10
    # K_L
    Z, Wt, _, _ = polar(M, 45.0)
    t = complex(T.tau)
    ew = Wt / M.expm(Z) * np.exp(-6 * np.pi * Z.imag ** 2 / t.imag)
    KL = np.zeros((3, 3), complex)
    for zz in (Z, -Z, np.conj(Z), -np.conj(Z)):
        p = psi(zz, t)
        KL += (np.conj(p) * ew) @ p.T
    if plant == "KL":
        KL[1, 1] *= 1 + 1e-6
    im, sy = np.abs(KL.imag).max(), max(abs(KL[0, 1] - KL[0, 2]), abs(KL[1, 1] - KL[2, 2]))
    A1, KR1, J1 = pencils(M, 1, t)
    cond, comm = np.linalg.cond(KL), np.linalg.norm(KL @ J1 - J1 @ KL)
    rep["D3"] = "|Im K_L| %.0e, asymmetry %.0e" % (im, sy)
    res["D3"] = im < 1e-12 and sy < 1e-12 and (not lock or (round(cond * 1e8) == lock["cond"] and round(comm * 1e8) == lock["comm"]))
    Am, KRm, _ = pencils(M, -1, t)
    A0, KR0, _ = pencils(M, 0, t)
    rd = lambda A, KR: reading(A, (KL, KL), (KR, KR, KR))
    r1, B1, H1 = rd(A1, KR1)
    rm, Bm, Hm = rd(Am, KRm)
    r0, B0, H0 = rd(A0, KR0)
    if plant == "mirror":
        Bm = B1
    He = [(a + b) / 2 for a, b in zip(H1, Hm)]
    Be = bargmann(He)
    sz = lambda H: (np.linalg.norm(H[0]) * np.linalg.norm(H[1])) ** 3
    imh = max(np.abs(h.imag).max() / np.abs(h).max() for h in H0 + He)
    dt = [abs(commdet(H)) / sz(H) for H in (H0, He)]
    rep["raw det"] = (commdet(H0), commdet(He), commdet(H1))
    idy = abs(B1 ** 2 * 4 * disc(H1[0]) * disc(H1[1]) / commdet(H1) ** 2 - 1)
    rep["D4"] = "B(0) %.0e, B_even %.0e, B(+1) + B(-1) %.0e, scaled det at 0 %.0e, on the even sum %.0e; |Im H| there %.0e; the identity %.0e" % (
        abs(B0), abs(Be), abs(B1 + Bm), dt[0], dt[1], imh, idy)
    res["D4"] = max(abs(B0), abs(Be), abs(B1 + Bm), dt[0], dt[1], imh) < 1e-12 and idy < 1e-6 and \
        (not lock or round(B1 * 1e11) == lock["B"])
    s3 = [r1[1], r1[3], r1[5]]
    gap = abs(s3[2] - s3[1]) / s3[1]
    res["D5"] = not lock or ([round(v * 1e9) for v in s3] == lock["s3"] and round(gap * 1e7) == lock["gap"])
    rep["D5"] = "the three least ratios and their gap against the card's roundings"
    drift = 0.0
    for q in range(1, 73):
        G = [frames(q, j) for j in range(5)]
        KLs = tuple(g @ KL @ g.conj().T for g in G[:2])
        KRs = tuple(g @ KR1 @ g.conj().T for g in G[2:])
        X = [G[0] @ A1[0] @ G[2].conj().T, G[0] @ A1[1] @ G[3].conj().T, G[1] @ A1[2] @ G[4].conj().T]
        if plant == "frames":
            X[1] = G[1] @ A1[1] @ G[3].conj().T
        rr, bb, _ = reading(X, KLs, KRs)
        drift = max(drift, np.abs(rr - r1).max(), abs(bb - B1))
    rep["D6"] = "largest drift %.0e" % drift
    res["D6"] = drift < 1e-12
    v0 = np.append(r1, abs(B1))
    mv = {}
    for name, a, kr in (("R1", pencils(M, 1, 2j)[0], KR1), ("R2",) + pencils(M, 1, t, twist=0)[:2], ("R3",) + pencils(M, 1, t, shift=t / 12)[:2],
                        ("R3, K_R kept", pencils(M, 1, t, shift=t / 12)[0], KR1), ("R4", A0, KR0)):
        rr, bb, _ = rd(a, kr)
        mv[name] = np.abs(np.append(rr, abs(bb)) - v0).max()
    rep["D7"] = "every toggle moves the reading by more than 1e-4: " + ", ".join("%s %s" % (k, v > 1e-4) for k, v in mv.items())
    res["D7"] = all(v > 1e-4 for v in mv.values())
    flat = np.trace(KL).real / 3 * np.eye(3)
    rf = reading(A1, (flat, flat), (np.eye(3),) * 3)[0]
    rep["shift"] = (float(np.max(np.abs(r1 - rf) / rf)), float(np.linalg.norm(r1 - rf) / np.linalg.norm(rf)), float(np.max(np.abs(r1 - rf) / r1)))
    own = (np.array([686592.5, 686593.5]) * 1e-9 / rf[3] - 1) if lock else (0, 0)
    rep["D8"] = "largest shift %.7f, over the curved value %.7f; from the card's own rounding of s_3/s_1(W_2) it lies in [%.6f, %.6f]" % (
        rep["shift"][0], rep["shift"][2], own[0], own[1])
    res["D8"] = int(rep["shift"][0] * 1e5) == 42924 and (int(rep["shift"][2] * 1e5) == 30032 or round(rep["shift"][2] * 1e5) == 30033) and \
        int(np.argmax(np.abs(r1 - rf) / rf)) == 3
    if lock and not plant:
        res["D9"], rep["D9"] = printed_series(T, c)
        bs = []
        for nth, ns in ((48, 28), (64, 36), (96, 54)):
            Z, Wt, _, _ = polar(M, 45.0, nth, ns)
            ew = Wt / M.expm(Z) * np.exp(-6 * np.pi * Z.imag ** 2 / t.imag)
            K2 = sum((np.conj(p) * ew) @ p.T for p in (psi(z, t) for z in (Z, -Z, np.conj(Z), -np.conj(Z)))).real
            bs.append(reading(A1, (K2, K2), (KR1, KR1, KR1))[1])
        okc = "0.690675117568020738" in (mp.nstr(mp.floor(c * 10 ** 18) / 10 ** 18, 18), mp.nstr(mp.nint(c * 10 ** 18) / 10 ** 18, 18))
        okb = 203839384 in (int(bs[-1] * 1e12), round(bs[-1] * 1e12))
        res["D10"] = okc and okb and max(bs) - min(bs) < 1e-13
        rep["D10"] = "c_star = %s, printed 0.690675117568020738...: %s; B(+1) = %s, printed 0.000203839384...: %s" % (mp.nstr(c, 24), okc, ["%.16f" % b for b in bs], okb)
    rep["raw"] = dict(c=mp.nstr(c, 16), L2=mp.nstr(L2, 10), cond=cond, comm=comm, B=B1, s3=s3, gap=gap)
    return res, rep


def main():
    tau, br = 2j * mp.sqrt(3), ("0.5", "0.9")
    if "--control" in sys.argv:
        want = {"c": "D1", "KL": "D3", "mirror": "D4", "frames": "D6"}
        caught = {p: not run(tau, br, LOCK, p)[0][d] for p, d in want.items()}
        caught["the coefficients printed on Q0247"] = not printed_series(MEMO["T"], MEMO["c"], k=-8)[0]
        print("CONTROL: each planted fault fails its line: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res, rep = run(tau, br, LOCK)
    for d in ("D1", "D2", "D3", "D4", "D5", "D6", "D7"):
        say("%s holds: %s | %s" % (d, bool(res[d]), rep[d] if d not in ("D1", "D2", "D3", "D4", "D6") else "see the report line"))
        print("  report %s: %s" % (d, rep[d]))
    print("  report: largest componentwise relative shift from the flat baseline %.10f; relative l2 shift %.10f; over the curved value %.10f" % rep["shift"])
    print("  report: raw det(i[H_1, H_2]) at s = 0, on the even sum, at s = +1: %.1e, %.1e, %.1e" % rep["raw det"])
    print("  report D8: " + rep["D8"])
    for d in ("D8", "D9", "D10"):
        if d != "D8":
            print("  report %s: %s" % (d, rep[d]))
        say("%s holds: %s" % (d, bool(res[d])))
    say("VERDICT: D1 to D9 hold: %s; D10, the last printed digits of c_star and B(+1), holds: %s" % (all(res["D%d" % k] for k in range(1, 10)), bool(res["D10"])))


if __name__ == "__main__":
    main()
