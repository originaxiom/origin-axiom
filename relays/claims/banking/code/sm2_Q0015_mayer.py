#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0015 (Mayer's transfer operator of the Gauss map). mpmath and
the standard library, 60 digits. Gauss-Legendre Nystrom collocation (not Chebyshev), the sum over n <= 40 done directly and the
tail n > 40 exactly: the Lagrange basis in monomials, sum_{n > 40} (x + n)^(-2s-k) = zeta(2s + k, x + 41).

    python3 relays/claims/banking/code/sm2_Q0015_mayer.py            # the card's checks
    python3 relays/claims/banking/code/sm2_Q0015_mayer.py --control  # the weight (x + n)^(-3s): lambda_1(1) must leave 1
"""
import sys
import mpmath as mp

mp.mp.dps = 60
CONTROL = "--control" in sys.argv
EXP = 3 if CONTROL else 2
def gl_nodes(n):
    xs = []
    for i in range(1, n + 1):
        x = mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
        for _ in range(100):
            p0, p1 = mp.mpf(1), x
            for k in range(2, n + 1): p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp; x -= dx
            if abs(dx) < mp.mpf(10) ** (-mp.mp.dps + 5): break
        xs.append((x + 1) / 2)
    return sorted(xs)
def operator(s, n, N0=40):
    xs = gl_nodes(n)
    V = mp.matrix(n, n)
    for i in range(n):
        for k in range(n): V[i, k] = xs[i] ** k
    A = V ** -1                                     # column j: the monomial coefficients of the j-th Lagrange basis polynomial
    def lag(j, y):
        out = mp.mpf(1)
        for m in range(n):
            if m != j: out *= (y - xs[m]) / (xs[j] - xs[m])
        return out
    M = mp.matrix(n, n)
    for i in range(n):
        x = xs[i]
        hz = [mp.zeta(EXP * s + k, x + N0 + 1) for k in range(n)]
        for j in range(n):
            direct = mp.fsum((x + m) ** (-EXP * s) * lag(j, 1 / (x + m)) for m in range(1, N0 + 1))
            tail = mp.fsum(A[k, j] * hz[k] for k in range(n))
            M[i, j] = direct + tail
    return M
def eigs(s, n):
    ev = mp.eig(operator(s, n), left=False, right=False)
    return sorted(ev, key=lambda z: -abs(z))
l1 = {}
for n in (32, 40):
    e = eigs(mp.mpf(1), n)
    l1[n] = (e[0], e[1])
print("DECISIVE: lambda_1(1) - 1 = %s (32 nodes), %s (40 nodes)" % (mp.nstr(mp.re(l1[32][0]) - 1, 3), mp.nstr(mp.re(l1[40][0]) - 1, 3)))
gkw = mp.mpf("-0.30366300289873265859744812190155623")
print("DECISIVE: lambda_2(1) = %s; against the Gauss-Kuzmin-Wirsing constant: %s" % (mp.nstr(mp.re(l1[40][1]), 25), mp.nstr(mp.re(l1[40][1]) - gkw, 3)))
grid = [mp.mpf(80 + 5 * k) / 100 for k in range(9)]
vals = [mp.re(eigs(s, 32)[0]) - 1 for s in grid]
signs = [1 if v > mp.mpf(10) ** -25 else (-1 if v < -mp.mpf(10) ** -25 else 0) for v in vals]
changes = sum(1 for a, b in zip([x for x in signs if x], [x for x in signs if x][1:]) if a != b)
print("   lambda_1 - 1 on s = 0.80..1.20: %s" % [mp.nstr(v, 6) for v in vals])
print("DECISIVE: sign changes of lambda_1 - 1 on the grid: %d (zero at s = 1: %s)" % (changes, signs[4] == 0))
h = mp.mpf(10) ** -12
der = (mp.log(mp.re(eigs(1 + h, 32)[0])) - mp.log(mp.re(eigs(1 - h, 32)[0]))) / (2 * h)
lyap = mp.pi ** 2 / (6 * mp.log(2))
print("DECISIVE: d log lambda_1/ds at 1 = %s; against -pi^2/(6 log 2): %s" % (mp.nstr(der, 15), mp.nstr(der + lyap, 3)))
ok = abs(mp.re(l1[40][0]) - 1) < mp.mpf(10) ** -25 and abs(mp.re(l1[40][1]) - gkw) < mp.mpf(10) ** -20 and changes == 1 \
     and abs(der + lyap) < mp.mpf(10) ** -8
print("RESULT: the card's claim %s" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
