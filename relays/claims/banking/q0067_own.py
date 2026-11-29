#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0067: an own recomputation of the parts of the card its definitions fix, sharing
nothing with the producer's code.
  H (MH5) for k in [-60, 130], f = x^2 + y^2 + z^2 - xyz - k: integer points by solving for z exactly over |x|, |y| <= 200;
    local solvability at each prime p | 6 k (k - 4) (and p <= 50) by Hensel's lemma: a solution mod p^n with a partial
    derivative of p-adic order e and n >= 2e + 1 lifts; for other p the surface is smooth mod p with points.
  U (MH3) the orbit of (3, 3, 3) mod 27 M for M = 1, 2, 4, 8, 16, 5, 7, 11; the neutral (C-orbit sums) and charged q = 1
    (w-twisted sums) sectors of the six-move sum; the unpaired charged degree deg S - deg gcd(p_neutral(2x)/2^d, S),
    modulo two primes p = 1 mod 3 near 2^61.
  O (MH1) the orbit sizes of (3, 3, 3) mod 3^k (k = 3..6) and mod 2^m (m = 1..9).
    python3 relays/claims/banking/q0067_own.py                 the decisive run
    python3 relays/claims/banking/q0067_own.py --plant-skip3   the failing control: the prime 3 left out of the local
                                                               tests, which must add leaves obstructed only at 3
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from collections import deque
from math import isqrt
import flint

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-skip3"]):
    print("usage: no argument, or --plant-skip3"); sys.exit(2)
PLANT = ARGS == ["--plant-skip3"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

# H: integer points and local solvability
B = 200
def has_integer_point(k):
    for x in range(-B, B + 1):
        for y in range(-B, B + 1):
            # z^2 - xy z + (x^2 + y^2 - k) = 0
            disc = (x * y) ** 2 - 4 * (x * x + y * y - k)
            if disc < 0:
                continue
            r = isqrt(disc)
            if r * r == disc and (x * y + r) % 2 == 0:
                return (x, y, (x * y + r) // 2)
    return None

def vp(n, p):
    if n == 0:
        return 99
    e = 0
    while n % p == 0:
        n //= p; e += 1
    return e

def locally_solvable_at(k, p, nmax=None, cap=400000):
    """True when some solution mod p^n satisfies Hensel's condition n >= 2e + 1 (e the least p-adic order of a partial
    derivative at an integer lift); False when the solutions die out mod p^n; None when the search is cut off"""
    nmax = nmax or (12 if p == 2 else 8 if p == 3 else 5)
    f = lambda x, y, z: x * x + y * y + z * z - x * y * z - k
    level = [(x, y, z) for x in range(p) for y in range(p) for z in range(p) if f(x, y, z) % p == 0]
    n = 1
    while True:
        if not level:
            return False
        for (x, y, z) in level:
            ds = [2 * x - y * z, 2 * y - x * z, 2 * z - x * y]
            e = min(vp(d, p) for d in ds)
            need = 2 * e + 1
            if e < n and n >= need:
                return True
        if n >= nmax or len(level) * p ** 3 > cap:
            return None
        m, m2 = p ** n, p ** (n + 1)
        nxt = set()
        for (x, y, z) in level:
            for a in range(p):
                for b in range(p):
                    for c in range(p):
                        X, Y, Z = x + a * m, y + b * m, z + c * m
                        if f(X, Y, Z) % m2 == 0:
                            nxt.add((X, Y, Z))
        level = list(nxt); n += 1

def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % d for d in range(2, int(q ** 0.5) + 1))]
def prime_factors(n):
    n = abs(n); out = set(); d = 2
    while n > 1 and d * d <= n:
        while n % d == 0:
            out.add(d); n //= d
        d += 1
    if n > 1:
        out.add(n)
    return out

failures = []
undecided = []
for k in range(-60, 131):
    if has_integer_point(k):
        continue
    ps = sorted(set(primes_upto(7)) | prime_factors(6 * k * (k - 4)) if k not in (0, 4) else set(primes_upto(7)))
    res = {p: locally_solvable_at(k, p) for p in ps if p < 60 and not (PLANT and p == 3)}
    if any(v is None for v in res.values()):
        undecided.append(k)
    if all(v for v in res.values()):
        failures.append(k)
REC = [-54, -47, -44, -38, -26, -19, -18, -14, -8, -4, 46, 56, 86, 124, 126]
show("H leaves k in [-60, 130] with no integer point (|x|, |y| <= %d) that are locally solvable at every prime dividing "
     "6 k (k - 4) and at 2, 3, 5, 7; undecided by the Hensel test" % B, (failures, undecided), failures == REC and not undecided)

# U: unpaired charged degrees on the mixed towers
PRIMES = [p for p in range(2 ** 61 - 1, 2 ** 61 - 40000, -2) if p % 3 == 1 and flint.fmpz(p).is_prime()][:2]
def orbit(n):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0])
    s = (3 % n, 3 % n, 3 % n); seen = {s}; q = deque([s])
    while q:
        v = q.popleft()
        for f in (L, R, Li, Ri):
            u = f(v)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)
def unpaired(n, p):
    O = orbit(n)
    six = [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
           lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
           lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2])]
    Cm = lambda v: (v[1], v[2], v[0])
    rep, corb = {}, []
    for v in O:
        if v in rep:
            continue
        o = [v, Cm(v), Cm(Cm(v))] if Cm(v) != v else [v]
        for j, u in enumerate(o):
            rep[u] = (len(corb), j)
        corb.append(o)
    three = [i for i, o in enumerate(corb) if len(o) == 3]
    w = next(pow(g, (p - 1) // 3, p) for g in range(2, 50) if pow(g, (p - 1) // 3, p) != 1)
    wi, th = pow(w, p - 2, p), pow(3, p - 2, p)
    inv = {1: 1, 3: th}
    Nm = [[0] * len(corb) for _ in corb]
    for i, o in enumerate(corb):
        for u in o:
            for f in six:
                t, _ = rep[f(u)]
                Nm[t][i] = (Nm[t][i] + inv[len(corb[t])]) % p
    cidx = {i: c for c, i in enumerate(three)}
    Cx = [[0] * len(three) for _ in three]
    for i in three:
        for j, u in enumerate(corb[i]):
            for f in six:
                t, kk = rep[f(u)]
                if len(corb[t]) == 3:
                    Cx[cidx[t]][cidx[i]] = (Cx[cidx[t]][cidx[i]] + pow(wi, j, p) * pow(w, kk, p) * th) % p
    pn = flint.nmod_mat(Nm, p).charpoly(); S = flint.nmod_mat(Cx, p).charpoly()
    d = pn.degree(); co = [int(c) for c in pn.coeffs()]; half = pow(2, p - 2, p)
    sc = flint.nmod_poly([co[i] * pow(2, i, p) * pow(half, d, p) % p for i in range(d + 1)], p)
    return len(O), S.degree() - sc.gcd(S).degree()
Ms = [1, 2, 4, 8, 16, 5, 7, 11]
ud, sizes = [], []
for M in Ms:
    vals = [unpaired(27 * M, p) for p in PRIMES]
    sizes.append(vals[0][0]); ud.append(vals[0][1] if len({v[1] for v in vals}) == 1 else "disagree")
show("U orbits of (3, 3, 3) mod 27 M for M = %s: points; unpaired charged degrees (two primes)" % Ms, (sizes, ud),
     ud == [0, 0, 0, 0, 0, 10, 8, 26])

# O: tower sizes
s3 = {k: len(orbit(3 ** k)) for k in range(3, 7)}
s2 = {m: len(orbit(2 ** m)) for m in range(1, 10)}
show("O orbit sizes mod 3^k (k = 3..6) against 8 * 3^(2k - 4); mod 2^m (m = 1..9), against 4^(m - 1) from m = 3",
     (s3, s2), all(s3[k] == 8 * 3 ** (2 * k - 4) for k in s3) and all(s2[m] == 4 ** (m - 1) for m in s2 if m >= 3))
sys.exit(0 if ok else 1)
