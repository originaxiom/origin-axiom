#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0072: an own recomputation, sharing nothing with the producer's code.
  SL(2, Z): the products T K for the three double ticks T = LR, (LR)^-1, RL and K = C, C^-1, exactly in integers; a
    product of trace -1 is a rotation of order 3, its sense the sign of its lower-left entry; the pick of each tick.
  The register Weil(N, r) from the card's definitions, at the 22 levels run and r = +-1: rho(L), rho(S), rho(R),
    C3 = rho(S)^dag rho(L)^dag; for K = C3, C3^-1 the dimensions d_q = tr Pi_q and X = d_1 - d_2; Y(T) = Im tr(T (Pi_1 +
    Pi_2)) for the three ticks; X * Y in units of 2/sqrt(3); tr rho(LR), tr rho(LR C3), tr rho(LR C3^2).
    python3 relays/claims/banking/q0072_own.py                  the decisive run
    python3 relays/claims/banking/q0072_own.py --plant-arrowless the failing control: rho(LR) + rho(LR)^-1 as the forward
                                                                 tick, whose phase must vanish
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-arrowless"]):
    print("usage: no argument, or --plant-arrowless"); sys.exit(2)
PLANT = ARGS == ["--plant-arrowless"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

# SL(2, Z)
def mm(A, B):
    return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]
def minv(A):
    return [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]
L, R, C = [[1, 1], [0, 1]], [[1, 0], [1, 1]], [[0, -1], [1, -1]]
Ci = minv(C)
sense = lambda K: 1 if K[1][0] > 0 else -1
ticks = {"LR": mm(L, R), "(LR)^-1": minv(mm(L, R)), "RL": mm(R, L)}
picks = {}
for name, T in ticks.items():
    got = []
    for kn, K in (("C", C), ("C^-1", Ci)):
        P = mm(T, K)
        rot = P[0][0] + P[1][1] == -1 and sense(P) == sense(K)
        got.append((kn, P, P[0][0] + P[1][1], P[1][0], rot))
        if rot:
            picks.setdefault(name, []).append(kn)
    show("SL(2, Z): %s K for K = C, C^-1 (product, trace, lower-left, a rotation of order 3 in K's sense)" % name,
         [g[1:] for g in got], True)
show("SL(2, Z): the picks", {k: v for k, v in picks.items()},
     picks == {"LR": ["C"], "(LR)^-1": ["C^-1"], "RL": ["C^-1"]})

W = np.exp(2j * np.pi / 3)
def register(N, r):
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; j = np.arange(N)
    G = np.sum(z ** ((-r * h * j * j) % N))
    rL = np.diag(z ** ((r * h * j * j) % N))
    rS = z ** ((r * np.outer(j, j)) % N) / G
    rR = rS @ rL.conj().T @ rS.conj().T
    C3 = rS.conj().T @ rL.conj().T
    return rL, rR, C3

def sector_data(N, r):
    rL, rR, C3 = register(N, r)
    I = np.eye(N)
    LR = rL @ rR
    T = {"LR": (LR + np.linalg.inv(LR)) if PLANT else LR, "(LR)^-1": np.linalg.inv(LR), "RL": rR @ rL}
    out = {}
    for kn, K in (("C", C3), ("C^-1", np.linalg.inv(C3))):
        Pi = [(I + W ** (-q) * K + W ** (-2 * q) * (K @ K)) / 3 for q in range(3)]
        d = [int(round(np.trace(P).real)) for P in Pi]
        X = d[1] - d[2]
        Y = {tn: float(np.imag(np.trace(Tm @ (Pi[1] + Pi[2])))) for tn, Tm in T.items()}
        out[kn] = (d, X, Y)
    traces = (np.trace(LR), np.trace(LR @ C3), np.trace(LR @ C3 @ C3))
    return out, traces

DIV3 = [9, 15, 21, 27, 33, 45, 63, 81, 99, 135, 189, 243]
PRIME3 = [7, 11, 13, 17, 19, 23, 25, 29, 31, 43]
want_sign = {("LR", "C"): -1, ("LR", "C^-1"): 1, ("(LR)^-1", "C"): 1, ("(LR)^-1", "C^-1"): -1,
             ("RL", "C"): 1, ("RL", "C^-1"): -1}
unit = 2 / np.sqrt(3)
for N in DIV3:
    rows, good = [], True
    for r in (1, -1):
        out, tr = sector_data(N, r)
        dC, XC, _ = out["C"]
        signs = {}
        for (tn, kn), w in want_sign.items():
            d, X, Y = out[kn]
            val = X * Y[tn] / unit
            signs[(tn, kn)] = int(round(val))
            good &= abs(val - w) < 1e-9 * 1e3
        good &= XC == (2 if r == 1 else -2)
        rows.append((r, dC, XC, [signs[k] for k in want_sign]))
        if r == 1:
            t1, t2, t3 = tr
            good &= abs(t1 - 1) < 1e-9 and abs(t2 - 1j * np.sqrt(3)) < 1e-9 and abs(t3.imag) < 1e-9 and \
                abs(abs(t3.real) - 1) < 1e-9
            trs = (int(round(t1.real)), "%+d i sqrt(3)" % int(round(t2.imag / np.sqrt(3))), int(round(t3.real)))
    show("N = %d: (r, dims (H_0, H_1, H_2) with C, X, X * Y / (2/sqrt 3) for (LR, C), (LR, C^-1), ((LR)^-1, C), "
         "((LR)^-1, C^-1), (RL, C), (RL, C^-1)); at r = 1 tr rho(LR), tr rho(LR C3), tr rho(LR C3^2)" % N,
         (rows, trs), good)
for N in PRIME3:
    zero = True
    for r in (1, -1):
        out, _ = sector_data(N, r)
        for kn in ("C", "C^-1"):
            d, X, Y = out[kn]
            zero &= X == 0 and all(abs(v) < 1e-9 for v in Y.values())
    show("N = %d: dims with C at r = 1, index and every tick's phase zero at r = +-1" % N,
         (sector_data(N, 1)[0]["C"][0], zero), zero)
sys.exit(0 if ok else 1)
