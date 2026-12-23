#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0262 (fam3-v1-high-02; refiles Q0248, returned by main): the 7-vector of frame C, its eight
replacement choices, the special points and the deep cusp. This seat's own code; nothing of the producer's, its referee's or
the banking seats' was read or run. Data-free. It prints True or False and rational numbers from the card, no frame value.

    python3 relays/chat1_2026-12-23_peer_q0262/q0262_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0262/q0262_check.py --control    # each plant in turn; exits 1 if all are caught

METHOD (not the card's). The end: y'' = -(wp/4 + c) y (c is a quarter of the card's c_acc) carried by Taylor series from the
puncture's Frobenius basis; the metric is the invariant form [[C, -1/2], [-1/2, 0]] and L_2 = pi - C; no developing map, no
table; c is found from Im tr = 0 on both periods and their product, by Newton from (pi^2/12) (E_2(tau) - 3/(pi Im tau)). The channel norms:
the regularised integral of |f_s|^2 over the torus by a sum over cylinders, so N_s = 2 pi L_2 + c_s - pi |a_0|^2 e^(-2 L_2), checked
against an Ewald sum. The coupling: Y = u s^T + s u^T - (s.u) 1 + u_1 [s]. The Serre triplets in closed form.

THE CONDITION, written before the first run at any of the card's points. The card holds where this seat checks it iff:
  K0. My coupling and residues agree with the card's own (its quaternion contraction and its four J J / J_1' residues) up to one
      constant per point, to 1e-25; the cylinder norm agrees with the Ewald sum to 1e-20; the closed c^(1) and c^(2) agree
      with (q d/dq - (k/12) E_2) taken numerically to 1e-12.
  K1. With L_2 live at each of tau_A = 1/5 + 7i/5, tau_A + 1 and -1/tau_A, the 7-vector v of the baseline and of each of the
      countermodels C02 to C08 agrees at the three points to 1e-10. At every point H is invariant to 1e-20 and tr P_0 = -2.
  K2. Each of C01 to C08 moves v at tau_A (C01: the mean over {1/5 + 7i/5, 1/3 + 11i/4}) by more than 1e-3 in the largest
      component; the shifts of C03 and C07 have floor(1000 shift) = 94 and 134.
  K3. At tau = i, exp(i pi/3), (1 + i sqrt 5)/2 the averaged s_2/s_0 of C_1 and of C_2 exceeds 3/100, on W_- and W_+.
  K4. At Re tau = 13/100, Im tau in {60, 80, 100}: all four ratios fall strictly on every one of the 12 rays; the least slopes over
      the rays between 80 and 100 are within 2e-3 of (1/10, 1/2) on C_1 and (1/5, 11/20) on C_2; not all rays have the same
      slopes. The same at Re tau = 2/11.
  K5. The exponents as exact numbers: with N_s replaced by fixed positive constants (N_s is a positive quantity of polynomial
      size, so it cannot change an exponent unless a leading term cancels), every slope between 80 and 100 is a rational
      with denominator dividing 200 to 1e-8, and the four minima equal the card's fractions; the same for a second choice
      of constants.
  K6. At Im tau = 100, |V| on every ray is a {0, 1} permutation matrix to 1e-11, |V_22| < 1e-11, and the averages of (|V_01|, |V_12|,
      |V_02|) are (5/12, 5/12, 7/12) on W_- and (7/12, 7/12, 5/12) on W_+ to 1e-11.
  K7. The cusp value of the end: |L_2(iy) - (pi + ln pi - 3 ln 2)| y falls or stays bounded over y = 2, 4, 8 (live), so L_2 tends to
      the card's limit at least as fast as 1/y.
  Not computed: q is transcendental at tau = i y with y > 0 algebraic. Proof: q = exp(-2 pi y) = (-1)^(2 i y), and 2 i y is algebraic
      and not rational; Gelfond-Schneider applies.
READINGS. (a) In K4 to K6 the end is the cusp value of L_2, not a live one; the same checks are repeated with L_2 moved by +-0.1 to
show they do not depend on it. (b) C05 replaces tilde L_2 by the Ford height; whether the L_2 in the a_0 term moves with it is
not said, so both readings are run and both must pass. (c) max(0, N_s) as the card writes; whether N_s < 0 ever occurs on the
baseline is reported. (d) K3 reads "s_2/s_0" as the average over the 12 rays; whether every ray passes is reported.
(e) C04 is the baseline with the conjugation moved from C_1 to C_2.
K0 to K7 are the lines of this seat's Q0248 script in its third form, where they hold; K5 as first written is left out (its premise was this seat's and
false), K5' stands for it: with constants equal in the pairs 1, i and j, k, (2, 2, 5, 5) and (7, 7, 3, 3), every slope is a multiple of 1/200 to 1e-8, the
minima are the card's fractions, and the table is, ray by ray, the one of the real N_s.
NEW FOR Q0262, written before its first run:
  K8. The corrected series: with y_1 = z^(1/2)(1 - (c_acc/16) z^2) and y_2 = y_1 ln z + (c_acc/16) z^(5/2) the residual of y'' + (1/4)(wp + c_acc) y over
      z^(1/2) at z = 1e-6 is below 1e-10, at the live c_acc of tau_A. Known by hand beforehand.
  Reported: the least slopes on W_+, since the card now says that its fractions are those of W_-; and, at tau = i, whether the card's two equations
  Im tr M_1 = Im tr M_2 = 0 single out c_acc (in this seat's Q0248 post hoc they did not).
Not blind to the mass ratios (W-L1); nothing here uses them. The rounding locks are the card's; its hidden decimals were not read.
"""
import itertools
import sys

import mpmath as mp

mp.mp.dps = 40
ORDER = 72
R, HALF = mp.mpf, mp.mpf(1) / 2
pi = mp.pi


def say(*a):
    print("DECISIVE:", *a, flush=True)


def rep(*a):
    print("  report", *a, flush=True)


# ------------------------------------------------------------------------------------------------ the end, live
class Torus:
    def __init__(s, tau):
        s.tau, s.memo = mp.mpc(tau), {}
        q = s.q = mp.expjpi(2 * s.tau)
        s.g2 = 4 * pi ** 4 / 3 * (1 + 240 * sum(n ** 3 * q ** n / (1 - q ** n) for n in range(1, 60)))
        s.g3 = 8 * pi ** 6 / 27 * (1 - 504 * sum(n ** 5 * q ** n / (1 - q ** n) for n in range(1, 60)))
        s.e2 = 1 - 24 * sum(n * q ** n / (1 - q ** n) for n in range(1, 60))

    def wp(s, z):
        w, a, b = mp.expjpi(2 * z), mp.mpc(0), mp.mpc(0)
        for m in range(-40, 41):
            x = s.q ** m * w
            if abs(x) > R(10) ** 60 or abs(x) < R(10) ** -60:
                continue
            a += x / (1 - x) ** 2
            b += x * (1 + x) / (1 - x) ** 3
        k = 2j * pi
        return k ** 2 * (a + R(1) / 12 - 2 * sum(s.q ** n / (1 - s.q ** n) ** 2 for n in range(1, 60))), k ** 3 * b

    def series(s, z):
        key = mp.nstr(z, 30)
        if key not in s.memo:
            p = list(s.wp(z))
            for n in range(ORDER):
                p.append((6 * sum(p[i] * p[n - i] for i in range(n + 1)) - (s.g2 / 2 if n == 0 else 0)) / ((n + 2) * (n + 1)))
            s.memo[key] = p
        return s.memo[key]

    def carry(s, a, b, c):
        M, n = mp.eye(2), int(mp.ceil(abs(b - a) / (R("0.1") * min(R(1), abs(s.tau)))))
        d = (b - a) / n
        for k in range(n):
            p, cols = s.series(a + k * d), []
            for y in ([mp.mpc(1), mp.mpc(0)], [mp.mpc(0), mp.mpc(1)]):
                for m in range(ORDER):
                    y.append(-(sum(p[i] * y[m - i] for i in range(m + 1)) / 4 + c * y[m]) / ((m + 2) * (m + 1)))
                cols.append((mp.polyval(y[::-1], d), mp.polyval([j * y[j] for j in range(len(y) - 1, 0, -1)], d)))
            M = mp.matrix([[cols[0][0], cols[1][0]], [cols[0][1], cols[1][1]]]) * M
        return M

    def periods(s, c):
        z0 = (1 + s.tau) / 2
        return s.carry(z0, z0 + 1, c), s.carry(z0, z0 + s.tau, c)

    def frob(s, c, z, N=80):
        cc = [None, None, s.g2 / 20, s.g3 / 28]
        for k in range(4, N + 2):
            cc.append(R(3) / ((2 * k + 1) * (k - 3)) * sum(cc[m] * cc[k - m] for m in range(2, k - 1)))
        v = [c] + [cc[k] / 4 for k in range(2, N + 2)]
        a, b = [mp.mpc(1)], [mp.mpc(0)]
        for n in range(1, N):
            a.append(-sum(v[i] * a[n - 1 - i] for i in range(n)) / (2 * n) ** 2)
            b.append((-sum(v[i] * b[n - 1 - i] for i in range(n)) - 4 * n * a[n]) / (2 * n) ** 2)
        r, L = mp.sqrt(z), mp.log(z)
        A, B = (sum(x * z ** (2 * n) for n, x in enumerate(g)) for g in (a, b))
        dA, dB = (sum((2 * n + HALF) * x * z ** (2 * n - 1) for n, x in enumerate(g)) for g in (a, b))
        return mp.matrix([[r * A, r * (A * L + B)], [r * dA, r * (dA * L + A / z + dB)]])


tr = lambda M: M[0, 0] + M[1, 1]
ENDS = {}


CS = {}


def end_c(tau):
    end(tau)
    return CS[mp.nstr(mp.mpc(tau), 25)]


def end(tau):
    """(L_2, passed): live, at tau itself"""
    key = mp.nstr(mp.mpc(tau), 25)
    if key in ENDS:
        return ENDS[key]
    T = Torus(tau)
    g = pi ** 2 / 12 * (T.e2 - 3 / (pi * T.tau.imag))

    def F(x, y):
        A, B = T.periods(mp.mpc(x, y))
        return [mp.im(tr(M)) for M in (A, B, A * B)]
    x = mp.matrix([g.real, g.imag])                                          # Gauss-Newton: on a rectangular torus only the third is not empty
    for _ in range(12):
        f, h = F(x[0], x[1]), R(10) ** -14
        fx, fy = F(x[0] + h, x[1]), F(x[0], x[1] + h)
        J = mp.matrix([[(fx[i] - f[i]) / h, (fy[i] - f[i]) / h] for i in range(3)])
        d = mp.lu_solve(J.T * J, J.T * mp.matrix(f))
        x -= d
        if abs(d[0]) + abs(d[1]) < R(10) ** -26:
            break
    c = CS[key] = mp.mpc(x[0], x[1])
    A, B = T.periods(c)
    scale = min(R(1), abs(T.tau))
    zs, z0 = (1 + mp.mpc(0, 1)) * scale / 5, (1 + T.tau) / 2
    F0 = T.carry(zs, z0, c) * T.frob(c, zs)
    MA, MB = F0 ** -1 * A * F0, F0 ** -1 * B * F0
    H0, H1 = mp.matrix([[0, -HALF], [-HALF, 0]]), mp.matrix([[1, 0], [0, 0]])
    dl = lambda M, H: M.conjugate() * H * M.T - H
    X, Y = dl(MA, H1), dl(MA, H0)
    C = -sum(mp.conj(u) * v for u, v in zip(X, Y)) / sum(abs(u) ** 2 for u in X)
    H = H0 + mp.re(C) * H1
    bad = max(abs(x) for M in (MA, MB) for x in dl(M, H)) + abs(mp.im(C))
    P0 = tr(A * B * A ** -1 * B ** -1)
    hyp = min(abs(mp.re(tr(M))) for M in (A, B, A * B)) > 2
    ENDS[key] = (pi - mp.re(C), bool(bad < R(10) ** -20 and abs(P0 + 2) < R(10) ** -20 and hyp))
    return ENDS[key]


CUSP = lambda: pi + mp.log(pi) - 3 * mp.log(2)

# ------------------------------------------------------------------------------------------------ frame C


def J(al, be, t, d=0):
    """sum over n of e(...) with n + al, al taken in (-1/2, 1/2]; d = 1: its derivative in be"""
    a = al - mp.floor(al)
    if a > HALF:
        a -= 1
    K = int(mp.sqrt((mp.mp.dps + 8) * mp.log(10) / (pi * mp.im(t)))) + 2
    f = lambda x: mp.exp(1j * pi * t * x * x + 2j * pi * x * be) * ((2j * pi * x) if d else 1)
    return sum((f(n + a) for n in range(-K, K + 1)), mp.mpc(0))


def thetas(t):
    z = R(0)
    return J(HALF, z, t), J(z, z, t), J(z, HALF, t)


def triplet(t, order=1):
    """c^(1) and c^(2) in the order (i, j, k), closed form"""
    a, b, c = thetas(t)
    A, B, C, d = a ** 4, b ** 4, c ** 4, a * b * c
    r = (-a * a / d, -c * c / d, 1j * b * b / d)
    m = ((B + C) / 12, -(A + B) / 12, (A - C) / 12) if order == 1 else (A * A / 48, C * C / 48, B * B / 48)
    return tuple(x * y for x, y in zip(r, m))


CH = {"1": (HALF, HALF), "i": (HALF, R(0)), "j": (R(0), HALF), "k": (R(0), R(0))}


def residues(qL, qR, a, b, t):
    p, m = ((qL + qR) * a, (qL + qR) * b), ((qL - qR) * a, (qL - qR) * b)
    x, y, z = thetas(t)
    d, ph = pi * x * y * z, mp.expjpi(-(p[0] + m[0]))
    out = {s: J(p[0] + h[0], p[1] + h[1], t) * J(m[0] + h[0], m[1] + h[1], t) / d for s, h in CH.items()}
    return {"1": -1j * ph * out["1"], "i": -out["i"], "j": -ph * out["j"], "k": 1j * out["k"]}


def mine(qL, qR, a, b, t):
    """W-A4's residues: v(x)^T (eps C_s) v(y) / theta_1'(0) with level-2 thetas"""
    v = lambda a_, b_: (J(a_, 2 * b_, 2 * t), -1j * J(a_ + HALF, 2 * b_, 2 * t))
    E = {"1": ((0, 1), (-1, 0)), "i": ((0, -1j), (-1j, 0)), "j": ((-1, 0), (0, -1)), "k": ((1j, 0), (0, -1j))}
    x, y, z = thetas(t)
    d = pi * x * y * z
    # J reduces its first argument; v's two entries are invariant under a -> a + 1, but the reduction must act on both alike
    vx, vy = v(qL * a, qL * b), v(qR * a, qR * b)
    return {s: sum(vx[i] * M[i][j] * vy[j] for i in range(2) for j in range(2)) / d for s, M in E.items()}


def cyl(r, s, t):
    """c_s: the finite part of int |f|^2 = 2 pi log(1/eps) + c for the unit-residue section of twist r tau + s"""
    r -= mp.nint(r)
    y, K, tot = mp.im(t), 0, mp.mpf(0)
    K = int((mp.mp.dps + 5) * mp.log(10) / (2 * pi * y)) + 3
    for n in range(-K, K + 1):
        u = n + r
        rho = mp.exp(2j * pi * (u * t + s))
        if abs(u) < R(10) ** (-mp.mp.dps // 2):
            T = 4 * pi ** 2 * y / abs(1 - rho) ** 2
        elif u > 0:
            T = pi * (1 - mp.exp(-4 * pi * u * y)) / (u * abs(1 - rho) ** 2)
        else:                                                                # the same, multiplied through by |rho|^-2
            T = pi * (1 - mp.exp(4 * pi * u * y)) / (-u * abs(1 - 1 / rho) ** 2)
        tot += T - (pi / abs(u) if n else 0)
    return tot - pi * (mp.digamma(1 + r) + mp.digamma(1 - r) + 2 * mp.euler) - 2 * pi * mp.log(2 * pi)


def ewald(r, s, t):
    A = mp.im(t)
    ze, t0, tot, K = r * t + s, pi / A, R(0), 8
    for m in range(-K, K + 1):
        for n in range(-24, 25):
            k2 = abs(m * t + n + ze) ** 2
            tot += A * mp.exp(-t0 * k2) / k2
            if m or n:
                mu = m * t + n
                tot += mp.re(mp.exp((pi / A) * (mp.conj(ze) * mu - ze * mp.conj(mu)))) * pi * mp.e1(pi * abs(mu) ** 2 / A)
    return tot - pi * mp.euler - 2 * pi * mp.log(pi) + 2 * pi * mp.log(A) + pi * mp.log(t0)


NEG = []


def coupling(q, ray, t, L, s, height=None, noa0=False, const=None):
    """the 3 x 3 matrix, order (j, i, k). L: L_2; height: replaces tilde L_2 = L + ln(Im t)/2 - gamma - ln pi in the first term"""
    a, b = ray
    r = residues(*q, a, b, t)
    sm = ((q[0] + q[1]) * a, (q[0] + q[1]) * b)
    first = L if height is None else height - mp.log(mp.im(t)) / 2 + mp.euler + mp.log(pi)
    u = {}
    for n, (k, h) in enumerate(CH.items()):
        if const:
            N = R(const[n])
        elif abs(r[k]) < R(10) ** (-mp.mp.dps + 10) * max(abs(x) for x in r.values()):
            N = R(0)
        else:
            N = 2 * pi * first + cyl(sm[0] + h[0] - HALF, sm[1] + h[1] - HALF, t)
            if not noa0:
                a0 = J(sm[0] + h[0], sm[1] + h[1], t, 1) / J(sm[0] + h[0], sm[1] + h[1], t)
                N -= pi * abs(a0) ** 2 * mp.exp(-2 * L)
            if N < 0:
                NEG.append((height is not None, noa0))
                N = R(0)
        u[k] = mp.sqrt(N) * r[k]
    return build(u, s)


def build(u, s):
    U, o = (u["i"], u["j"], u["k"]), (1, 0, 2)
    dot = sum(x * y for x, y in zip(U, s))
    cr = ((0, -s[2], s[1]), (s[2], 0, -s[0]), (-s[1], s[0], 0))
    return mp.matrix([[U[p] * s[k] + s[p] * U[k] - (dot if p == k else 0) + u["1"] * cr[p][k] for k in o] for p in o])


def contraction(u, c):
    """the card's own: sum over alpha, s of u_s c_alpha T_{alpha, s, r, c}"""
    q = {"1": mp.matrix([[1, 0], [0, 1]]), "i": mp.matrix([[1j, 0], [0, -1j]]), "j": mp.matrix([[0, 1], [-1, 0]]),
         "k": mp.matrix([[0, 1j], [1j, 0]])}
    G = mp.matrix(4, 4)                                                      # dual basis: rows (q_j u_t) flattened, inverse transposed
    for n, k in enumerate("1ijk"):
        W = q["j"] * q[k]
        for m, (x, y) in enumerate(itertools.product(range(2), repeat=2)):
            G[n, m] = W[x, y]
    D = G ** -1                                                              # sum_m G[t, m] D[m, s] = delta
    M = mp.matrix(3, 3)
    for r_, br in enumerate("jik"):
        for c_, bc in enumerate("jik"):
            for al, sa in enumerate("ijk"):
                W = q[br].T * q["j"] * q[sa] * q[bc]
                for n, k in enumerate("1ijk"):
                    M[r_, c_] += u[k] * c[al] * sum(W[x, y] * D[m, n] for m, (x, y) in enumerate(itertools.product(range(2), repeat=2)))
    return M


def rays(p):
    out, seen = [], set()
    for a, b in itertools.product(range(p), repeat=2):
        if (a, b) != (0, 0) and ((-a) % p, (-b) % p) not in seen:
            seen.add((a, b))
            out.append((R(a) / p, R(b) / p))
    return out


C1, C2, C0 = (1, -4), (1, 2), (1, 1)


def isq(H):
    w, U = mp.eighe(H)
    return U * mp.diag([1 / mp.sqrt(x) for x in w]) * U.H


def left(M):
    """singular values descending; left frame ascending"""
    U, S, _ = mp.svd_c(M)
    k = sorted(range(3), key=lambda i: -S[i])
    asc = k[::-1]
    return [S[i] for i in k], mp.matrix([[U[i, j] for j in asc] for i in range(3)])


def one_ray(M1, M2):
    (s, U1), (z, U2) = left(M1), left(M2)
    V = U1.H * U2
    return [s[1] / s[0], s[2] / s[0], z[1] / z[0], z[2] / z[0]], mp.matrix(3, 3) + V.apply(abs)


def pairs(t, L, model="base", const=None):
    """the 3 x 3 pairs (C_1, C_2) on each ray of a model"""
    s = triplet(t, 2 if model == "C03" else 1)
    sb = tuple(mp.conj(x) for x in s)
    s1, s2 = (s, sb) if model in ("C04", "W+") else (sb, s)
    kw = {"const": const}
    if model.startswith("C05"):
        z = mp.mpc(t)
        for _ in range(60):
            z -= mp.nint(z.real)
            if abs(z) >= 1 - R(10) ** -20:
                break
            z = -1 / z
        kw["height"] = mp.log(z.imag) / 2 - mp.log(2)
    if model == "C06":
        kw["noa0"] = True
    Lx = kw["height"] - mp.log(mp.im(t)) / 2 + mp.euler + mp.log(pi) if model == "C05b" else L
    P = rays(7 if model == "C02" else 5)
    out = []
    for w in P:
        w2 = tuple(2 * x - mp.floor(2 * x) for x in w) if model == "C08" else w
        out.append((coupling(C1, w, t, Lx, s1, **kw), coupling(C2, w2, t, Lx, s2, **kw)))
    if model == "C07":
        G = [coupling(C0, w, t, L, s) for w in P]
        GL, GR = mp.matrix(3, 3), mp.matrix(3, 3)
        for M in G:
            GL += M * M.H
            GR += M.H * M
        A, B = (isq(mp.eye(3) + 2 / mp.re(X[0, 0] + X[1, 1] + X[2, 2]) * X) for X in (GL, GR))
        out = [(A * x * B, A * y * B) for x, y in out]
    return out


def vec(t, L, model="base"):
    rows = [one_ray(*p) for p in pairs(t, L, model)]
    n = len(rows)
    return [sum(r[k] for r, _ in rows) / n for k in range(4)] + [sum(V[i, j] for _, V in rows) / n for i, j in ((0, 1), (1, 2), (0, 2))]


gap = lambda v, w: max(abs(x - y) for x, y in zip(v, w))
MODELS = ("C02", "C03", "C04", "C05", "C05b", "C06", "C07", "C08")


# ------------------------------------------------------------------------------------------------ the conditions
def k0(t):
    L, ok = end(t)
    worst = [R(0)] * 3
    for q in (C1, C2, C0):
        for w in rays(5)[::3] + rays(7)[::7]:
            A, B = residues(*q, *w, t), mine(*q, *w, t)
            k = max(A, key=lambda s: abs(A[s]))
            c = B[k] / A[k]
            worst[0] = max(worst[0], max(abs(B[s] - c * A[s]) for s in A) / abs(B[k]))
            s = triplet(t)
            X, Y = build(A, s), contraction(A, s)
            i = max(range(9), key=lambda m: abs(Y[m // 3, m % 3]))
            c = X[i // 3, i % 3] / Y[i // 3, i % 3]
            worst[1] = max(worst[1], max(abs(x - c * y) for x, y in zip(X, Y)) / abs(X[i // 3, i % 3]))
    for r, s in ((R("0.3"), R("0.41")), (R("0.5"), R("0.2")), (R(0), R("0.35")), (R("-0.4"), R("0.5"))):
        worst[2] = max(worst[2], abs(cyl(r, s, t) - ewald(r, s, t)))
    c1, c2 = triplet(t), triplet(t, 2)
    e2 = Torus(t).e2
    ders = R(0)

    def r0(x):
        a, b, c = thetas(x)
        return (-a * a / (a * b * c), -c * c / (a * b * c), 1j * b * b / (a * b * c))
    for f, g, k in ((r0, c1, -HALF), (triplet, c2, R(3) / 2)):
        for n in range(3):
            d = mp.diff(lambda x: f(x)[n], t, h=R(10) ** -10) / (2j * pi) - k / 12 * e2 * f(t)[n]
            ders = max(ders, abs(d - g[n]) / abs(g[n]))
    return bool(ok and worst[0] < 1e-25 and worst[1] < 1e-25 and worst[2] < 1e-20 and ders < 1e-12), worst, ders


def orbit(t):
    return [mp.mpc(t), mp.mpc(t) + 1, -1 / mp.mpc(t)]


def k1(t, models, plant=False):
    P = orbit(t)
    E = [end(x) for x in P]
    Ls = [E[0][0]] * 3 if plant else [e[0] for e in E]
    out, base = {}, {}
    for m in models:
        v = [vec(x, L, m) for x, L in zip(P, Ls)]
        base[m] = v[0]
        out[m] = bool(max(gap(v[0], v[1]), gap(v[0], v[2])) < R(10) ** -10)
    return all(e[1] for e in E), out, base


def deep(re, model, const=None, L=None, ys=(60, 80, 100)):
    mp.mp.dps = 620
    try:
        L = CUSP() + (L or 0)
        rows = []
        for y in ys:
            rows.append([one_ray(*p) for p in pairs(mp.mpc(R(re[0]) / re[1], y), L, model, const)])
        slope = [[-mp.log(rows[-1][n][0][k] / rows[-2][n][0][k]) / (2 * pi * (ys[-1] - ys[-2])) for k in range(4)] for n in range(12)]
        fall = all(rows[i + 1][n][0][k] < rows[i][n][0][k] for i in range(len(ys) - 1) for n in range(12) for k in range(4))
        V = [r[1] for r in rows[-1]]
        return slope, fall, V
    finally:
        mp.mp.dps = 40


WANT = [R(1) / 10, R(1) / 2, R(1) / 5, R(11) / 20]


def k4(re, L=None, want=WANT):
    sl, fall, V = deep(re, "base", L=L)
    m = [min(s[k] for s in sl) for k in range(4)]
    vary = all(max(s[k] for s in sl) - m[k] > R("0.02") for k in range(4))
    return bool(fall and all(abs(x - y) < R("0.002") for x, y in zip(m, want)) and vary), V


def k5(want=WANT):
    ok, sets = True, []
    for const in ((1, 2, 3, 5), (7, 1, 4, 2)):
        sl, _, _ = deep((13, 100), "base", const=const)
        fr = [[mp.nint(200 * x) / 200 for x in s] for s in sl]
        ok &= max(abs(x - y) for a, b in zip(sl, fr) for x, y in zip(a, b)) < R(10) ** -8
        ok &= all(abs(min(s[k] for s in fr) - want[k]) < R(10) ** -30 for k in range(4))
        sets.append(sorted(tuple(int(200 * x + HALF) for x in s) for s in fr))
    return bool(ok and sets[0] == sets[1]), sets[0]


def k5p(want=WANT):
    grid = lambda sl: [[int(mp.nint(200 * x)) for x in s] for s in sl]
    off = lambda sl: max(abs(x - mp.nint(200 * x) / 200) for s in sl for x in s)
    sl = {c: deep((13, 100), "base", const=c)[0] for c in ((2, 2, 5, 5), (7, 7, 3, 3), (3, 3, 3, 3), (1, 2, 5, 5), (2, 2, 3, 5))}
    true = deep((13, 100), "base", ys=(80, 100))[0]
    a, b, *others = list(sl)
    good = all(off(sl[c]) < R(10) ** -8 and all(abs(min(s[k] for s in sl[c]) - want[k]) < R(10) ** -8 for k in range(4))
               and grid(sl[c]) == grid(true) for c in (a, b)) and off(true) < R("0.003")
    return bool(good), [grid(sl[c]) != grid(true) for c in others]


def k6(V, want):
    e = R(10) ** -11
    perm = all(min(x, abs(x - 1)) < e for M in V for x in M) and all(
        abs(sum(M[i, j] for j in range(3)) - 1) < 3 * e and abs(sum(M[j, i] for j in range(3)) - 1) < 3 * e for M in V for i in range(3))
    av = [sum(M[i, j] for M in V) / 12 for i, j in ((0, 1), (1, 2), (0, 2))]
    return bool(perm and all(M[2, 2] < e for M in V) and all(abs(x - R(w) / 12) < e for x, w in zip(av, want)))


def printed_series(tau, k=16):
    """K8; c_acc is four times this script's c"""
    T = Torus(tau)
    c = end_c(tau) * 4
    z, a, b = R(10) ** -6, -c / k, c / k
    y1 = mp.sqrt(z) * (1 + a * z ** 2)
    d1 = -z ** R(-1.5) / 4 + a * R(15) / 4 * mp.sqrt(z)
    d2 = d1 * mp.log(z) + 2 * (1 / (2 * mp.sqrt(z)) + a * R(5) / 2 * z ** R(1.5)) / z - y1 / z ** 2 + b * R(15) / 4 * mp.sqrt(z)
    w = T.wp(z)
    w = ((w[0] if isinstance(w, tuple) else w) + c) / 4
    r = abs(d1 + w * y1) / mp.sqrt(z), abs(d2 + w * (y1 * mp.log(z) + b * z ** R(2.5))) / mp.sqrt(z)
    return bool(max(r) < R(10) ** -10), [mp.nstr(x, 2) for x in r]


def main(ctrl):
    tA, tB = mp.mpc(R(1) / 5, R(7) / 5), mp.mpc(R(1) / 3, R(11) / 4)
    cm = (mp.mpc(0, 1), mp.mpc(HALF, mp.sqrt(3) / 2), mp.mpc(HALF, mp.sqrt(5) / 2))
    if ctrl:
        got = {}
        got["end not carried by the inversion"] = not k1(tA, ["base"], plant=True)[1]["base"]
        L = end(tA)[0]
        b = vec(tA, L)
        got["a joint replaced by itself"] = not gap(b, vec(tA, L)) > R("0.001")
        got["special point moved to 6 i"] = not min(vec(mp.mpc(0, 6), CUSP())[k] for k in (1, 3)) > R(3) / 100
        got["exponents of the two pairs exchanged"] = k5p()[0] and not k5p([WANT[2], WANT[3], WANT[0], WANT[1]])[0]
        _, _, V = deep((13, 100), "base", ys=(80, 100))
        got["overlap limits of the other branch"] = not k6(V, (7, 7, 5))
        t = mp.mpc(R(1) / 5, R(7) / 5)
        s = triplet(t)
        got["Serre derivative without E_2's share"] = not gap(s, [mp.diff(lambda x: triplet(x)[n], t, h=R(10) ** -10) for n in range(3)]) < R(10) ** -12
        got["the coefficient printed on Q0248"] = not printed_series(tA, k=-32)[0]
        print("CONTROL: each planted fault fails its line:", all(got.values()), got, flush=True)
        return 1 if all(got.values()) else 0
    ok = {}
    a, w, d = k0(tA)
    rep("K0: residues", mp.nstr(w[0], 2), "contraction", mp.nstr(w[1], 2), "norms", mp.nstr(w[2], 2), "Serre", mp.nstr(d, 2))
    ok["K0"] = a
    say("K0 holds: %s | coupling, residues, norms and Serre triplets against the card's own definitions" % a)
    NEG.clear()
    ends, inv, base = k1(tA, ("base",) + MODELS)
    rep("N_s below 0, set to 0 as the card says: baseline %s, by countermodel (Ford height, no a_0 term) %s" % (
        (False, False) in NEG, sorted(set(NEG) - {(False, False)})))
    ok["K1"] = ends and all(inv.values())
    say("K1 holds: %s | live ends pass %s; invariance under T and S to 1e-10: %s" % (ok["K1"], ends, inv))
    e = R("0.001")
    sh = {m: gap(base[m], base["base"]) for m in MODELS}
    LB, okB = end(tB)
    vb = vec(tB, LB)
    ya, yb = 1 / tA.imag ** 2, 1 / tB.imag ** 2
    sh["C01"] = gap([(x + y) / 2 for x, y in zip(base["base"], vb)], [(ya * x + yb * y) / (ya + yb) for x, y in zip(base["base"], vb)])
    big = {m: bool(sh[m] > e) for m in sorted(sh)}
    lock = [int(1000 * sh["C03"]) == 94, int(1000 * sh["C07"]) == 134]
    ok["K2"] = okB and all(big.values()) and all(lock)
    say("K2 holds: %s | shifts above 1e-3: %s; C03 and C07 at the card's size: %s" % (ok["K2"], big, lock))
    rep("K2: the least shift is above 1e-2:", bool(min(sh.values()) > R("0.01")))
    far, each, nears, cent = True, True, True, True
    for t in cm:
        L, o = end(t)
        nears &= o
        for m in ("base", "W+"):
            rows = [one_ray(*p)[0] for p in pairs(t, L, m)]
            far &= all(sum(r[k] for r in rows) / 12 > R(3) / 100 for k in (1, 3))
            each &= all(r[k] > R(3) / 100 for r in rows for k in (1, 3))
            cent &= all(r[k] > R(1) / 100 for r in rows for k in (1, 3))
    ok["K3"] = bool(far and nears)
    say("K3 holds: %s | averaged s_2/s_0 above 3/100 at the three points, both pairs, both branches" % ok["K3"])
    rep("K3: every single ray is above 3/100:", bool(each), "; above 1/100:", bool(cent))
    r1, Vm = k4((13, 100))
    r2, _ = k4((2, 11))
    moved = [k4((13, 100), L=R(x))[0] for x in ("0.1", "-0.1")]
    ok["K4"] = r1 and r2 and all(moved)
    say("K4 holds: %s | falls and least slopes at Re tau = 13/100 %s, at 2/11 %s, with L_2 moved by +-0.1 %s" % (ok["K4"], r1, r2, moved))
    ok["K5'"], oth = k5p()
    say("K5' holds: %s | exact exponents, least over the rays (1/10, 1/2), (1/5, 11/20); other constants give "
        "another table: %s" % (ok["K5'"], oth))
    _, _, Vp = deep((13, 100), "W+", ys=(80, 100))
    ok["K6"] = k6(Vm, (5, 5, 7)) and k6(Vp, (7, 7, 5))
    say("K6 holds: %s | permutations on every ray and the averaged limits on both branches" % ok["K6"])
    g = [abs(end(mp.mpc(0, y))[0] - CUSP()) * y for y in (2, 4, 8)]
    ok["K7"] = bool(all(end(mp.mpc(0, y))[1] for y in (2, 4, 8)) and g[2] <= g[1] <= g[0])
    say("K7 holds: %s | the end tends to pi + ln pi - 3 ln 2 at least as 1/y" % ok["K7"])
    ok["K8"], r8 = printed_series(tA)
    say("K8 holds: %s | the printed series solve the equation; residuals %s" % (ok["K8"], r8))
    slp, _, _ = deep((13, 100), "W+")
    rep("the least slopes on W_+ are the card's fractions too, to 2e-3:", [bool(abs(min(x[k] for x in slp) - WANT[k]) < R("0.002")) for k in range(4)])
    Ti = Torus(mp.mpc(0, 1))
    rep("at tau = i, Im tr M_1 and Im tr M_2 vanish for c_acc = 0, 1, 2, -3:", [bool(max(abs(mp.im(tr(M))) for M in Ti.periods(R(x) / 4)) < R(10) ** -25) for x in (0, 1, 2, -3)])
    say("VERDICT: the card holds where this seat checks it (K0 to K4, K5', K6 to K8): %s" % all(ok.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main("--control" in sys.argv))
