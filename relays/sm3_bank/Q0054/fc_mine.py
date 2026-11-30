"""sm3's own frame C (mpmath), from definitions on the record (B1919's F_u, B1945) and as written out on card Q0095's
definitions. Nothing here is read from any script; the frame is checked against main's published numbers by
validate_mine.py before it is used. tau the modulus, v = (a, b) the point (a multiplies tau), L the end.
"""
import mpmath as mp

SECTORS = {"up": (1, -4), "down": (1, 2), "lep": (-3, 6)}
SHIFT = {"1": (mp.mpf(1) / 2, mp.mpf(1) / 2), "i": (mp.mpf(1) / 2, 0), "j": (0, mp.mpf(1) / 2), "k": (0, 0)}


def M2(a, b, c, d):
    return mp.matrix([[a, b], [c, d]])


def units():
    I = mp.mpc(0, 1)
    qi = M2(I, 0, 0, -I)
    qj = M2(0, 1, -1, 0)
    qk = qi * qj
    eye = M2(1, 0, 0, 1)
    ed = {"1": qj / 2, "i": (I / 2) * M2(0, 1, 1, 0), "j": -eye / 2, "k": -qi / 2}
    return qi, qj, qk, ed


def nome(t):
    return mp.exp(mp.mpc(0, 1) * mp.pi * t)


def eta(t):
    q = nome(t)
    # eta = q^(1/12) prod (1 - q^(2n)), q = e^(i pi t); use the q-Pochhammer-free product with a safe cutoff
    return mp.exp(mp.mpc(0, 1) * mp.pi * t / 12) * mp.qp(q ** 2)


def theta_char(u, v, t):
    q = nome(t)
    I = mp.mpc(0, 1)
    return mp.exp(I * mp.pi * u * u * t + 2 * I * mp.pi * u * v) * mp.jtheta(3, mp.pi * (u * t + v), q)


def theta2(t):
    """theta_2(0 | t) = 2 e^(i pi t/4) sum_(n >= 0) q^(n(n+1)), q = e^(i pi t): the analytic branch of q^(1/4)
    (mpmath's jtheta(2, 0, q) takes the principal fourth root of q, which jumps when Re t crosses an odd integer)"""
    q = nome(t)
    s, n = mp.mpf(0), 0
    eps = mp.mpf(10) ** (-mp.mp.dps - 5)
    while True:
        term = q ** (n * (n + 1))
        s += term
        if abs(term) < eps and n > 2:
            break
        n += 1
    return 2 * mp.exp(mp.mpc(0, 1) * mp.pi * t / 4) * s


def higgs(t):
    qi, qj, qk, _ = units()
    q = nome(t)
    t2, t3, t4 = theta2(t), mp.jtheta(3, 0, q), mp.jtheta(4, 0, q)
    e3 = eta(t) ** 3
    I = mp.mpc(0, 1)
    return (-(t2 ** 2 * (t3 ** 4 + t4 ** 4)) * qi + t4 ** 2 * (t2 ** 4 + t3 ** 4) * qj
            + I * t3 ** 2 * (t2 ** 4 - t4 ** 4) * qk) / (24 * e3)


def frac(x):
    return x - mp.floor(x)


def red_half(x):
    """reduce to [-1/2, 1/2)"""
    return x - mp.floor(x + mp.mpf(1) / 2)


def is_int(x, tol):
    return abs(x - mp.nint(x)) < tol


def F_u(u1, u2, t):
    """B1919: constant term at s = 1 of sum over (m, n) in u + Z^2 of y^s |m t + n|^(-2s), pole pi/(s-1) removed.
    Fourier expansion derived here: Poisson in n, Hurwitz zetas in m, the Bessel series in closed form at s = 1."""
    x, y = mp.re(t), mp.im(t)
    tol = mp.mpf(10) ** (-(mp.mp.dps - 5))
    if is_int(u1, tol):
        c0 = 2 * mp.euler
        m0 = (mp.pi ** 2 * y / 3) if is_int(u2, tol) else y * (mp.zeta(2, frac(u2)) + mp.zeta(2, 1 - frac(u2)))
    else:
        a = frac(u1)
        c0 = -mp.digamma(a) - mp.digamma(1 - a)
        m0 = 0
    val = mp.pi * (c0 - 2 * mp.log(2) - mp.log(y)) + m0
    # double sum over m in u1 + Z, m != 0
    base = u1 - mp.floor(u1)
    eps = mp.mpf(10) ** (-mp.mp.dps)
    s = mp.mpf(0)
    for sign in (1, -1):
        k = 0
        while True:
            m = (base + k) if sign == 1 else (base - 1 - k)
            k += 1
            if abs(m) < tol:
                continue
            w = mp.exp(-2 * mp.pi * abs(m) * y + 2 * mp.pi * mp.mpc(0, 1) * (u2 + m * x))
            term = (mp.pi / abs(m)) * 2 * mp.re(w / (1 - w))
            s += term
            if abs(w) < eps:
                break
    return val + s


def a0(al, be, t):
    """2 pi i alpha + theta_1'(z)/theta_1(z), z = alpha t + beta, theta_1 in the variable of period 1"""
    q = nome(t)
    z = al * t + be
    return 2 * mp.pi * mp.mpc(0, 1) * al + mp.pi * mp.jtheta(1, mp.pi * z, q, 1) / mp.jtheta(1, mp.pi * z, q)


def coupling(t, v, L, sector, reading="S", S=None):
    qi, qj, qk, ed = units()
    qL, qR = SECTORS[sector]
    a, b = v
    x0, x1, y0, y1 = qL * a, 2 * qL * b, qR * a, 2 * qR * b
    ap, am = x0 + y0, x0 - y0
    bp, bm = (x1 + y1) / 2, (x1 - y1) / 2
    I = mp.mpc(0, 1)
    eph = mp.exp(-2 * mp.pi * I * x0)
    kap = {"1": -I * eph, "i": mp.mpc(-1), "j": -eph, "k": I}
    t1p = 2 * mp.pi * eta(t) ** 3
    tol = mp.mpf(10) ** (-(mp.mp.dps - 5))
    MW = mp.matrix(2, 2)
    for s in ("1", "i", "j", "k"):
        d1, d2 = SHIFT[s]
        cs = (ap + d1, bp + d2)
        ds = (am + d1, bm + d2)
        half = lambda c: is_int(c[0] - mp.mpf(1) / 2, tol) and is_int(c[1] - mp.mpf(1) / 2, tol)
        if half(cs) or half(ds):
            continue
        r = kap[s] * theta_char(cs[0], cs[1], t) * theta_char(ds[0], ds[1], t) / t1p
        al, be = red_half(cs[0] - mp.mpf(1) / 2), red_half(cs[1] - mp.mpf(1) / 2)
        C = F_u(al, be, t) + mp.pi * mp.log(mp.im(t)) - 2 * mp.pi * (mp.euler + mp.log(mp.pi)) \
            - mp.pi * abs(a0(al, be, t)) ** 2 * mp.exp(-2 * L)
        n2 = 2 * mp.pi * L + C
        if n2 <= 0:
            continue
        MW += mp.sqrt(n2) * r * ed[s]
    if S is None:
        S = higgs(t)
    if reading == "S~":
        S = S.T                      # B1945 section 3b's mixing patterns are reproduced with this reading
    B = (qj, qi, qk)
    Y = mp.matrix(3, 3)
    for ia in range(3):
        for ib in range(3):
            G = B[ia].T * qj * S * B[ib]
            P = G.T * MW
            Y[ia, ib] = P[0, 0] + P[1, 1]
    return mp.sqrt(mp.im(t)) * Y


def svd_sorted(Y):
    """ascending singular values and the left singular vectors as columns in that order"""
    U, Sv, Vh = mp.svd_c(Y)
    idx = sorted(range(3), key=lambda k: Sv[k])
    s = [Sv[k] for k in idx]
    Us = mp.matrix(3, 3)
    for jn, k in enumerate(idx):
        for i in range(3):
            Us[i, jn] = U[i, k]
    return s, Us


def invariants(t, v, L, readings=("S", "S", "S")):
    S = higgs(t)
    out = {}
    Us = {}
    for sec, rd in zip(("up", "down", "lep"), readings):
        s, U = svd_sorted(coupling(t, v, L, sec, rd, S))
        out[sec] = (s[0] / s[2], s[1] / s[2])
        Us[sec] = U
    V = Us["up"].H * Us["down"]
    out["V"] = [[abs(V[i, j]) for j in range(3)] for i in range(3)]
    return out


def flat(inv):
    vals = []
    for sec in ("up", "down", "lep"):
        vals += list(inv[sec])
    for row in inv["V"]:
        vals += row
    return vals


def act(g, t, v, L):
    a, b, c, d = g
    t2 = (a * t + b) / (c * t + d)
    det = a * d - b * c
    # v g^-1 for the row vector v = (v1, v2); g^-1 = [[d, -b], [-c, a]] / det
    v1, v2 = v
    w = ((v1 * d - v2 * c) / det, (-v1 * b + v2 * a) / det)
    w = (w[0] - mp.floor(w[0]), w[1] - mp.floor(w[1]))
    return t2, w, L + mp.log(abs(c * t + d))
