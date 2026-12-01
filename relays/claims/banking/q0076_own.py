#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0076: an own recomputation from the claim card's definitions, sharing nothing with the
producer's code. Derivation only: no value is compared with a measured one.
  G in GL(2, Z), exactly: C's order; (P R)^2 = L R = (L P)^2; P (LR) P = RL, P C P = C^-1; g = L^-1 R R of order 4 reversing LR;
    g C g^-1; the traces of P R and its inverse; the ticks' picks;
  W on the register Weil(N, r) as the card defines it, r = +-1, every odd multiple of 3 from 9 to 243 and every odd level prime
    to 3 from 7 to 43: the index X and the products X Y(T) for the forward, reversed, swapped (= renamed) ticks with the picked
    rotation and the other; the reversed tick with rho(g) C3 rho(g)^-1 at 9, 27, 81.
    python3 relays/claims/banking/q0076_own.py               the decisive run
    python3 relays/claims/banking/q0076_own.py --control     the failing control: the arrowless tick rho(LR) + rho(LR)^-1
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import numpy as np
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


M = sp.Matrix
L, R, C, P = M([[1, 1], [0, 1]]), M([[1, 0], [1, 1]]), M([[0, -1], [1, -1]]), M([[0, 1], [1, 0]])
I2 = sp.eye(2)
g = M([[-1, -1], [2, 1]])
LR, RL = L * R, R * L
def order(A, cap=12):
    B = A
    for k in range(1, cap + 1):
        if B == I2:
            return k
        B = B * A
    return None
def sense(A):
    return sp.sign(A[1, 0])
def pick(T):
    out = [nm for nm, K in (("C", C), ("C^-1", C.inv())) if (T * K).trace() == -1 and sense(T * K) == sense(K)]
    return out
gCg = g * C * g.inv()
facts = {"ord C": order(C), "(PR)^2 = LR = (LP)^2": (P * R) ** 2 == LR == (L * P) ** 2,
         "P LR P = RL": P * LR * P == RL, "P C P = C^-1": P * C * P == C.inv(), "g = L^-1 R R": g == L.inv() * R * R,
         "ord g": order(g), "g LR g^-1 = (LR)^-1": g * LR * g.inv() == LR.inv(),
         "g C g^-1 order, same sense, outside {C, C^-1}": (order(gCg), sense(gCg) == sense(C), gCg not in (C, C.inv())),
         "tr PR, tr (PR)^-1": ((P * R).trace(), (P * R).inv().trace()),
         "picks LR, (LR)^-1, RL": (pick(LR), pick(LR.inv()), pick(RL))}
good_G = (facts["ord C"] == 3 and facts["(PR)^2 = LR = (LP)^2"] and facts["P LR P = RL"] and facts["P C P = C^-1"]
          and facts["g = L^-1 R R"] and facts["ord g"] == 4 and facts["g LR g^-1 = (LR)^-1"]
          and facts["g C g^-1 order, same sense, outside {C, C^-1}"] == (3, True, True)
          and facts["tr PR, tr (PR)^-1"] == (1, -1) and facts["picks LR, (LR)^-1, RL"] == (["C"], ["C^-1"], ["C^-1"]))
show("G GL(2,Z) facts:", facts, good_G)

w = np.exp(2j * np.pi / 3)


def register(N, r):
    z = np.exp(2j * np.pi / N)
    h = (N + 1) // 2
    j = np.arange(N)
    G = np.sum(z ** ((-r * h * j * j) % N))
    rL = np.diag(z ** ((r * h * j * j) % N))
    rS = z ** ((r * np.outer(j, j)) % N) / G
    rR = rS @ rL.conj().T @ rS.conj().T
    C3 = rS.conj().T @ rL.conj().T
    return rL, rR, C3


def XY(T, K):
    I = np.eye(K.shape[0])
    K2 = K @ K
    Pi = {q: (I + w ** (-q) * K + w ** (-2 * q) * K2) / 3 for q in (1, 2)}
    X = np.trace(Pi[1]) - np.trace(Pi[2])
    Y = np.trace(T @ (Pi[1] + Pi[2])).imag
    return X, Y


TARGET = -2 / np.sqrt(3)
div3 = list(range(9, 244, 6))
prime3 = [n for n in range(7, 44, 2) if n % 3]
counts = {"index +-2 flipping with r": 0, "picked -2/sqrt3": 0, "other +2/sqrt3": 0, "zero prime to 3": 0, "g-read -2/sqrt3": 0}
needed = {"index +-2 flipping with r": len(div3), "picked -2/sqrt3": 0, "other +2/sqrt3": 0, "zero prime to 3": 0,
          "g-read -2/sqrt3": 6}
bad = []
for N in div3 + prime3:
    Xr = {}
    for r in (1, -1):
        rL, rR, C3 = register(N, r)
        C3i = np.linalg.inv(C3)
        fwd = rL @ rR
        if CONTROL:
            fwd = fwd + np.linalg.inv(fwd)
        ticks = [("forward", fwd, C3, C3i), ("reversed", np.linalg.inv(rL @ rR), C3i, C3), ("swapped", rR @ rL, C3i, C3)]
        Xr[r], _ = XY(fwd, C3)
        for name, T, Kp, Ko in ticks:
            Xp, Yp = XY(T, Kp)
            Xo, Yo = XY(T, Ko)
            if N % 3 == 0:
                needed["picked -2/sqrt3"] += 1; needed["other +2/sqrt3"] += 1
                if abs((Xp * Yp).real - TARGET) < 1e-9 and abs((Xp * Yp).imag) < 1e-9:
                    counts["picked -2/sqrt3"] += 1
                else:
                    bad.append((N, r, name, "picked"))
                if abs((Xo * Yo).real + TARGET) < 1e-9:
                    counts["other +2/sqrt3"] += 1
                else:
                    bad.append((N, r, name, "other"))
            else:
                needed["zero prime to 3"] += 2
                counts["zero prime to 3"] += int(abs(Xp * Yp) < 1e-9) + int(abs(Xo * Yo) < 1e-9)
        if N in (9, 27, 81):
            rg = rL.conj().T @ rR @ rR
            Kg = rg @ C3 @ np.linalg.inv(rg)
            Xg, Yg = XY(np.linalg.inv(rL @ rR), Kg)
            counts["g-read -2/sqrt3"] += int(abs((Xg * Yg).real - TARGET) < 1e-9)
    if N % 3 == 0:
        xs = (round(Xr[1].real, 9), round(Xr[-1].real, 9))
        counts["index +-2 flipping with r"] += int(abs(abs(xs[0]) - 2) < 1e-9 and abs(xs[0] + xs[1]) < 1e-9)
show("W levels run (divisible by 3; prime to 3):", (len(div3), len(prime3)), True)
show("W passes / needed:", {k: "%d/%d" % (counts[k], needed[k]) for k in counts}, all(counts[k] == needed[k] for k in counts))
show("W failures (level, r, tick, rotation):", bad[:6], not bad)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
