#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0102's checkable parts: the group-ring identity in Q[<C, sigma>] = Q[S_3]; the 2-tower orbits and their
groups; O_5's sectors and its unhalved charged roots; Weil(5, 1)'s split and the tensor sector dimensions with [26, 23, 23]; the condition
number of J_Theta(omega) and the nome powers. numpy, sympy, mpmath, the standard library.

    python3 relays/claims/banking/code/sm2_Q0102_ring.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0102_ring.py --control  # X = C sigma C^-1 in place of C sigma C: the ring identity must fail
"""
import cmath, math, sys
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
ok = {}
# ---- Q[S_3]: elements as permutation tuples, sums as Counters with Fraction coefficients
comp = lambda a, b: tuple(a[b[i]] for i in range(3))           # a o b
C = (1, 2, 0); s = (1, 0, 2); e = (0, 1, 2)
inv = lambda a: tuple(sorted(range(3), key=lambda i: a[i]))
def mul(A, B):
    out = Counter()
    for x, a in A.items():
        for y, b in B.items(): out[comp(x, y)] += a * b
    return Counter({k: v for k, v in out.items() if v})
def add(*Ts):
    out = Counter()
    for T in Ts:
        for k, v in T.items(): out[k] += v
    return Counter({k: v for k, v in out.items() if v})
el = lambda g, c=Fr(1): Counter({g: c})
C2 = comp(C, C)
R, Lm = comp(s, C), comp(s, C2)
X = comp(comp(C, s), inv(C)) if CONTROL else comp(comp(C, s), C)
Wp = add(el(Lm), el(X), el(inv(R))); Wm = add(el(R), el(inv(Lm)), el(inv(X)))
W6 = add(Wp, Wm)
P0 = add(el(e, Fr(1, 3)), el(C, Fr(1, 3)), el(C2, Fr(1, 3)))
rhs = add(mul(mul(P0, el(s, Fr(9))), P0), *[el(comp(comp(c, s), inv(c)), Fr(-1)) for c in (e, C, C2)])
ring = W6 == rhs
pw = mul(mul(P0, Wp), P0); pm = mul(mul(P0, Wm), P0); ps = mul(mul(P0, el(s, Fr(3))), P0)
print("DECISIVE: in Q[<C, sigma>]: W_6 = 9 Pi_0 sigma Pi_0 - sum_r C^r sigma C^-r: %s; Pi_0 W_+ Pi_0 = 3 Pi_0 sigma Pi_0 = Pi_0 W_- Pi_0: %s"
      % (ring, pw == ps == pm))
ok["ring"] = ring and pw == ps == pm
# ---- the 2-tower
def orbit(N):
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
         lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]))
    s0 = tuple(3 % N for _ in range(3)); O = {s0}; st = [s0]
    while st:
        v = st.pop()
        for h in f:
            u = h(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    return O, [ix[f[0](v)] for v in O], [ix[f[1](v)] for v in O]
two = {}
for N in (2, 4, 8, 16):
    O, pL, pR = orbit(N)
    G = PermutationGroup([Permutation(pL), Permutation(pR)])
    two[N] = (len(O), sum(1 for v in O if v[0] == v[1] == v[2]), G.order())
print("DECISIVE: (|O_N|, |Fix C|, |<L, R>|) for N = 2, 4, 8, 16: %s" % two)
ok["two"] = [two[N][0] for N in (2, 4, 8, 16)] == [4, 4, 16, 64] and two[2][1] == 1 and two[4][1] == 1 and two[2][2] == 12 and two[4][2] == 12
# ---- O_5
O, pL, pR = orbit(5); n = len(O); ix = {v: i for i, v in enumerate(O)}
mv = [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % 5), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % 5),
      lambda v: (v[0], (v[0] * v[1] - v[2]) % 5, v[1]), lambda v: ((v[0] * v[1] - v[2]) % 5, v[1], v[0]),
      lambda v: (v[1], (v[1] * v[2] - v[0]) % 5, v[2]), lambda v: ((v[0] * v[2] - v[1]) % 5, v[0], v[2])]
W = np.zeros((n, n))
for v in O:
    for h in mv: W[ix[h(v)], ix[v]] += 1
Cm = np.zeros((n, n))
for v in O: Cm[ix[(v[1], v[2], v[0])], ix[v]] = 1
w3 = cmath.exp(2j * math.pi / 3)
ce, cv = np.linalg.eig(Cm)
sec = {}
for q in range(3):
    idx = [i for i in range(n) if abs(ce[i] - w3 ** q) < 1e-6]
    Q, _ = np.linalg.qr(cv[:, idx]); H = Q.conj().T @ W @ Q
    sec[q] = np.linalg.eigvalsh((H + H.conj().T) / 2) / (2 if q == 0 else 1)
dims5 = [len(sec[q]) for q in range(3)]
r6 = lambda x: round(float(x), 6) + 0.0
common = Counter(r6(x) for x in sec[0]) & Counter(r6(x) for x in sec[1])
print("DECISIVE: O_5: %d points, sector dims %s; charged roots shared with the halved neutral sector: %d of %d" % (n, dims5, sum(common.values()), dims5[1]))
ok["O5"] = n == 40 and dims5 == [14, 13, 13] and sum(common.values()) == 0
# ---- Weil(5, 1)
z = cmath.exp(2j * math.pi / 5)
G5 = sum(z ** (-3 * b * b % 5) for b in range(5))
L5 = np.diag([z ** (3 * j * j % 5) for j in range(5)]); S5 = np.array([[z ** (a * c % 5) for c in range(5)] for a in range(5)]) / G5
C5 = S5.conj().T @ L5.conj().T
S2 = S5 @ S5
Pinv = np.array([[1 if (a + c) % 5 == 0 else 0 for c in range(5)] for a in range(5)])
charges = {}
for sgn in (1, -1):
    Pb = (np.eye(5) + sgn * S2) / 2
    w_, V_ = np.linalg.eigh((Pb + Pb.conj().T) / 2); B = V_[:, w_ > 0.5]
    Cb = B.conj().T @ C5 @ B
    tr = [np.trace(np.linalg.matrix_power(Cb, a)) for a in range(3)]
    charges[sgn] = [round(((tr[0] + w3 ** (-q) * tr[1] + w3 ** (-2 * q) * tr[2]) / 3).real) for q in range(3)]
conv = lambda a, b: [sum(a[i] * b[(q - i) % 3] for i in range(3)) for q in range(3)]
act = [26, 23, 23]
print("DECISIVE: Weil(5, 1): S_5^2 = P_inv %s, tr S_5^2 = %.6f, C_5^3 = I %s; C_5-charge multiplicities on the +1 and -1 blocks of S_5^2: %s, %s; "
      "[26, 23, 23] tensored: %s and %s" % (np.allclose(S2, Pinv), np.trace(S2).real, np.allclose(np.linalg.matrix_power(C5, 3), np.eye(5)),
      charges[1], charges[-1], conv(act, charges[1]), conv(act, charges[-1])))
ok["weil5"] = np.allclose(S2, Pinv) and abs(np.trace(S2) - 1) < 1e-12 and charges[1] == [1, 1, 1] and charges[-1] == [0, 1, 1] \
              and conv(act, charges[1]) == [72, 72, 72] and conv(act, charges[-1]) == [46, 49, 49]
# ---- the ceilings that do not need the curved block
mp.mp.dps = 40
om = (-1 + 1j * mp.sqrt(3)) / 2; u = mp.exp(1j * mp.pi * om / 3)
J = mp.matrix([[mp.fsum(mp.mpf(k) ** r * u ** (k * k) for k in range(-30, 31) if k % 3 == m) for r in range(3)] for m in range(3)])
sv = sorted(mp.svd_c(J, compute_uv=False)); kap = sv[-1] / sv[0]
nome = [mp.exp(n_ * mp.pi * mp.sqrt(3)) for n_ in (1, 2, 3)]
print("DECISIVE: kappa(J_Theta(omega)) = %s; exp(n pi sqrt 3) for n = 1, 2, 3: %s" % (mp.nstr(kap, 10), [mp.nstr(x, 12) for x in nome]))
ok["ceil"] = 2.423250 <= kap <= 2.423251 and 230 <= nome[0] <= 231 and 53252 <= nome[1] <= 53253 and 12288743 <= nome[2] <= 12288744
print("NOT COMPUTED: the nine 72-dimensional Clifford-Mackey summands over Q_216 as indexed (m, c_2), and on them the ranks of H_1, H_2, the "
      "skew-commutator K_skew, its polynomials Q_K, R_K1, R_K2, the cubic traces -3^12, the j-multiplet cancellation and the condition "
      "numbers of Y_a: the card describes the summands but not a construction I could rebuild with confidence within this card")
print("RESULT: %s; the card is not decidable by me in full" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
