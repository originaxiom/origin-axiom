"""ONE_WAY.md: three sorts of waves on an evenly curved history join in one way at most, and what happens when two of the same sort change places.
A sort is (s, r): least spin s, second number r; or (0, c) with c between 0 and 1, written as ("c", c), a wave without spin that dies off slowly.
1. by recursion on the spins, for every triple of sorts below: how many ways, and the sign under the exchange.      python3 one_way.py
2. the weight on three points of the sphere at the edge: random motions leave it alone; its sign under the exchange.
3. the first numbers of that weight, by a sum over points drawn at random, against those of the recursion.
As it stands spins up to 2 and one cut, one to two minutes; --all: spins up to 3 and two cuts, about five.
--control: the first shift of each sort spoiled by one in a hundred. Then no way may be left, and the program ends with 1."""
import os, sys, itertools
os.environ.setdefault("OMP_NUM_THREADS", "2")
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, sqrt
import numpy as np
CONTROL = "--control" in sys.argv[1:]
ALL = "--all" in sys.argv[1:]
H = F(1, 2)


@lru_cache(None)
def three(j1, j2, j3, m1, m2, m3):
    """the state of three spins that no turn changes (Racah's sum), exact but for the last root"""
    if m1 + m2 + m3 != 0 or abs(m1) > j1 or abs(m2) > j2 or abs(m3) > j3 or not abs(j1 - j2) <= j3 <= j1 + j2: return 0.
    f = lambda x: factorial(int(x)); S = F(0)
    for k in range(int(max(0, j2 - j3 - m1, j1 - j3 + m2)), int(min(j1 + j2 - j3, j1 - m1, j2 + m2)) + 1):
        S += F((-1) ** k, f(k) * f(j1 + j2 - j3 - k) * f(j1 - m1 - k) * f(j2 + m2 - k) * f(j3 - j2 + m1 + k) * f(j3 - j1 - m2 + k))
    R = F(f(j1 + j2 - j3) * f(j1 - j2 + j3) * f(-j1 + j2 + j3), f(j1 + j2 + j3 + 1)) * f(j1 + m1) * f(j1 - m1) * f(j2 + m2) * f(j2 - m2) * f(j3 + m3) * f(j3 - m3)
    return (-1) ** int(j1 - j2 - m3) * float(S) * sqrt(R)


def shift(sort):
    """how a shift along the third direction moves a wave of the sort from spin j to j - 1 and leaves some of it at j"""
    if sort[0] == "c": s, c2, sr = F(0), sort[1] ** 2, 0.
    else: s, c2, sr = F(sort[0]), -float(sort[1]) ** 2, float(sort[0]) * sort[1]
    def C(j):
        if j <= s: return 0
        v = 1j / float(j) * sqrt(float(j * j - s * s) * (float(j * j) - c2) / float(4 * j * j - 1))
        return v * (1.01 if CONTROL and j == s + 1 else 1)
    return s, C, lambda j: -sr / float(j * (j + 1)) if j > 0 else 0.


def ways(sorts, extra):
    """unknown: one number for every three spins; every shift must give nothing. Counted on the spins that lie two below the cut"""
    s, C, A = zip(*[shift(x) for x in sorts]); rng = np.random.default_rng(5)
    tri = [t for t in itertools.product(*[[a + k for k in range(extra + 1)] for a in s]) if abs(t[0] - t[1]) <= t[2] <= t[0] + t[1]]; ix = {t: i for i, t in enumerate(tri)}; rows = []
    for t in itertools.product(*[[a + k for k in range(extra)] for a in s]):
        ms = [(m1, m2, -m1 - m2) for m1 in [-t[0] + k for k in range(int(2 * t[0]) + 1)] for m2 in [-t[1] + k for k in range(int(2 * t[1]) + 1)] if abs(m1 + m2) <= t[2]]
        if len(ms) > 9: ms = [ms[i] for i in rng.choice(len(ms), 9, replace=False)]
        for m in ms:
            r = np.zeros(len(tri), complex)
            for i in range(3):
                for d in (-1, 0, 1):
                    q = tuple(t[k] + (d if k == i else 0) for k in range(3))
                    if q not in ix or abs(m[i]) > q[i]: continue
                    j, mi = t[i], float(m[i]); v = C[i](j) * sqrt(max(float(j * j) - mi * mi, 0)) if d < 0 else -A[i](j) * mi if d == 0 else -C[i](j + 1) * sqrt(float((j + 1) ** 2) - mi * mi)
                    r[ix[q]] += v * three(*q, *m)
            if np.abs(r).max() > 1e-13: rows.append(r / np.abs(r).max())
    u, d, v = np.linalg.svd(np.array(rows)); d = np.concatenate([d, np.zeros(len(tri) - len(d))]); N = v[d < 1e-9].conj().T
    low = [i for t, i in ix.items() if all(t[k] <= s[k] + extra - 2 for k in range(3))]
    if not low: return None, None, ix, 0.                                    # no three spins that low can be joined: nothing to count on
    if not N.shape[1]: return 0, None, ix, 0.
    w = np.linalg.svd(N[low], full_matrices=False); k = int(np.sum(w[1] > 1e-7)); gap = max([x for x in w[1] if x <= 1e-7], default=0.)
    return k, (N @ w[2][0].conj() if k else None), ix, gap


def exchange(sorts, sol, ix, extra):
    """what the one way is multiplied by when the first two change places"""
    s = shift(sorts[0])[0], shift(sorts[2])[0]; r = []
    for t, i in ix.items():
        if t[0] <= s[0] + extra - 2 and t[1] <= s[0] + extra - 2 and t[2] <= s[1] + extra - 2 and abs(sol[i]) > 1e-6: r.append((-1) ** int(sum(t)) * sol[ix[(t[1], t[0], t[2])]] / sol[i])
    return (np.mean(r), np.max(np.abs(np.array(r) - np.mean(r)))) if r else (None, None)


def ends(sort):
    """a and b of f(z) dz^a dzbar^b"""
    return ((1 + sort[1]) / 2, (1 + sort[1]) / 2) if sort[0] == "c" else ((1 + 1j * sort[1] + float(sort[0])) / 2, (1 + 1j * sort[1] - float(sort[0])) / 2)


def weight(sorts, u):
    """the weight on three points of the sphere, u[i] a pair of numbers for each; a power for each pair of points"""
    h = [(1 - a, 1 - b) for a, b in map(ends, sorts)]; T = 1.
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        x = u[i][0] * u[j][1] - u[i][1] * u[j][0]; al = h[i][0] + h[j][0] - h[k][0]; be = h[i][1] + h[j][1] - h[k][1]; n = int(round((al - be).real)); T = T * np.abs(x) ** (-(al + be)) * (x / np.abs(x)) ** (-n)
    return T


def spins(j, s, u):
    """the 2j + 1 waves of spin j on the sphere, for a sort of least spin s, each of size one; index j + m"""
    p, q = int(j - s), int(j + s); f = lambda x: factorial(int(x)); a, b, c, d = u[0], u[1], -np.conj(u[1]), np.conj(u[0]); out = [0.] * int(2 * j + 1)
    for k in range(p + 1):
        for l in range(q + 1): out[k + l] = out[k + l] + (f(p) // (f(k) * f(p - k))) * (f(q) // (f(l) * f(q - l))) * a ** k * b ** (p - k) * c ** l * d ** (q - l)
    return [x * sqrt(f(i) * f(2 * j - i) * float(2 * j + 1) / (f(p) * f(q))) for i, x in enumerate(out)]


def from_the_weight(sorts, triples, n=6000000, seed=1):
    """the numbers of the weight on given spins: third point at the pole, the two others drawn where the weight is large"""
    rng = np.random.default_rng(seed); s = [shift(x)[0] for x in sorts]; out = np.zeros((len(triples), 2), complex); sq = np.zeros(len(triples)); parts = 12; n //= parts; res = []
    for _ in range(parts):
        def near(v, k):
            x = rng.random(k); ph = np.exp(2j * np.pi * rng.random(k)); y = np.sqrt(1 - x * x); return np.array([y * v[0] - ph * x * np.conj(v[1]), y * v[1] + ph * x * np.conj(v[0])])
        e = np.array([np.ones(n), np.zeros(n)], complex); kind = rng.integers(0, 3, n); a = near(e, n); b1 = near(e, n); b2 = near(a, n); c = near(b1, n)
        u1 = np.where(kind == 2, c, a); u2 = np.where(kind == 0, b1, np.where(kind == 1, b2, b1)); g = lambda v, w: np.abs(v[0] * w[1] - v[1] * w[0]); s1, s2, s12 = g(u1, e), g(u2, e), g(u1, u2)
        dens = (1 / (s1 * s2) + 1 / (s1 * s12) + 1 / (s2 * s12)) / 3; W = weight(sorts, (u1, u2, e)) / dens; row = []
        for t in triples:
            P = [spins(t[i], s[i], v) for i, v in enumerate((u1, u2, e[:, :1]))]; val = 0.
            for i3, x3 in enumerate(P[2]):
                if abs(x3[0]) < 1e-12: continue
                for i1 in range(len(P[0])):
                    m1, m3 = t[0] - i1, t[2] - i3; i2 = t[1] + m1 + m3
                    if 0 <= i2 < len(P[1]): val = val + three(*t, m1, -m1 - m3, m3) * P[0][i1] * P[1][int(i2)] * x3[0]
            row.append(np.mean(W * val))
        res.append(row)
    res = np.array(res); return res.mean(0), res.std(0) / sqrt(parts)


name = lambda x: "(%s %g)" % (x[0] if x[0] == "c" else str(x[0]), x[1])
if __name__ == "__main__":
    bad = 0
    print("1. BY RECURSION")
    second = (0., .83, -1.37); sorts = [(k * H, r) for k in range(7 if ALL else 5) for r in second if not (k == 0 and r < 0)] + [("c", .45)]
    if CONTROL: sorts = [(F(1), 0.), (F(2), 0.), (F(1), .83)]
    sp = lambda x: F(0) if x[0] == "c" else F(x[0]); T = [t for t in itertools.combinations_with_replacement(sorts, 3) if sum(map(sp, t)).denominator == 1]; many = {}; worst = 0; signs = {}; off = 0
    for t in T:
        for extra in ((3, 4) if ALL else (3, 4, 5) if CONTROL else (4,)):
            k, sol, ix, gap = ways(t, extra); many[(extra, k)] = many.get((extra, k), 0) + 1; worst = max(worst, gap)
            if k not in (None, 1): bad += 1
            if k == 1 and extra == 4:
                for p in {(0, 1, 2), (0, 2, 1), (1, 2, 0)}:
                    if t[p[0]] == t[p[1]]:
                        q = (t[p[0]], t[p[1]], t[p[2]]); k2, s2, i2, _ = (k, sol, ix, 0) if p == (0, 1, 2) else ways(q, extra); e, sc = exchange(q, s2, i2, extra)
                        rule = (-1) ** int(2 * sp(q[0]) - sp(q[2])); ok = e is not None and abs(e - rule) < 1e-6 and sc < 1e-6; signs[ok] = signs.get(ok, 0) + 1
                        if not ok: bad += 1; off += 1; print("   sign:", " ".join(map(name, q)), "found", e, "rule", rule) if off < 6 else None
    print("   %d sorts, %d triples whose spins add up to a whole number" % (len(sorts), len(T)))
    for (extra, k), n in sorted(many.items(), key=str): print("   cut %d above the least: %s for %d triples" % (extra, "nothing to count on" if k is None else "%d way%s" % (k, "" if k == 1 else "s"), n))
    print("   what was taken as nought was at most %.0e; exchange of two of the same sort: the sign (-1)^(2 s - s3) in %d cases, another in %d" % (worst, signs.get(True, 0), signs.get(False, 0)))
    for q in (((F(2), 0.), (F(2), 0.), (F(1), 0.)), ((F(1), 0.), (F(1), 0.), (F(2), 0.)), ((F(1), 0.),) * 3, ((F(2), 0.),) * 3, ((F(3, 2), .83), (F(3, 2), .83), (F(1), 0.)), ((H, .83), (H, .83), (F(1), 0.))):
        k, sol, ix, _ = ways(q, 4); print("     %-32s ways %d, exchange %s" % (" ".join(map(name, q)), k, "%+.6f" % exchange(q, sol, ix, 4)[0].real if k else "-"))
    if CONTROL: print("CONTROL: %d of the checks fail, as they must" % bad); sys.exit(1 if bad else 0)
    print("2. THE WEIGHT ON THREE POINTS")
    rng = np.random.default_rng(3); w1 = w2 = 0; n = 0
    for t in T:
        z = [np.array([1., rng.normal() + 1j * rng.normal()]) for _ in range(3)]; M = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); M = M / np.sqrt(np.linalg.det(M)); w1 = max(w1, abs(weight(t, [M @ x for x in z]) / weight(t, z) - 1)); n += 1
        if t[0] == t[1]: w2 = max(w2, abs(weight(t, [z[1], z[0], z[2]]) / weight(t, z) - (-1) ** int(2 * sp(t[0]) - sp(t[2]))))
    print("   %d triples: a random motion changes the weight by at most %.0e; under the exchange it has the sign of the rule to %.0e" % (n, w1, w2)); bad += w1 > 1e-8 or w2 > 1e-8
    print("3. THE FIRST NUMBERS: size of each, in proportion to the first; weight against recursion")
    for t in (((F(2), 0.), (F(2), 0.), (F(1), 0.)), ((F(1), 0.), (F(1), 0.), (F(2), 0.)), ((F(1), .83), (F(2), -1.37), (F(1), 0.)), ((H, .83), (F(3, 2), 0.), (F(1), -1.37))):
        k, sol, ix, _ = ways(t, 5); s = [sp(x) for x in t]; top = max(abs(sol[i]) for q, i in ix.items() if all(q[a] <= s[a] + 1 for a in range(3))); tr = [q for q, i in ix.items() if all(q[a] <= s[a] + 1 for a in range(3))]; tr.sort(key=lambda q: -abs(sol[ix[q]])); v, er = from_the_weight(t, tr)
        r = [abs(sol[ix[q]]) / abs(sol[ix[tr[0]]]) for q in tr]; w = [abs(x) / abs(v[0]) for x in v]; e = [x / abs(v[0]) for x in er]; print("   " + " ".join(map(name, t)))
        for q, a, b, c in zip(tr, r, w, e): print("      spins %-14s recursion %.4f   weight %.4f +- %.4f" % (" ".join(map(str, q)), a, b, c)); bad += abs(a - b) > 5 * c + .003
    print("ALL AS EXPECTED" if not bad else "%d NOT AS EXPECTED" % bad)
