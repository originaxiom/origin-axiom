"""Frame C as the card Q0130 defines it (its definitions (1) to (5), reading S), written by this seat in mpmath from the
card's text and main's B1945 / B1940 code read as text (the digits the mask hides: the charges (q_L, q_R) = (1, -4),
(1, 2), (-3, 6), x = (q_L a, 2 q_L b), e = exp(-2 i pi x_0), kap_i = -1, F_u's constants, 2 pi L, the 2x2 and 3x3
shapes). Nothing of main's or the producer's is imported. Branch-free throughout: every theta value is summed here as
a characteristic series in exp(i pi tau), with no q^(1/4) taken.

S_mat = c_1 Q_I + c_2 Q_J + c_3 Q_K with the Serre derivative of R = (-th2^2, -th4^2, i th3^2) / (2 eta^3):
  c_1 = -th2^2 (th3^4 + th4^4) / (24 eta^3), c_2 = th4^2 (th2^4 + th3^4) / (24 eta^3), c_3 = i th3^2 (th2^4 - th4^4) /
  (24 eta^3) (this seat's derivation of the masked digits; the check's part C0 tests it against q dR/dq + E_2 R / 24;
  an overall factor does not move any invariant).
Singular values and vectors by mpmath's svd_c on the 3x3 sector matrix (not the card's 6x6 Jordan-Wielandt form)."""
from fractions import Fraction as Fr

import mpmath as mp

H = Fr(1, 2)
SECT = {"up": (1, -4), "down": (1, 2), "lep": (-3, 6)}
UNITS = ["1", "i", "j", "k"]


def f2m(q):
    return mp.mpf(q.numerator) / q.denominator


def mats():
    I = mp.mpc(0, 1)
    QI = mp.matrix([[I, 0], [0, -I]])
    QJ = mp.matrix([[0, 1], [-1, 0]])
    QK = QI * QJ
    EPS = QJ
    CU = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}
    G = mp.matrix(4, 4)
    for t, ut in enumerate(UNITS):
        A = EPS * CU[ut]
        for col, (m, n) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
            G[t, col] = A[m, n]
    Gi = G ** -1
    ED = {}
    for s, us in enumerate(UNITS):
        vec = [Gi[col, s] for col in range(4)]
        ED[us] = mp.matrix([[vec[0], vec[1]], [vec[2], vec[3]]])
    return I, QI, QJ, QK, EPS, ED, [QJ, QI, QK]


def window(center, y, extra=0):
    """integers n with |n - center| small enough that exp(-pi y (n - center)^2) is below the working precision"""
    N = int(mp.sqrt((mp.mp.dps + 15 + extra) * mp.log(10) / (mp.pi * y))) + 3
    c = int(mp.floor(center))
    return range(c - N, c + N + 2)


def thchar(a, b, t):
    """theta[a, b](0, tau) = sum_n exp(i pi (n + a)^2 tau + 2 i pi (n + a) b); a, b exact rationals"""
    y = mp.im(t)
    af, bf = f2m(a), f2m(b)
    tot = mp.mpc(0)
    for n in window(-af, y):
        m = n + af
        tot += mp.exp(1j * mp.pi * m * m * t + 2j * mp.pi * m * bf)
    return tot


def logder_th1(al, be, t):
    """theta_1'(z) / theta_1(z) at z = al tau + be (d/dz), via theta[1/2, 1/2](z) = -theta_1(pi z, q)"""
    y = mp.im(t)
    af, bf = f2m(al), f2m(be)
    z = af * t + bf
    num, den = mp.mpc(0), mp.mpc(0)
    for n in window(-af - mp.mpf(1) / 2, y):
        m = n + mp.mpf(1) / 2
        T = mp.exp(1j * mp.pi * m * m * t + 2j * mp.pi * m * (z + mp.mpf(1) / 2))
        num += 2j * mp.pi * m * T
        den += T
    return num / den


def consts(t):
    q = mp.exp(1j * mp.pi * t)
    y = mp.im(t)
    prod = mp.mpc(1)
    n = 1
    while True:
        term = q ** (2 * n)
        prod *= (1 - term)
        if abs(term) < mp.mpf(10) ** (-mp.mp.dps - 10):
            break
        n += 1
    eta3 = mp.exp(1j * mp.pi * t / 4) * prod ** 3
    nk = len(window(0, y))
    th2 = 2 * mp.exp(1j * mp.pi * t / 4) * mp.fsum(mp.exp(1j * mp.pi * t * k * (k + 1)) for k in range(nk))
    th3 = thchar(Fr(0), Fr(0), t)
    th4 = thchar(Fr(0), H, t)
    return th2, th3, th4, eta3


def smat(t, plant=None):
    I, QI, QJ, QK, EPS, ED, BL = mats()
    th2, th3, th4, eta3 = consts(t)
    c1 = -th2 ** 2 * (th3 ** 4 + th4 ** 4) / (24 * eta3)
    c2 = th4 ** 2 * (th2 ** 4 + th3 ** 4) / (24 * eta3)
    c3 = 1j * th3 ** 2 * (th2 ** 4 - th4 ** 4) / (24 * eta3)
    if plant == "C0":
        c2 = -c2
    return c1 * QI + c2 * QJ + c3 * QK, (c1, c2, c3)


def F_u(al, be, t):
    y, xr = mp.im(t), mp.re(t)
    a, b = al % 1, be % 1
    if a != 0:
        first = -mp.pi * (2 * mp.log(2) + mp.log(y) + mp.digamma(f2m(a)) + mp.digamma(1 - f2m(a)))
        zero_row = 0
    else:
        first = mp.pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(y))
        zero_row = y * mp.pi ** 2 / mp.sin(mp.pi * f2m(b)) ** 2
    K = int((mp.mp.dps + 15) * mp.log(10) / (2 * mp.pi * y)) + 3
    tot = mp.mpf(0)
    for k in range(-K - 1, K + 2):
        m = f2m(a) + k
        if m == 0:
            continue
        w = mp.exp(-2 * mp.pi * abs(m) * y + 2j * mp.pi * (m * xr + f2m(be)))
        tot += (2 * mp.pi / abs(m)) * mp.re(w / (1 - w))
    return first + zero_row + tot


def is_zero(c):
    return (c[0] - H) % 1 == 0 and (c[1] - H) % 1 == 0


def sector_Y(t, v, L, sec, S, eta3, M):
    I, QI, QJ, QK, EPS, ED, BL = M
    a, b = v
    ql, qr = SECT[sec]
    x = (ql * a, 2 * ql * b)
    yy = (qr * a, 2 * qr * b)
    ap, am = x[0] + yy[0], x[0] - yy[0]
    bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
    e = mp.exp(-2j * mp.pi * f2m(x[0]))
    kap = {"1": -1j * e, "i": mp.mpf(-1), "j": -e, "k": mp.mpc(0, 1)}
    cs = {"1": (ap + H, bp + H), "i": (ap + H, bp), "j": (ap, bp + H), "k": (ap, bp)}
    ds = {"1": (am + H, bm + H), "i": (am + H, bm), "j": (am, bm + H), "k": (am, bm)}
    y = mp.im(t)
    Mw = mp.zeros(2, 2)
    for s in UNITS:
        if is_zero(cs[s]) or is_zero(ds[s]):
            continue
        R = kap[s] * thchar(cs[s][0], cs[s][1], t) * thchar(ds[s][0], ds[s][1], t) / (2 * mp.pi * eta3)
        al, be = cs[s][0] - H, cs[s][1] - H
        a0 = 2j * mp.pi * f2m(al) + logder_th1(al, be, t)
        c = F_u(al, be, t) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
        c = c - mp.pi * abs(a0) ** 2 * mp.exp(-2 * L)
        arg = 2 * mp.pi * L + c
        if arg > 0:
            Mw += mp.sqrt(arg) * R * ED[s]
    Y = mp.matrix(3, 3)
    for r in range(3):
        for col in range(3):
            A = BL[r].T * EPS * S * BL[col]
            Y[r, col] = mp.fsum(A[m, n] * Mw[m, n] for m in range(2) for n in range(2))
    return Y


def asc_svd(Y):
    U, Sv, V = mp.svd_c(Y)
    order = sorted(range(3), key=lambda i: Sv[i])
    s = [Sv[i] for i in order]
    Ua = mp.matrix([[U[r, order[c]] for c in range(3)] for r in range(3)])
    return s, Ua


def invariants(t, v, L, plant=None):
    """the 15: (s1/s3, s2/s3) for up, down, lep, then |V_ij| (row-major) for V = U_up^H U_down"""
    M = mats()
    S, _ = smat(t)
    th2, th3, th4, eta3 = consts(t)
    out, Us = [], {}
    for sec in ("up", "down", "lep"):
        s, U = asc_svd(sector_Y(t, v, L, sec, S, eta3, M))
        out += [s[0] / s[2], s[1] / s[2]]
        Us[sec] = U
    V = Us["up"].H * Us["down"]
    out += [abs(V[i, j]) for i in range(3) for j in range(3)]
    return out
