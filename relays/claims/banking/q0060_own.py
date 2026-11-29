#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0060: an own recomputation, exact over Q(zeta_15), of the card's scalar and Weil
levels, sharing nothing with the producer's code. Elements of Q(zeta_15) are rational polynomials mod Phi_15 (degree 8),
the Galois element a in (Z/15)^x acting by zeta -> zeta^a. Scalar level: the quadratic Gauss sums g_3, g_5 and
g_15 = g_3 g_5, their squares, and the kernel of the action on them. Weil level, in this seat's normalisation (the one it
used for Q0025, r = 1): L = diag(zeta^(8 j^2)), S = G^-1 (zeta^(a c)) with G = sum_b zeta^(-8 b^2), U_A = L S L^-1 S^-1 for
A = [[2, 1], [1, 1]] = T (S T^-1 S^-1), P = S^2; the parity-even traces tr U_A, tr U_A^2, tr(P U_A), tr(G S); the kernel on
them, and on the non-parity entries of L. The matrix level (B766's chord) and N = 105 are not recomputed.
    python3 relays/claims/banking/q0060_own.py                  the decisive run
    python3 relays/claims/banking/q0060_own.py --plant-g5-sign  the failing control: g_5 built with the character
                                                                (x/5) replaced by 1, which must change the kernel
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from fractions import Fraction
from math import gcd
import sympy

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-g5-sign"]):
    print("usage: no argument, or --plant-g5-sign"); sys.exit(2)
PLANT = ARGS == ["--plant-g5-sign"]
ok = True
def show(label, got, want):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if got != want:
        ok = False

N = 15
X = sympy.symbols("X")
PHI = sympy.Poly(sympy.cyclotomic_poly(N, X), X, domain="QQ")
D = PHI.degree()
def el(poly):
    return sympy.Poly(poly, X, domain="QQ").rem(PHI)
def z(k):
    return el(X ** (k % N))
ZERO, ONE = el(0), el(1)
def mul(a, b): return (a * b).rem(PHI)
def add(a, b): return (a + b).rem(PHI)
def inv(a): return sympy.Poly(sympy.invert(a.as_expr(), PHI.as_expr(), X), X, domain="QQ").rem(PHI)
def sigma(a, k):                              # zeta -> zeta^k
    out = ZERO
    for (e,), c in a.terms():
        out = add(out, el(c * X ** ((e * k) % N)))
    return out
UNITS = [k for k in range(1, N) if gcd(k, N) == 1]
def kernel(values):
    return [k for k in UNITS if all(sigma(v, k) == v for v in values)]

def leg(x, p):
    x %= p
    if x == 0:
        return 0
    return 1 if pow(x, (p - 1) // 2, p) == 1 else -1
g3 = ZERO
for x in range(1, 3):
    g3 = add(g3, el(leg(x, 3) * X ** ((5 * x) % N)))            # zeta_3 = zeta_15^5
g5 = ZERO
for x in range(1, 5):
    g5 = add(g5, el((1 if PLANT else leg(x, 5)) * X ** ((3 * x) % N)))   # zeta_5 = zeta_15^3
g15 = mul(g3, g5)
sq = [mul(g3, g3), mul(g5, g5), mul(g15, g15)]
squares = [sq_.as_expr() for sq_ in sq]
ker_s = kernel([g3, g5, g15])
units_sq = sorted({k * k % N for k in UNITS})
quot = len(UNITS) // len(ker_s)
exp2 = all((k * k) % N in ker_s for k in UNITS)
show("scalar level: g_3^2, g_5^2, g_15^2; the kernel on {g_3, g_5, g_15}; the squares of (Z/15)^x; the quotient's order; "
     "exponent 2", (squares, ker_s, units_sq, quot, exp2), ([-3, 5, -15], [1, 4], [1, 4], 4, True))

# the Weil level
def matmul(A, B):
    n = len(A)
    return [[sum_(mul(A[i][k], B[k][j]) for k in range(n)) for j in range(n)] for i in range(n)]
def sum_(it):
    out = ZERO
    for v in it:
        out = add(out, v)
    return out
inv2 = (N + 1) // 2
Lm = [[z(inv2 * j * j) if i == j else ZERO for j in range(N)] for i in range(N)]
Li = [[z(-inv2 * j * j) if i == j else ZERO for j in range(N)] for i in range(N)]
G = sum_(z(-inv2 * b * b) for b in range(N))
Gi = inv(G)
Sm = [[mul(Gi, z(a * c)) for c in range(N)] for a in range(N)]
# S^-1 = conj(S)^T: entries conj(G)^-1 zeta^(-ac); conj = sigma(., -1)
Gc = sigma(G, N - 1)
Si = [[mul(inv(Gc), z(-a * c)) for c in range(N)] for a in range(N)]
assert all(matmul(Sm, Si)[i][j] == (ONE if i == j else ZERO) for i in range(N) for j in range(N))
UA = matmul(matmul(Lm, Sm), matmul(Li, Si))
UA2 = matmul(UA, UA)
P = matmul(Sm, Sm)
tr = lambda M: sum_(M[i][i] for i in range(N))
obs_even = [tr(UA), tr(UA2), tr(matmul(P, UA)), sum_(z(a * a) for a in range(N))]
ker_w = kernel(obs_even)
ker_np = kernel([Lm[j][j] for j in range(N)])
scal = P[0][0]                                   # S^2 = (N / G^2) x the parity j -> -j
P_is_parity = scal != ZERO and all(P[i][j] == (scal if (i + j) % N == 0 else ZERO) for i in range(N) for j in range(N))
scal_val = scal.as_expr()
show("Weil level (this seat's normalisation): S S^-1 = 1; P = S^2 is a scalar (shown) times the parity j -> -j; the kernel on tr U_A, tr U_A^2, "
     "tr(P U_A), tr(G S); the kernel on L's entries", (True, P_is_parity, scal_val, ker_w, ker_np),
     (True, True, scal_val, [1, 4], [1]))
sys.exit(0 if ok else 1)
