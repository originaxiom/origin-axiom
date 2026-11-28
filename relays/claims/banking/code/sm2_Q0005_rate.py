#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0005 (the six-move sum's largest eigenvalue below 6 on the
largest orbit over the common point, against 2 sqrt(5 + 4 cos(pi/M))). numpy, sympy, python-flint and the standard library.

    python3 relays/claims/banking/code/sm2_Q0005_rate.py            # the five levels
    python3 relays/claims/banking/code/sm2_Q0005_rate.py --control  # M + 1 in place of M: the divisibility must fail

M is read off my own eigenvalue (the card does not give it): theta = arccos((lambda^2/4 - 5)/4), M = pi/theta, required to be
an integer to 1e-9; then the minimal polynomial of 2 sqrt(5 + 4 cos(pi/M)) over Q is tested to divide charpoly(W): exactly
over Z up to 1200 points, modulo three 62-bit primes above.
"""
import math, sys
import numpy as np
import sympy as sp
import flint

CONTROL = "--control" in sys.argv
def maps(N):
    return [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
            lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
            lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]
def largest_orbit(p, k):
    N = p ** k
    a = np.arange(0, N, p, dtype=np.int64)
    X, Y, Z = np.meshgrid(a, a, a, indexing="ij")
    on = (X * X + Y * Y + Z * Z - X * Y * Z) % N == 0
    pts = set(zip(X[on].tolist(), Y[on].tolist(), Z[on].tolist()))
    M = maps(N)[:4]
    best, rest = None, set(pts)
    while rest:
        s = rest.pop(); O = {s}; st = [s]
        while st:
            v = st.pop()
            for m in M:
                u = m(v)
                if u not in O: O.add(u); st.append(u)
        rest -= O
        if best is None or len(O) > len(best): best = O
    return sorted(best), len(pts)
def isp(m):
    if m % 2 == 0: return False
    dd, s = m - 1, 0
    while dd % 2 == 0: dd //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, dd, m)
        if x in (1, m - 1): continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1: break
        else: return False
    return True
PR, q = [], (1 << 62) - 1
while len(PR) < 3:
    q -= 2 if q % 2 else 1
    if isp(q): PR.append(q)
x = sp.symbols("x")
results = []
for p, k in ((3, 3), (3, 4), (5, 3), (7, 3), (5, 4)):
    N = p ** k
    O, npts = largest_orbit(p, k)
    idx = {v: i for i, v in enumerate(O)}; n = len(O)
    rows = [[0] * n for _ in range(n)]
    for v in O:
        for m in maps(N): rows[idx[m(v)]][idx[v]] += 1
    A = np.array(rows, dtype=float)
    assert np.array_equal(A, A.T)
    ev = np.linalg.eigvalsh(A)
    lam = max(e for e in ev if e < 6 - 1e-9)
    theta = math.acos((lam * lam / 4 - 5) / 4)
    Mr = math.pi / theta; M = round(Mr)
    Mt = M + 1 if CONTROL else M
    mp_ = sp.Poly(sp.minimal_polynomial(2 * sp.sqrt(5 + 4 * sp.cos(sp.pi / Mt)), x), x)
    coeffs = [int(c) for c in mp_.all_coeffs()][::-1]
    if n <= 1200:
        how = "exact over Z"
        cp = flint.fmpz_mat(rows).charpoly()
        divides = (cp % flint.fmpz_poly(coeffs)) == 0
    else:
        how = "modulo 3 primes"
        divides = all((flint.nmod_mat(rows, qq).charpoly() % flint.nmod_poly([c % qq for c in coeffs], qq)) == 0 for qq in PR)
    results.append((N, n, lam, Mr, M, mp_.degree(), divides))
    print("   mod %d: %d points over the common point, largest orbit %d; lambda = %.12f, pi/theta = %.10f, M = %d; minimal "
          "polynomial of degree %d %s charpoly(W) (%s)" % (N, npts, n, lam, Mr, Mt, mp_.degree(), "divides" if divides else "does not divide", how))
ints = all(abs(Mr - M) < 1e-9 for _, _, _, Mr, M, _, _ in results)
div = all(d for *_, d in results)
print("DECISIVE: M an integer at all five levels: %s (M = %s)" % (ints, [M for _, _, _, _, M, _, _ in results]))
print("DECISIVE: the minimal polynomial of 2 sqrt(5 + 4 cos(pi/M)) divides charpoly(W) at mod 27, 81, 125, 343, 625: %s" % div)
print("NOT COMPUTED: that M is the same as the four-move formula's (B2011's; not stated on the card)")
ok = ints and div and not CONTROL
print("RESULT: the card's claim %s" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
