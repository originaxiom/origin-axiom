#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0078: an own recomputation from the card's definitions, sharing nothing with the
producer's code. Galois elements are compared through their values: for u in (Z/N)^x every observable is rebuilt with
zeta_u = exp(2 pi i u / N) and set beside its value at u = 1 (agreement to 1e-9 on numbers of size <= 15^3).
  K N = 15: the kernel of u on (g_3, g_5, g_15, tr U_A, tr U_A^2, tr(P_15 U_A), sqrt(15) tr U_S), and on the single Weyl
    chords (tr(W(1,0) U_A), tr(W(0,1) U_A)); the quotient's order and exponent; P_15 = U_S^2 as the parity.
  H |{(a, b) mod 15 : (a + 2b)(a + b) - b^2 = 1}|.
  M over Z[omega]/(15): Sym^2(A_4 B_4) against Sym^2(B_4 A_4): traces of the first three powers, non-zero entries of the
    difference; the sign vectors over (Z/15)^x x <theta> and their F_2-rank.
  O N = 105: the Galois signs of g_3, g_5, g_7 for the 48 units against the Legendre symbols; the F_2-ranks.
    python3 relays/claims/banking/q0078_own.py                  the decisive run
    python3 relays/claims/banking/q0078_own.py --plant-trivial5 the failing control: g_5's character replaced by the
                                                                trivial one, which must drop the sign vectors' F_2-rank
                                                                to 2 (the kernel itself stays {1, 4}: the Weil traces
                                                                still carry sqrt 5)
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from math import gcd
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-trivial5"]):
    print("usage: no argument, or --plant-trivial5"); sys.exit(2)
PLANT = ARGS == ["--plant-trivial5"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

N = 15
UNITS = [u for u in range(1, N) if gcd(u, N) == 1]
def observables(u):
    z = np.exp(2j * np.pi * u / N)
    g3 = sum(legendre(a, 3) * z ** (5 * a) for a in (1, 2))
    g5 = sum((1 if PLANT else legendre(b, 5)) * z ** (3 * b) for b in (1, 2, 3, 4))
    j = np.arange(N)
    UT = np.diag(z ** ((8 * j * j) % N))
    US = z ** ((-np.outer(j, j)) % N) / np.sqrt(N)
    USi = z ** ((np.outer(j, j)) % N) / np.sqrt(N)
    UL = USi @ np.linalg.inv(UT) @ US
    UA = UT @ UL
    P = US @ US
    def W(p0, q0):
        M = np.zeros((N, N), dtype=complex)
        for jj in range(N):
            M[jj, (jj - p0) % N] = z ** ((8 * p0 * q0 + q0 * jj) % N)
        return M
    even = [g3, g5, g3 * g5, np.trace(UA), np.trace(UA @ UA), np.trace(P @ UA), np.sqrt(N) * np.trace(US)]
    chords = [np.trace(W(1, 0) @ UA), np.trace(W(0, 1) @ UA)]
    parity = np.allclose(P, np.array([[1.0 if (a + b) % N == 0 else 0.0 for b in range(N)] for a in range(N)]))
    return np.array(even), np.array(chords), parity, (g3 * g3, g5 * g5, (g3 * g5) ** 2)

base_e, base_c, par, sq = observables(1)
ker_e = [u for u in UNITS if np.abs(observables(u)[0] - base_e).max() < 1e-9]
ker_c = [u for u in UNITS if np.abs(observables(u)[1] - base_c).max() < 1e-9]
def exponent_of_quotient(ker):
    for e in (1, 2, 3, 4, 8):
        if all(pow(u, e, N) in ker for u in UNITS):
            return e
exp2 = exponent_of_quotient(ker_e)
show("K N = 15: g_3^2, g_5^2, g_15^2; P_15 = U_S^2 is the parity; the kernel on the parity-even observables, the quotient's "
     "order and exponent; the kernel on the single Weyl chords",
     ([complex(round(x.real, 9), round(x.imag, 9)) for x in sq], par, ker_e, len(UNITS) // len(ker_e), exp2, ker_c),
     ker_e == [1, 4] and len(UNITS) // len(ker_e) == 4 and exp2 == 2 and ker_c == [1] and par)

hecke = sum(1 for a in range(N) for b in range(N) if ((a + 2 * b) * (a + b) - b * b) % N == 1)
show("H |{(a, b) mod 15 : (a + 2b)(a + b) - b^2 = 1}|", hecke, hecke == 40)

# Z[omega]/(15): p + q omega as (p, q), omega^2 = -1 - omega
def zm(x, y):
    a, b = x; c, d = y
    return ((a * c - b * d) % N, (a * d + b * c - b * d) % N)
def za(*xs):
    return (sum(x[0] for x in xs) % N, sum(x[1] for x in xs) % N)
def zs(k, x):
    return ((k * x[0]) % N, (k * x[1]) % N)
def matmul(A, B):
    n, m, r = len(A), len(B), len(B[0])
    return [[za(*[zm(A[i][k], B[k][j]) for k in range(m)]) for j in range(r)] for i in range(n)]
ONE, ZERO, OM = (1, 0), (0, 0), (0, 1)
A4 = [[ONE, ONE], [ZERO, ONE]]
B4 = [[ONE, ZERO], [zs(-1, OM), ONE]]
def sym2(X):
    (a, b), (c, d) = X
    return [[zm(a, a), zs(2, zm(a, b)), zm(b, b)],
            [zm(a, c), za(zm(a, d), zm(b, c)), zm(b, d)],
            [zm(c, c), zs(2, zm(c, d)), zm(d, d)]]
S_ab, S_ba = sym2(matmul(A4, B4)), sym2(matmul(B4, A4))
def tr(X):
    return za(*[X[i][i] for i in range(len(X))])
def power(X, k):
    Y = X
    for _ in range(k - 1):
        Y = matmul(Y, X)
    return Y
traces = [(tr(power(S_ab, k)), tr(power(S_ba, k))) for k in (1, 2, 3)]
diff = [[za(S_ab[i][j], zs(-1, S_ba[i][j])) for j in range(3)] for i in range(3)]
nonzero = sum(1 for row in diff for x in row if x != (0, 0))
# sign vectors over (Z/15)^x x <theta>: Galois signs read off the Gauss sums' values; theta negates M_chord only
gal = []
for u in UNITS:
    e, _, _, _ = observables(u)
    gal.append(tuple(int(round((e[i] / base_e[i]).real)) for i in range(3)))
rows = []
for s in gal:
    for th in (1, -1):
        rows.append([0 if x == 1 else 1 for x in s] + [0 if th == 1 else 1])
def f2_rank(rows):
    rows = [list(r) for r in rows]; rank = 0; ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(rank, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][c]:
                rows[i] = [(x + y) % 2 for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank
rk = f2_rank(rows)
show("M Z[omega]/(15): (tr Sym^2(A_4 B_4)^k, tr Sym^2(B_4 A_4)^k) for k = 1, 2, 3 as (p, q) = p + q omega; non-zero entries "
     "of M_chord; F_2-rank of the sign vectors (s_u(g_3), s_u(g_5), s_u(g_15), s_theta) and the group's order",
     (traces, nonzero, rk, 2 ** rk), all(a == b for a, b in traces) and nonzero == 6 and rk == 3)

N2 = 105
U105 = [u for u in range(1, N2) if gcd(u, N2) == 1]
def gauss105(p, u):
    z = np.exp(2j * np.pi * u / N2)
    return sum(legendre(a, p) * z ** ((N2 // p) * a) for a in range(1, p))
signs, legend_ok = [], True
for u in U105:
    s = tuple(int(round((gauss105(p, u) / gauss105(p, 1)).real)) for p in (3, 5, 7))
    legend_ok &= s == tuple(legendre(u, p) for p in (3, 5, 7))
    signs.append(s)
r3 = f2_rank([[0 if x == 1 else 1 for x in s] for s in signs])
r2 = f2_rank([[0 if s[0] == 1 else 1, 0 if s[1] * s[2] == 1 else 1] for s in signs])
show("O N = 105: units; Galois signs of (g_3, g_5, g_7) equal to the Legendre symbols; F_2-rank of ((u/3), (u/5), (u/7)) "
     "and of ((u/3), (u/5)(u/7))", (len(U105), legend_ok, r3, r2), len(U105) == 48 and legend_ok and r3 == 3 and r2 == 2)
sys.exit(0 if ok else 1)
