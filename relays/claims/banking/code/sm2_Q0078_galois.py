#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0078 (the refiling of Q0060). The Galois action u in (Z/15)^x on the card's parity-even observables
(Gauss sums and B446's quantised cat map at zeta_u), the Weyl-chord traces, the Hecke count, Sym^2(A_4 B_4) against Sym^2(B_4 A_4) over
Z[omega]/(15), and the F_2-ranks of the sign vectors at N = 15 and 105. numpy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0078_galois.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0078_galois.py --control  # a Weyl-chord trace added to the parity-even set: the kernel must shrink
"""
import cmath, math, sys
import numpy as np
CONTROL = "--control" in sys.argv
N = 15
units = [u for u in range(1, N) if math.gcd(u, N) == 1]
leg = lambda a, p: 0 if a % p == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)
def obs(u):
    z = cmath.exp(2j * math.pi * u / N)
    g3 = sum(leg(a, 3) * z ** (5 * a) for a in (1, 2)); g5 = sum(leg(b, 5) * z ** (3 * b) for b in (1, 2, 3, 4))
    J = np.arange(N)
    UT = np.diag([z ** (8 * j * j % N) for j in J])
    US = np.array([[z ** (-j * k % N) for k in J] for j in J]) / math.sqrt(N)
    USi = np.array([[z ** (j * k % N) for k in J] for j in J]) / math.sqrt(N)
    UL = USi @ np.linalg.inv(UT) @ US; UA = UT @ UL; P = US @ US
    W = lambda p0, q0: np.array([[(z ** ((8 * p0 * q0 + q0 * j) % N) if k == (j - p0) % N else 0) for k in J] for j in J])
    even = [g3, g5, g3 * g5, np.trace(UA), np.trace(UA @ UA), np.trace(P @ UA), math.sqrt(N) * np.trace(US)]
    chords = [np.trace(W(1, 0) @ UA), np.trace(W(0, 1) @ UA)]
    return even + (chords[:1] if CONTROL else []), chords, (g3, g5, g3 * g5), P
O = {u: obs(u) for u in units}
same = lambda a, b: all(abs(x - y) < 1e-9 for x, y in zip(a, b))
kern = [u for u in units if same(O[u][0], O[1][0])]
quot = len(units) // len(kern)
exp2 = all(((u * u) % N) in kern for u in units)
kch = [u for u in units if same(O[u][1], O[1][1])]
Pok = all(abs(O[1][3][j, k] - (1 if (j + k) % N == 0 else 0)) < 1e-9 for j in range(N) for k in range(N))
hecke = sum(1 for a in range(N) for b in range(N) if ((a + 2 * b) * (a + b) - b * b) % N == 1)
print("DECISIVE: N = 15: P_15 = U_S^2 is the parity j + k = 0: %s; kernel of u on the parity-even observables %s, quotient of order %d, "
      "of exponent 2: %s; kernel on the two Weyl-chord traces %s; Hecke count %d" % (Pok, kern, quot, exp2, kch, hecke))
ok = Pok and kern == [1, 4] and quot == 4 and exp2 and kch == [1] and hecke == 40

# Z[omega]/(15): p + q omega as (p, q), omega^2 = -1 - omega
add = lambda a, b: ((a[0] + b[0]) % N, (a[1] + b[1]) % N)
mul = lambda a, b: ((a[0] * b[0] - a[1] * b[1]) % N, (a[0] * b[1] + a[1] * b[0] - a[1] * b[1]) % N)
sc = lambda k, a: ((k * a[0]) % N, (k * a[1]) % N)
neg = lambda a: sc(-1, a)
def mm(A, B):
    n = len(A); return [[(lambda t: t)(sum_(mul(A[i][k], B[k][j]) for k in range(n))) for j in range(n)] for i in range(n)]
def sum_(it):
    s = (0, 0)
    for x in it: s = add(s, x)
    return s
one, zero, om = (1, 0), (0, 0), (0, 1)
A4 = [[one, one], [zero, one]]; B4 = [[one, zero], [neg(om), one]]
def sym2(M):
    (a, b), (c, d) = M
    return [[mul(a, a), sc(2, mul(a, b)), mul(b, b)], [mul(a, c), add(mul(a, d), mul(b, c)), mul(b, d)], [mul(c, c), sc(2, mul(c, d)), mul(d, d)]]
S1, S2 = sym2(mm(A4, B4)), sym2(mm(B4, A4))
tr = lambda M: sum_(M[i][i] for i in range(len(M)))
def pw(M, k):
    R_ = M
    for _ in range(k - 1): R_ = mm(R_, M)
    return R_
trs = [tr(pw(S1, k)) == tr(pw(S2, k)) for k in (1, 2, 3)]
nz = sum(1 for i in range(3) for j in range(3) if add(S1[i][j], neg(S2[i][j])) != (0, 0))
# sign vectors over F_2: (s_u(g_3), s_u(g_5), s_u(g_15), s_theta), theta acting as (+1, +1, +1, -1)
def rank2(rows):
    rows = [r[:] for r in rows]; r = 0
    for c in range(len(rows[0])):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c]: rows[i] = [(x + y) % 2 for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
vec = []
for u in units:
    s = [round((O[u][2][i] / O[1][2][i]).real) for i in range(3)]
    vec.append([0 if t == 1 else 1 for t in s] + [0])
vec.append([0, 0, 0, 1])
rk = rank2(vec)
print("DECISIVE: Z[omega]/(15): tr Sym^2(A_4 B_4)^k = tr Sym^2(B_4 A_4)^k for k = 1, 2, 3: %s; M_chord has %d of 9 entries non-zero; "
      "F_2-rank of the sign vectors with theta %d (group of order %d)" % (trs, nz, rk, 2 ** rk))
ok &= all(trs) and nz == 6 and rk == 3
u105 = [u for u in range(1, 105) if math.gcd(u, 105) == 1]
r3 = rank2([[0 if leg(u, p) == 1 else 1 for p in (3, 5, 7)] for u in u105])
r2 = rank2([[0 if leg(u, 3) == 1 else 1, 0 if leg(u, 5) * leg(u, 7) == 1 else 1] for u in u105])
print("DECISIVE: N = 105: %d units; F_2-rank of ((u/3), (u/5), (u/7)) %d, of ((u/3), (u/5)(u/7)) %d" % (len(u105), r3, r2))
ok &= len(u105) == 48 and r3 == 3 and r2 == 2
print("RESULT: %s" % ("the faithful group is (Z/2)^2 on the parity-even moments and (Z/2)^3 with the reversal or at N = 105" if ok
                      else "the claim does not come out"))
sys.exit(0 if ok and not CONTROL else 1)
