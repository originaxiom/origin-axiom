"""card Q0131: lines of (Q/Z)^2 / +-1 of order <= 12, T-cusps, unit closure, the listed features (sm3)"""
from fractions import Fraction as Fr
from math import gcd
import itertools


def canon(v):
    a, b = v[0] % 1, v[1] % 1
    return min((a, b), ((-a) % 1, (-b) % 1))


def order(v):
    d1, d2 = v[0].denominator, v[1].denominator
    return d1 * d2 // gcd(d1, d2)


def lines(nmax=12):
    out = set()
    for N in range(1, nmax + 1):
        for i in range(N):
            for j in range(N):
                v = canon((Fr(i, N), Fr(j, N)))
                if order(v) == N:
                    out.add(v)
    return sorted(out)


def T(v, col=False):
    a, b = v
    return canon((a - b, b) if col else (a, b - a))


def cusp(v, col=False):
    out, w = {v}, T(v, col)
    while w not in out:
        out.add(w)
        w = T(w, col)
    return out


def units(N):
    return [u for u in range(1, N + 1) if gcd(u, N) == 1] if N > 1 else [1]


def scale(u, v):
    return canon((u * v[0], u * v[1]))


def unit_closure(S):
    out = set(S)
    for v in S:
        out |= {scale(u, v) for u in units(order(v))}
    return out


def ppart(v, p):
    N = order(v)
    pk = 1
    while N % (pk * p) == 0:
        pk *= p
    m = N // pk
    e = next(e for e in range(N if N > 1 else 1) if e % pk == 1 % pk and e % m == 0) if N > 1 else 0
    return canon((e * v[0], e * v[1]))


ACT = {canon((Fr(k, 5), Fr(2 * k, 5))) for k in range(1, 5)}
FEATURES = {
    "order 10": lambda v: order(v) == 10,
    "5 | order": lambda v: order(v) % 5 == 0,
    "3a in (1/5)Z/Z minus 0": lambda v: (3 * v[0]) % 1 != 0 and ((3 * v[0]) % 1 * 5).denominator == 1,
    "den(a) = 5": lambda v: v[0].denominator == 5,
    "den(b) in {2, 10}": lambda v: v[1].denominator in (2, 10),
    "2-part = (0, 1/2)": lambda v: ppart(v, 2) == (Fr(0), Fr(1, 2)),
    "2-part != 0": lambda v: ppart(v, 2) != (Fr(0), Fr(0)),
    "5-part != 0": lambda v: ppart(v, 5) != (Fr(0), Fr(0)),
    "5-part on the act line": lambda v: ppart(v, 5) in ACT,
}
