"""sm3's Leg(5), even Weil blocks and level-5 functions for Q0114, from the card's definitions (mpmath)."""
import mpmath as mp

LINES = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
LEG = {1: 1, 4: 1, 2: -1, 3: -1}


def normalise(v):
    x, y = v[0] % 5, v[1] % 5
    s = x if x else y
    inv = pow(s, -1, 5)
    return (x * inv % 5, y * inv % 5), s


def rho_leg(M):
    a, b, c, d = M
    R = mp.zeros(6, 6)
    for j, (x, y) in enumerate(LINES):
        l, s = normalise((a * x + b * y, c * x + d * y))
        R[LINES.index(l), j] = LEG[s]
    return R


def mul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return ((a * e + b * g) % 5, (a * f + b * h) % 5, (c * e + d * g) % 5, (c * f + d * h) % 5)


def psl_elements():
    T, S = (1, 1, 0, 1), (0, 4, 1, 0)
    one = (1, 0, 0, 1)
    seen, todo = {one}, [one]
    while todo:
        g = todo.pop()
        for s in (T, S):
            n = mul(g, s)
            if n not in seen:
                seen.add(n)
                todo.append(n)
    psl = {}
    for g in seen:
        neg = tuple((-x) % 5 for x in g)
        psl[min(g, neg)] = g
    return list(psl.values())


def inv(A):
    a, b, c, d = A
    return (d % 5, (-b) % 5, (-c) % 5, a % 5)


def class_sum(L):
    els = psl_elements()
    key = lambda g: min(g, tuple((-x) % 5 for x in g))
    cls = {key(mul(mul(g, L), inv(g))) for g in els}
    K = mp.zeros(6, 6)
    for g in cls:
        K += rho_leg(g)
    return K, len(cls), len(els)


def weil_even(r):
    z = mp.exp(2j * mp.pi / 5)
    G = sum(z ** (-3 * r * b * b) for b in range(5))
    Lf = mp.zeros(5, 5)
    Sf = mp.zeros(5, 5)
    for j in range(5):
        Lf[j, j] = z ** (3 * r * j * j)
        for c in range(5):
            Sf[j, c] = z ** (r * j * c) / G
    B = mp.zeros(5, 3)
    B[0, 0] = 1
    B[1, 1] = B[4, 1] = 1 / mp.sqrt(2)
    B[2, 2] = B[3, 2] = 1 / mp.sqrt(2)
    return B.H * Lf * B, B.H * Sf * B


def ws_H(L, Sinv):
    R = Sinv * L.H * Sinv.H
    C3 = Sinv.H * L.H
    Wp = mp.zeros(L.rows, L.rows)
    for k in range(3):
        Wp += C3 ** k * L * mp.inverse(C3 ** k)
    return R, C3, Wp + Wp.H, -1j * (Wp - Wp.H)


def ws_leg(L, R):
    Com = L * R.T
    WL = mp.zeros(6, 6)
    WR = mp.zeros(6, 6)
    for k in range(3):
        WL += Com ** k * L * mp.inverse(Com ** k)
        WR += Com ** k * R * mp.inverse(Com ** k)
    return Com, WL + WR, 1j * (WL - WR)


# ---------- level-5 functions
def wp(z, tau):
    q = mp.exp(2j * mp.pi * tau)
    u = mp.exp(2j * mp.pi * z)
    s = u / (1 - u) ** 2
    n = 1
    eps = mp.mpf(10) ** (-mp.mp.dps - 5)
    while True:
        qn = q ** n
        t = qn * u / (1 - qn * u) ** 2 + qn / u / (1 - qn / u) ** 2 - 2 * qn / (1 - qn) ** 2
        s += t
        if abs(qn) < eps:
            break
        n += 1
    return (2j * mp.pi) ** 2 * (s + mp.mpf(1) / 12)


def siegel_abs_log(a1, a2, tau):
    a1, a2 = a1 - mp.floor(a1), a2 - mp.floor(a2)
    q = mp.exp(2j * mp.pi * tau)
    z = a1 * tau + a2
    qz = mp.exp(2j * mp.pi * z)
    B2 = a1 * a1 - a1 + mp.mpf(1) / 6
    lg = B2 / 2 * mp.log(abs(q)) + mp.log(abs(1 - qz))
    n = 1
    eps = mp.mpf(10) ** (-mp.mp.dps - 5)
    while True:
        qn = q ** n
        lg += mp.log(abs(1 - qn * qz)) + mp.log(abs(1 - qn / qz))
        if abs(qn) < eps:
            break
        n += 1
    return lg


def F(kind, a, b, tau):
    if kind == "wp":
        return wp(a * tau + b, tau)
    return -siegel_abs_log(a, b, tau)


def vvec(kind, tau):
    out = []
    for (x, y) in LINES:
        f1 = F(kind, mp.mpf(x) / 5, mp.mpf(y) / 5, tau)
        f2 = F(kind, mp.mpf(2 * x % 5) / 5, mp.mpf(2 * y % 5) / 5, tau)
        out.append((f1 - f2) / mp.sqrt(2))
    return mp.matrix(out)
