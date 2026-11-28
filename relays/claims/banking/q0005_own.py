#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0005: an own recomputation, sharing nothing with the producer's code, by another
route than dividing the characteristic polynomial. On the largest orbit (under L, R and their inverses) of the points over
the common point mod p^k (every coordinate 0 mod p, on the cusp's leaf): W the six-move sum; the value
2 sqrt(5 + 4 cos(pi/M)) and its minimal polynomial m, the factor of Res_t(m_c(t), x^2 - 20 - 16 t) vanishing at it (sympy);
the multiplicity as dim ker m(W) / deg m, the rank of the integer matrix m(W) taken exactly over Z (python-flint) to 1 176
points and modulo three primes near 2^62 at 3 000 points; the largest eigenvalue below 6 by numpy's symmetric solver.
    python3 relays/claims/banking/q0005_own.py                  the decisive run
    python3 relays/claims/banking/q0005_own.py --plant-m-off    the failing control: M + 2 in place of M, whose value
                                                                must not be an eigenvalue
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
from collections import deque
import numpy as np
import sympy
import flint

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-m-off"]):
    print("usage: no argument, or --plant-m-off"); sys.exit(2)
PLANT = ARGS == ["--plant-m-off"]
ok = True
def show(label, got, good):
    global ok
    print(("DECISIVE: %s %s" % (label, got)).rstrip())
    if not good:
        ok = False


def orbit(start, n):
    mv = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
          lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]))
    seen = {start}; q = deque([start])
    while q:
        v = q.popleft()
        for f in mv:
            u = f(v)
            if u not in seen:
                seen.add(u); q.append(u)
    return seen


def largest_over_common(p, k):
    n = p ** k
    r = range(0, n, p)
    pts = {(x, y, z) for x in r for y in r for z in r if (x * x + y * y + z * z - x * y * z) % n == 0}
    best = set()
    while pts:
        o = orbit(min(pts), n); pts -= o
        if len(o) > len(best):
            best = o
    return sorted(best), n


def six_sum(pts, n):
    ix = {v: i for i, v in enumerate(pts)}
    moves = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
             lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
             lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]))
    W = np.zeros((len(pts), len(pts)), dtype=np.int64)
    for v in pts:
        for f in moves:
            W[ix[f(v)], ix[v]] += 1
    return W


def minpoly_of_value(M):
    t, x = sympy.symbols("t x")
    mc = sympy.minimal_polynomial(sympy.cos(sympy.pi / M), t)
    res = sympy.resultant(mc, x ** 2 - 20 - 16 * t, t)
    val = 2 * sympy.sqrt(5 + 4 * sympy.cos(sympy.pi / M))
    for fac, _ in sympy.factor_list(res, x)[1]:
        if abs(sympy.N(fac.subs(x, val), 50)) < 1e-40:
            return sympy.Poly(fac, x), float(sympy.N(val, 30))
    return None, float(sympy.N(val, 30))


def poly_at_int(coeffs, W, mat):
    """Horner: coeffs from the leading one, W an integer matrix in the ring of `mat`"""
    n = W.nrows()
    out = mat(n, n)
    I = mat(n, n)
    for i in range(n):
        I[i, i] = 1
    for c in coeffs:
        out = out * W + I * int(c)
    return out

PR = [p for p in range(2 ** 62 - 1, 2 ** 62 - 4000, -2) if flint.fmpz(p).is_prime()][:3]
LEVELS = [(3, 3, 3, 72, 2), (3, 4, 9, 648, 2), (5, 3, 5, 120, 2), (7, 3, 7, 1176, 6), (5, 4, 25, 3000, None)]
for p, k, M, size, mult in LEVELS:
    Mu = M + 2 if PLANT else M
    pts, n = largest_over_common(p, k)
    W = six_sum(pts, n)
    sym = bool((W == W.T).all())
    ev = np.linalg.eigvalsh(W.astype(float))
    below = ev[ev < 6 - 1e-9].max()
    m, val = minpoly_of_value(Mu)
    coeffs = [int(c) for c in m.all_coeffs()]
    deg = len(coeffs) - 1
    if len(pts) <= 1176:
        A = poly_at_int(coeffs, flint.fmpz_mat(W.tolist()), flint.fmpz_mat)
        nul = len(pts) - A.rank()
        mults = nul / deg
        good = mults == mult
        how = "over Z"
    else:
        nuls = []
        for q in PR:
            A = poly_at_int(coeffs, flint.nmod_mat(W.tolist(), q), lambda a, b: flint.nmod_mat(a, b, q))
            nuls.append(len(pts) - A.rank())
        mults = [x / deg for x in nuls]
        good = all(x >= 1 and x == int(x) for x in mults) and len(set(mults)) == 1
        how = "modulo three primes near 2^62"
    show("mod %d (M = %d): points %d, W symmetric %s; largest eigenvalue below 6 %.15f against 2 sqrt(5 + 4 cos(pi/M)) "
         "%.15f; m of degree %d; dim ker m(W) / deg m %s %s"
         % (n, Mu, len(pts), sym, below, val, deg, how, mults),
         "", len(pts) == size and sym and abs(below - val) < 1e-12 and good)
sys.exit(0 if ok else 1)
