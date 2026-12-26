"""M69: what goes round an evenly curved closed history, one loop. heat.py reads ways_RUN.npz (ways.py)."""
import numpy as np
from math import gamma, pi, log
RT = 4 * pi


class Heat:
    def __init__(s, file, cut=None):
        f = np.load(file)
        Z, s.vol, s.signs, s.turn = f["Z"], float(f["vol"]), [tuple(int(x) for x in q) for q in f["signs"]], int(f["turn"])
        s.memo = {}
        s.cut = cut or float(f["cut"])
        Z = Z[Z[:, 0] <= s.cut]
        s.l, s.c, s.w, s.tag = Z.T
        s.over = s.c > 1.5
        s.tag = s.tag.astype(int)

    def sign(s, q):
        """+1 or -1 on every way, for the sign q = (on a, on b)"""
        n = q[0] * (s.tag & 1) + q[1] * (s.tag >> 1 & 1)
        return 1.0 - 2 * (n % 2)

    def parts(s, t, q=None):
        """by sort, the part of the space itself left out: k = 0 (without its e^-t), k = 1, k = 2 over ways that keep the hand; k = 0 over ways that turn space over"""
        t = np.atleast_1d(np.asarray(t, float))
        key = (q, t.tobytes())
        if key not in s.memo:
            chi = np.ones_like(s.l) if q is None else s.sign(q)
            den = np.where(s.over, 2 * np.sinh(s.l), 2 * (np.cosh(s.l) - np.where(s.over, 0, s.c)))
            f = s.w * chi / den
            out = np.zeros((4, len(t)))
            for i, x in enumerate(t):
                n = np.searchsorted(s.l, np.sqrt(160 * x))          # ways are sorted; longer ones count less than e^-40
                g = f[:n] * np.exp(-s.l[:n] ** 2 / (4 * x)) / np.sqrt(RT * x)
                k, c = ~s.over[:n], s.c[:n]
                g0 = g * k
                out[:, i] = g0.sum(), (g0 * 2 * c).sum(), (g0 * 2 * (2 * c * c - 1)).sum(), (g * s.over[:n]).sum()
            if len(s.memo) > 400:
                s.memo.clear()
            s.memo[key] = tuple(out)
        return s.memo[key]


R_ = np.linspace(0, 40, 8001)


def points(t):
    """one special point: functions, without e^-t (half of the whole integral, since the point is left alone by two motions)"""
    t = np.atleast_1d(t)[:, None]
    r = R_[None] * np.sqrt(t) / 5
    f = np.exp(-r ** 2 / t) / np.cosh(r) ** 2
    dr = r[:, 1] - r[:, 0]
    return 0.25 * ((f.sum(1) - 0.5 * f[:, 0]) * dr) / np.sqrt(RT * t[:, 0])


def functions(h, t, q=None):
    """the heat of the plain functions (with the sign q) on the space with T divided out: must go to 1 (to 0 with a sign)"""
    a, _, _, o = h.parts(t, q)
    return np.exp(-t) * (h.vol * (RT * t) ** -1.5 + a + o + 2 * points(t))


# ------------------------------------------------ the whole sum
def series(cs, t0):
    """the integral from 0 to t0 of t^-3 times a sum of a t^p, in the known sense (what has no length counts for nothing); t^2 gives a logarithm, counted from t = 1"""
    return sum(a * (log(t0) if p == 2 else t0 ** (p - 2) / (p - 2)) for a, p in cs)


def cut_exp(c, p, n=14):
    """e^(-c t) t^p as a series"""
    out, a = [], 1.0
    for k in range(n):
        out.append((a, p + k))
        a *= -c / (k + 1)
    return out


U = np.linspace(np.log(2e-5), 0, 361)


def early(f, t0):
    """integral from 0 to t0 of t^-3 f(t), f falling faster than any power at 0"""
    t = t0 * np.exp(U * 1.0)
    y = f(t) * t ** -2
    return (y.sum() - (y[0] + y[-1]) / 2) * (U[1] - U[0])


def late(f, const, t0):
    """integral from t0 on of t^-3 f, f = const + a sum of falling e^(-m t): (least, best, most)"""
    d = 0.06
    a, b = f(t0) - const, f(t0 - d) - const
    base = const / (2 * t0 ** 2)
    if a <= 0 or b <= a:
        e = abs(a) / (2 * t0 ** 2)
        return base - e, base, base + e
    m = log(b / a) / d                                  # the falling rate there; later it is slower (a sum of positive terms), so this is the least
    x = np.linspace(0, 60, 60001)
    t = t0 + x
    low = a * (np.exp(-m * x) * t ** -3).sum() * 1e-3
    return base + low, base + (low + a / (2 * t0 ** 2)) / 2 if m < 1 else base + low * 1.15, base + a / (2 * t0 ** 2)


RT32 = RT ** -1.5
# functions at one point: 1/16 (1 - t/2 + t^2/2 - ...); the first three terms are taken out by hand
PT = [1.0, -1.5, 1.5]


def omega(h, q=None, t0=0.6, what="both", copies=3):
    """Omega: more than nothing pulls. Weighted by one sign's worth: 12 waves of the force, 16 products of letters."""
    one = q is None
    lim0, lim1, lim2 = (1, -1, 2) if one else (0, h.lim[q][0], h.lim[q][1])
    v = h.vol
    P = lambda t: h.parts(t, q)
    res = {}
    # ---- force: 3 functions + turning one-forms, 12 waves
    ident = [(3 * v * RT32 * a, p - 1.5) for a, p in cut_exp(1, 0, 40)] + [(2 * v * RT32, -1.5), (4 * v * RT32, -0.5)]
    e1 = early(lambda t: 3 * np.exp(-t) * (P(t)[0] + P(t)[3]) + P(t)[1], t0) + series(ident, t0)
    pt = early(lambda t: 6 * (np.exp(-t) * points(t) - sum(a * t ** k for k, a in enumerate(PT)) / 16) * (t > 4e-3), t0) + series([(6 * a / 16, k) for k, a in enumerate(PT)], t0)
    c1 = series([(-0.5, 0)], t0)                         # the turning one-forms at the two points: a constant
    F0 = lambda t: float(3 * np.exp(-t) * (v * (RT * t) ** -1.5 + P(t)[0][0] + P(t)[3][0] + 2 * points(t)[0]))
    K1 = lambda t: float(P(t)[1][0] + 2 * v * (RT * t) ** -1.5 * (1 + 2 * t))
    K2 = lambda t: float(P(t)[2][0] + 2 * v * (RT * t) ** -1.5 * (1 + 8 * t))
    H0 = lambda t: float(np.exp(-t) * (v * (RT * t) ** -1.5 + P(t)[0][0]))
    l0, l1, l2 = late(F0, 3 * lim0, t0), late(K1, lim1 / 2, t0), late(K2, lim2 / 2, t0)
    lk = -0.5 / (2 * t0 ** 2)
    force = np.array([e1 + pt + c1 + l0[i] + l1[i] + lk for i in range(3)])
    # ---- matter: for each product of letters twice (2 k0 e^-t + k1 + 2 k0 e^-4t + 2 k1 e^-3t + k2)
    ident = [(2 * v * RT32 * a, p - 1.5) for c in (1, 4) for a, p in cut_exp(c, 0, 60)] + [(2 * v * RT32, -1.5), (4 * v * RT32, -0.5)] \
        + [(4 * v * RT32 * a, p - 1.5) for a, p in cut_exp(3, 0, 60)] + [(8 * v * RT32 * a, p - 0.5) for a, p in cut_exp(3, 0, 60)] + [(2 * v * RT32, -1.5), (16 * v * RT32, -0.5)]
    e2 = early(lambda t: 2 * (np.exp(-t) + np.exp(-4 * t)) * P(t)[0] + (1 + 2 * np.exp(-3 * t)) * P(t)[1] + P(t)[2], t0) + series(ident, t0)
    m0 = late(H0, lim0 / 2, t0)
    x = np.linspace(0, 12, 12001)
    fast = sum(np.exp(-3 * (t0 + x)) * (t0 + x) ** -3) * 1e-3    # what falls as e^-3t and faster: taken at its value at t0, a small part
    f1 = 2 * H0(t0) * fast + 2 * K1(t0) * fast
    f2 = abs(f1) * 0.5 + 2 * abs(K1(t0) - lim1 / 2) * fast
    matter = 2 * np.array([e2 + 2 * m0[i] + l1[i] + l2[i] + f1 + (i - 1) * f2 for i in range(3)])
    a, b = 12 * force, 16 * matter * copies / 3
    return {"force": a, "matter": b, "all": np.array([a[0] - b[2], a[1] - b[1], a[2] - b[0]])}
