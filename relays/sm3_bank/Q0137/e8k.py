"""card Q0137: the two-register peripheral kernels of E_8's 248 = 120 + 128 over Spin(13) x Spin(3) (sm3, stdlib)"""
from collections import Counter
from itertools import product

P = 5


def fmul(x, y):                       # F_25 = F_5[d]/(d^2 - 2), x = (a, b) for a + b d
    return ((x[0] * y[0] + 2 * x[1] * y[1]) % P, (x[0] * y[1] + x[1] * y[0]) % P)


def tr(x):
    return (2 * x[0]) % P


F25 = [(a, b) for a in range(P) for b in range(P)]
NZ = [x for x in F25 if x != (0, 0)]


def pairs():
    seen, out = set(), []
    for x in NZ:
        if x not in seen:
            mx = ((-x[0]) % P, (-x[1]) % P)
            seen |= {x, mx}
            out.append(x)
    return out                         # 12 representatives of {+-x}


PAIRS = pairs()


def iunit():
    return next(x for x in NZ if fmul(x, x) == ((-1) % P, 0))


def bases():
    return [(v1, v2) for v1 in NZ for v2 in NZ if (v1[0] * v2[1] - v1[1] * v2[0]) % P != 0]


def weil_weights(v1, v2):
    """the 12 pairs' weights in (Z/5)^2, and the 6 planes (x with i x)"""
    w = {x: (tr(fmul(fmul((2, 0), v1), fmul(x, x))), tr(fmul(fmul((2, 0), v2), fmul(x, x)))) for x in PAIRS}
    i = iunit()
    planes, used = [], set()
    for x in PAIRS:
        if x in used:
            continue
        y = fmul(i, x)
        y = y if y in w else ((-y[0]) % P, (-y[1]) % P)
        used |= {x, y}
        planes.append(w[x])
        assert w[y] == ((-w[x][0]) % P, (-w[x][1]) % P)
    assert len(planes) == 6
    return [w[x] for x in PAIRS], planes


def spin64(planes):
    out = []
    for eps in product((1, -1), repeat=6):
        out.append(tuple(sum(e * 4 * ((3 * pl[t]) % 5) for e, pl in zip(eps, planes)) % 20 for t in range(2)))
    return out


def bd5_pairs():
    """the 160 commuting pairs: (kind, data, group type) with kind C10 (a1, e1, a2, e2) or C4 (a, p1, p2)"""
    out = []
    for a1, e1, a2, e2 in product(range(5), range(2), range(5), range(2)):
        n = (5 if (a1 or a2) else 1) * (2 if (e1 or e2) else 1)
        out.append(("C10", (a1, e1, a2, e2), n))
    for a in range(5):
        for p1, p2 in product(range(4), repeat=2):
            if p1 % 2 == 0 and p2 % 2 == 0:
                continue
            out.append(("C4", (a, p1, p2), 4))
    return out


def reg_weights(kind, data, signs):
    """per generator t: Spin(3) weights (2) and SO(3) weights (3), as pairs in (Z/20)^2"""
    if kind == "C10":
        a1, e1, a2, e2 = data
        s2 = [((4 * a1 + 10 * e1) % 20, (4 * a2 + 10 * e2) % 20), ((-4 * a1 + 10 * e1) % 20, (-4 * a2 + 10 * e2) % 20)]
        s3 = [(0, 0), ((8 * a1) % 20, (8 * a2) % 20), ((-8 * a1) % 20, (-8 * a2) % 20)]
    else:
        _, p1, p2 = data
        s2 = [((5 * p1) % 20, (5 * p2) % 20), ((15 * p1) % 20, (15 * p2) % 20)]
        s3 = [(0, 0), ((10 * p1) % 20, (10 * p2) % 20), ((10 * p1) % 20, (10 * p2) % 20)]
    sh = tuple(0 if s == 1 else 10 for s in signs)
    s2 = [((u + sh[0]) % 20, (v + sh[1]) % 20) for u, v in s2]
    return s2, s3


SPINS = [(0, 0), (0, 10), (10, 0), (10, 10)]


def kernels(v1, v2, kind, data, signs):
    w12, planes = weil_weights(v1, v2)
    w64 = spin64(planes)
    s2, s3 = reg_weights(kind, data, signs)
    sixteen = [(0, 0)] + [((4 * a) % 20, (4 * b) % 20) for a, b in w12] + s3
    w120 = [((sixteen[i][0] + sixteen[j][0]) % 20, (sixteen[i][1] + sixteen[j][1]) % 20)
            for i in range(16) for j in range(i + 1, 16)]
    w128 = [((x[0] + y[0]) % 20, (x[1] + y[1]) % 20) for x in w64 for y in s2]
    c120, c128 = Counter(w120), Counter(w128)
    return {s: (c120[s], c128[s]) for s in SPINS}


def beta(data):
    _, p1, p2 = data
    return (p1 % 2, p2 % 2)


def v0_of(b):
    return next(v for v in ((1, 0), (0, 1), (1, 1)) if (v[0] * b[0] + v[1] * b[1]) % 2 == 0)


def law(v1, v2):
    """over the 160 pairs and the 3 non-trivial alpha_Z: (C_4 <-> k_128 = 0 on all four), and for C_4 the alpha/beta law"""
    bad, n = [], 0
    for kind, data, order in bd5_pairs():
        for signs in ((1, -1), (-1, 1), (-1, -1)):
            n += 1
            k = kernels(v1, v2, kind, data, signs)
            silent = all(k[s][1] == 0 for s in SPINS)
            if silent != (order == 4):
                bad.append(("C4 iff", kind, data, signs))
            if order != 4:
                continue
            b = beta(data)
            al = tuple(0 if s == 1 else 1 for s in signs)
            v0 = v0_of(b)
            anti = [s for s in SPINS if ((s[0] // 10) * v0[0] + (s[1] // 10) * v0[1]) % 2 == 1]
            sel = [(al[0] * 10, al[1] * 10)] + anti
            zero248 = all(k[s] == (0, 0) for s in sel)
            if zero248 != (al != b):
                bad.append(("alpha/beta", kind, data, signs))
            if al == b:
                if [k[s][0] for s in [(0, 0), (b[0] * 10, b[1] * 10)] + anti] != [8, 4, 0, 0]:
                    bad.append(("k120", kind, data, signs))
            if k[(0, 0)] != (8, 0):
                bad.append(("(8, 0) at sigma 0", kind, data, signs))
    return n, bad


def transform(g, v1, v2, kind, data, signs):
    a, b, c, d = g
    lin = lambda x, y, s, t: (((s * x[0] + t * y[0]) % P), ((s * x[1] + t * y[1]) % P))
    w1, w2 = lin(v1, v2, a, b), lin(v1, v2, c, d)
    if kind == "C10":
        a1, e1, a2, e2 = data
        nd = ((a * a1 + b * a2) % 5, (a * e1 + b * e2) % 2, (c * a1 + d * a2) % 5, (c * e1 + d * e2) % 2)
    else:
        x, p1, p2 = data
        nd = (x, (a * p1 + b * p2) % 4, (c * p1 + d * p2) % 4)
    s1, s2 = signs
    ns = (s1 ** (a % 2) * s2 ** (b % 2), s1 ** (c % 2) * s2 ** (d % 2))
    return w1, w2, kind, nd, ns


MATS = [(1, 1, 0, 1), (0, -1, 1, 0), (1, -1, 0, 1), (0, 1, -1, 0), (1, 0, 1, 1), (2, 1, 1, 1), (1, 2, 0, 1), (0, -1, 1, 1),
        (1, 1, 1, 2), (3, 2, 1, 1), (2, 3, 1, 2), (1, 0, -1, 1)]


def invariance(v1, v2):
    bad, n = 0, 0
    for g in MATS:
        a, b, c, d = g
        for kind, data, order in bd5_pairs():
            for signs in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                k = kernels(v1, v2, kind, data, signs)
                w1, w2, kd, nd, ns = transform(g, v1, v2, kind, data, signs)
                k2 = kernels(w1, w2, kd, nd, ns)
                tsig = lambda s: ((a * s[0] + b * s[1]) % 20, (c * s[0] + d * s[1]) % 20)
                n += 1
                if any(k[s] != k2[tsig(s)] for s in SPINS):
                    bad += 1
    return n, bad
