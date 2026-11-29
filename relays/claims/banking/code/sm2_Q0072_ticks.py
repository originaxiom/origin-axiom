#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0072. In SL(2, Z), which charge rotation each double tick picks; on the register Weil(N, r) at the
22 levels and r = +-1, the index X = d_1 - d_2 of K = C3, C3^-1 and the tick's phase Y(T) = Im tr(T (Pi_1 + Pi_2)). numpy and the
standard library.

    python3 relays/claims/banking/code/sm2_Q0072_ticks.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0072_ticks.py --control  # the arrowless tick rho(LR) + rho(LR)^-1 in place of the forward one
"""
import cmath, math, sys
import numpy as np
CONTROL = "--control" in sys.argv
mul = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
inv2 = lambda A: [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]
L, R, C = [[1, 1], [0, 1]], [[1, 0], [1, 1]], [[0, -1], [1, -1]]
Ci = inv2(C)
sense = lambda M: (M[1][0] > 0) - (M[1][0] < 0)
def picks(T):
    out = []
    for name, K in (("C", C), ("C^-1", Ci)):
        P = mul(T, K)
        if P[0][0] + P[1][1] == -1 and sense(P) == sense(K): out.append(name)
    return out
ticks = {"LR": mul(L, R), "(LR)^-1": inv2(mul(L, R)), "RL": mul(R, L)}
pk = {t: picks(M) for t, M in ticks.items()}
print("DECISIVE: SL(2, Z): C of order 3 %s; the rotation each double tick picks: %s"
      % (mul(mul(C, C), C) == [[1, 0], [0, 1]], pk))
ok = pk == {"LR": ["C"], "(LR)^-1": ["C^-1"], "RL": ["C^-1"]}

w = cmath.exp(2j * math.pi / 3)
def register(N, r):
    z = cmath.exp(2j * math.pi / N); h = (N + 1) // 2
    G = sum(z ** (-r * h * b * b % N) for b in range(N))
    rL = np.diag([z ** (r * h * j * j % N) for j in range(N)])
    rS = np.array([[z ** (r * a * c % N) for c in range(N)] for a in range(N)]) / G
    rR = rS @ rL.conj().T @ rS.conj().T
    C3 = rS.conj().T @ rL.conj().T
    return rL, rR, C3
levels3 = [9, 15, 21, 27, 33, 45, 63, 81, 99, 135, 189, 243]; levelsp = [7, 11, 13, 17, 19, 23, 25, 29, 31, 43]
pickK = {"LR": "C3", "(LR)^-1": "C3^-1", "RL": "C3^-1"}
target = 2 / math.sqrt(3)
worst = 0.0; bad = []; tr_ok = True; order3 = True; unitary = True
for N in levels3 + levelsp:
    for r in (1, -1):
        rL, rR, C3 = register(N, r)
        I = np.eye(N)
        order3 &= np.allclose(np.linalg.matrix_power(C3, 3), I, atol=1e-9)
        unitary &= np.allclose(rR @ rR.conj().T, I, atol=1e-9)
        LRm = rL @ rR
        T = {"LR": LRm + np.linalg.inv(LRm) if CONTROL else LRm, "(LR)^-1": np.linalg.inv(LRm), "RL": rR @ rL}
        Ks = {"C3": C3, "C3^-1": np.linalg.inv(C3)}
        row = []
        for kn, K in Ks.items():
            K2 = K @ K
            Pi = [(I + w ** (-q) * K + w ** (-2 * q) * K2) / 3 for q in range(3)]
            d = [np.trace(P).real for P in Pi]
            X = d[1] - d[2]
            for tn, Tm in T.items():
                Y = np.trace(Tm @ (Pi[1] + Pi[2])).imag
                if N % 3 == 0:
                    want = -target if pickK[tn] == kn else target
                    if abs(round(X)) != 2: bad.append((N, r, kn, "X", X))
                else:
                    want = 0.0
                    if abs(X) > 1e-9: bad.append((N, r, kn, "X", X))
                    if abs(Y) > 1e-9: bad.append((N, r, kn, tn, "Y", Y))
                err = abs(X * Y - want); worst = max(worst, err)
                if err > 1e-9: bad.append((N, r, kn, tn, X * Y))
            row.append(int(round(X)))
        if N % 3 == 0 and r == 1:
            t1 = np.trace(LRm); t2 = np.trace(LRm @ C3); t3 = np.trace(LRm @ C3 @ C3)
            tr_ok &= abs(t1 - 1) < 1e-9 and abs(t2 - 1j * math.sqrt(3)) < 1e-9 and abs(t3.imag) < 1e-9
        idx = row
        if r == 1: idx1 = idx
        else:
            if N % 3 == 0 and idx != [-x for x in idx1]: bad.append((N, "index does not flip with r", idx1, idx))
        print("DECISIVE: N = %d, r = %+d: index X for (C3, C3^-1) = %s" % (N, r, idx))
print("DECISIVE: X Y = -2/sqrt 3 with the picked rotation and +2/sqrt 3 with the other at the 12 levels divisible by 3, X = Y = 0 at "
      "the 10 prime to 3, both r: worst error %.1e, failures %d" % (worst, len(bad)))
print("DECISIVE: C3 of order 3 and rho unitary at every level: %s; tr rho(LR) = 1, tr rho(LR C3) = i sqrt 3, tr rho(LR C3^2) real "
      "(r = +1, levels divisible by 3): %s" % (order3 and unitary, tr_ok))
if bad: print("   first failures: %s" % bad[:4])
ok &= not bad and order3 and unitary and tr_ok
print("RESULT: %s" % ("the tick picks the hand, and the index times the phase is -+2/sqrt 3" if ok else "the claim does not come out"))
sys.exit(0 if ok and not CONTROL else 1)
