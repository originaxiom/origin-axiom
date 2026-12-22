"""sm3's frame C in double precision, from card Q0163's definitions (sound below about height 8; extended precision above)."""
import numpy as np
from scipy.special import psi, zeta

EUL = 0.5772156649015329
SECT = {"A": (1, -4), "B": (1, 2), "C3": (-3, 6)}
SHIFT = {"1": (0.5, 0.5), "i": (0.5, 0.0), "j": (0.0, 0.5), "k": (0.0, 0.0)}
qi = np.array([[1j, 0], [0, -1j]])
qj = np.array([[0, 1], [-1, 0]], complex)
qk = qi @ qj
BLK = (qj, qi, qk)
NN = np.arange(-12, 13)


def theta_char(u, v, t):
    m = NN + u
    return np.sum(np.exp(1j * np.pi * m * m * t + 2j * np.pi * m * v))


def eta(t):
    q2 = np.exp(2j * np.pi * t)
    n = np.arange(1, 60)
    return np.exp(1j * np.pi * t / 12) * np.prod(1 - q2 ** n)


def thetas(t):
    q = np.exp(1j * np.pi * t)
    n = np.arange(0, 40)
    t2 = 2 * np.exp(1j * np.pi * t / 4) * np.sum(q ** (n * (n + 1)))
    t3 = 1 + 2 * np.sum(q ** (n[1:] ** 2))
    t4 = 1 + 2 * np.sum((-1.0) ** n[1:] * q ** (n[1:] ** 2))
    return t2, t3, t4


def higgs(t):
    t2, t3, t4 = thetas(t)
    e3 = eta(t) ** 3
    ai = -(t2 ** 2 * (t3 ** 4 + t4 ** 4)) / (24 * e3)
    aj = t4 ** 2 * (t2 ** 4 + t3 ** 4) / (24 * e3)
    ak = 1j * t3 ** 2 * (t2 ** 4 - t4 ** 4) / (24 * e3)
    return (ai, aj, ak)


def Smat(c):
    return c[0] * qi + c[1] * qj + c[2] * qk


def frac(x):
    return x - np.floor(x)


def red_half(x):
    return x - np.floor(x + 0.5)


def is_int(x, tol=1e-9):
    return abs(x - round(x)) < tol


def F_u(u1, u2, t):
    x, y = t.real, t.imag
    if is_int(u1):
        c0 = 2 * EUL
        m0 = (np.pi ** 2 * y / 3) if is_int(u2) else y * (zeta(2, frac(u2)) + zeta(2, 1 - frac(u2)))
    else:
        a = frac(u1)
        c0 = -psi(a) - psi(1 - a)
        m0 = 0.0
    val = np.pi * (c0 - 2 * np.log(2) - np.log(y)) + m0
    base = u1 - np.floor(u1)
    s = 0.0
    for sign in (1, -1):
        k = 0
        while True:
            m = (base + k) if sign == 1 else (base - 1 - k)
            k += 1
            if abs(m) < 1e-9:
                continue
            w = np.exp(-2 * np.pi * abs(m) * y + 2j * np.pi * (u2 + m * x))
            s += (np.pi / abs(m)) * 2 * (w / (1 - w)).real
            if abs(w) < 1e-18:
                break
    return val + s


def a0(al, be, t):
    q = np.exp(1j * np.pi * t)
    z = al * t + be
    n = np.arange(0, 30)
    c = (-1.0) ** n * q ** ((n + 0.5) ** 2)
    th = 2 * np.sum(c * np.sin((2 * n + 1) * np.pi * z))
    thd = 2 * np.sum(c * (2 * n + 1) * np.pi * np.cos((2 * n + 1) * np.pi * z))
    return 2j * np.pi * al + thd / th


def Mw(t, v, L, sector, ltil):
    qL, qR = SECT[sector]
    a, b = v
    ap, am = (qL + qR) * a, (qL - qR) * a
    bp, bm = (qL + qR) * b, (qL - qR) * b
    eph = np.exp(-1j * np.pi * (ap + am))
    kap = {"1": -1j * eph, "i": -1.0, "j": -eph, "k": 1j}
    t1p = 2 * np.pi * eta(t) ** 3
    u = {}
    for s in ("1", "i", "j", "k"):
        d1, d2 = SHIFT[s]
        cs, ds = (ap + d1, bp + d2), (am + d1, bm + d2)
        if (is_int(cs[0] - .5) and is_int(cs[1] - .5)) or (is_int(ds[0] - .5) and is_int(ds[1] - .5)):
            u[s] = 0
            continue
        r = kap[s] * theta_char(cs[0], cs[1], t) * theta_char(ds[0], ds[1], t) / t1p
        al, be = red_half(cs[0] - .5), red_half(cs[1] - .5)
        n2 = 2 * np.pi * ltil + F_u(al, be, t) - np.pi * abs(a0(al, be, t)) ** 2 * np.exp(-2 * L)
        if n2 <= 0:
            raise ValueError("non-positive weight")
        u[s] = np.sqrt(n2) * r
    return 0.5 * np.array([[-u["j"] - 1j * u["k"], u["1"] + 1j * u["i"]], [-u["1"] + 1j * u["i"], -u["j"] + 1j * u["k"]]])


def Ymat(S, M):
    Y = np.empty((3, 3), complex)
    for i in range(3):
        for j in range(3):
            Y[i, j] = np.sum((BLK[i].T @ qj @ S @ BLK[j]) * M)
    return Y


def svd_asc(Y):
    U, s, Vh = np.linalg.svd(Y)
    idx = np.argsort(s)
    return s[idx], U[:, idx]


POINTS = [(m1 / 5, m2 / 5) for m1 in range(5) for m2 in range(5) if (m1, m2) != (0, 0)]


def Fbar(t, L, points=POINTS):
    """returns {"W-": 7-vector, "W+": 7-vector}, averaged over the 24 points"""
    ltil = L + 0.5 * np.log(t.imag) - EUL - np.log(np.pi)
    c = higgs(t)
    S, St = Smat(c), Smat(tuple(np.conj(x) for x in c))
    acc = {"W-": np.zeros(7), "W+": np.zeros(7)}
    for v in points:
        MA, MB = Mw(t, v, L, "A", ltil), Mw(t, v, L, "B", ltil)
        for w, (SA, SB) in (("W-", (St, S)), ("W+", (S, St))):
            sA, UA = svd_asc(Ymat(SA, MA))
            sB, UB = svd_asc(Ymat(SB, MB))
            V = UA.conj().T @ UB
            acc[w] += np.array([sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2],
                                abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])])
    return {k: v / len(points) for k, v in acc.items()}
