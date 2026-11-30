"""sm3's Ray-Singer pieces for Q0074, from the card's definitions (mpmath; a float twin for the domain search)."""
from fractions import Fraction as Fr
from math import gcd
import cmath
import math
import mpmath as mp

SM15 = ((6, 1), (3, -4), (3, 2), (2, -3), (1, 6))
UNW5 = ((1, 1), (1, -4), (1, 2), (1, -3), (1, 6))
FUND = ((1, 1),)
J12 = (1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14)


def pairs(N):
    seen, out = set(), []
    for i in range(N):
        for j in range(N):
            v = (Fr(i, N), Fr(j, N))
            d1, d2 = v[0].denominator, v[1].denominator
            if d1 * d2 // gcd(d1, d2) != N:
                continue
            key = min(v, ((-v[0]) % 1, (-v[1]) % 1))
            if key not in seen:
                seen.add(key)
                out.append(key)
    return out


def fibre(v, N=30):
    j = int(v[0] * N) % N
    return min(j, N - j)


def chords():
    P = pairs(30)
    out = {j: [v for v in P if fibre(v) == j] for j in range(16)}
    return P, out


def theta_char(u, v, t):
    q = mp.exp(1j * mp.pi * t)
    return mp.exp(1j * mp.pi * u * u * t + 2j * mp.pi * u * v) * mp.jtheta(3, mp.pi * (u * t + v), q)


def eta(t):
    q = mp.exp(1j * mp.pi * t)
    return mp.exp(1j * mp.pi * t / 12) * mp.qp(q ** 2)


def F_RS(a, b, t):
    """a, b as Fractions or mpf"""
    a = mp.mpf(a.numerator) / a.denominator if isinstance(a, Fr) else a
    b = mp.mpf(b.numerator) / b.denominator if isinstance(b, Fr) else b
    return -2 * mp.log(abs(theta_char(mp.mpf(1) / 2 - a, mp.mpf(1) / 2 - b, t) / eta(t)))


def V(w, chord, t, sign=1):
    tot = mp.mpf(0)
    for (a, b) in chord:
        for n, q in w:
            tot += n * F_RS((q * a) % 1, (q * b) % 1, t)
    return sign * tot / len(chord)


def B2(x):
    return x * x - x + Fr(1, 6)


def slope(w, j):
    return sum(n * B2(Fr(q * j, 30) % 1) for n, q in w)


# ---------- a float twin, for the search over the domain only
def theta_char_f(u, v, t, nmax=12):
    s = 0j
    for n in range(-nmax, nmax + 1):
        s += cmath.exp(1j * math.pi * (n + u) ** 2 * t + 2j * math.pi * (n + u) * v)
    return s


def eta_f(t, nmax=40):
    q2 = cmath.exp(2j * math.pi * t)
    p = 1 + 0j
    for n in range(1, nmax):
        p *= 1 - q2 ** n
    return cmath.exp(1j * math.pi * t / 12) * p


def V_f(w, chord, t, sign=1):
    e = abs(eta_f(t))
    tot = 0.0
    for (a, b) in chord:
        for n, q in w:
            u = 0.5 - float((q * a) % 1)
            vv = 0.5 - float((q * b) % 1)
            tot += n * (-2 * math.log(abs(theta_char_f(u, vv, t)) / e))
    return sign * tot / len(chord)
