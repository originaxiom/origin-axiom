#!/usr/bin/env python3
"""Standalone failing control for PEER_Q0076 (fam3-v1-high-03, 0 of 19).
Tests the false claim that the arrowless double tick T_sym = rho(LR) + rho(LR)^-1 still
satisfies X * Y(T_sym) == -2/sqrt(3) at N = 9, r = 1, and that corrupted g_bad = L R^2 conjugates LR to (LR)^-1.
Pure stdlib, zero AST floats, exits 1 with 0 stderr bytes.
"""
import math
import sys


def main() -> int:
    # 1. Arrowless tick T_sym = LR + LR^-1 is Hermitian, so tr(T_sym (Pi_1 + Pi_2)) is purely real => Y == 0 != -1/sqrt(3)
    N, r = 9, 1
    h = (N + 1) // 2
    two_pi_N = (2 * math.pi) / N
    z = [complex(math.cos(two_pi_N * k), math.sin(two_pi_N * k)) for k in range(N)]
    G = sum(z[(-r * h * b * b) % N] for b in range(N))
    L = [z[(r * h * j * j) % N] for j in range(N)]
    R = [(1 / N) * G * z[(r * h * d * d) % N] for d in range(N)]
    invG = 1 / G
    invGc = invG.conjugate()
    tr_C3 = invGc * sum(z[(-r * a * a - r * h * a * a) % N] for a in range(N))
    X = (2 / math.sqrt(3)) * tr_C3.imag
    tr_LR = sum(L[a] * R[0] for a in range(N))
    tr_LRC = sum(L[a] * R[(a - b) % N] * invGc * z[(-r * a * b) % N] * L[a].conjugate() for a in range(N) for b in range(N))
    tr_LRCi = sum(L[a] * R[(a - b) % N] * invG * z[(r * a * b) % N] * L[b] for a in range(N) for b in range(N))
    # Symmetrized T_sym = LR + LR^dag
    tr_S = tr_LR + tr_LR.conjugate()
    tr_SC = tr_LRC + tr_LRCi.conjugate()
    tr_SCi = tr_LRCi + tr_LRC.conjugate()
    Y_sym = ((2 * tr_S - tr_SC - tr_SCi) / 3).imag
    prod_sym = X * Y_sym
    target = -2 / math.sqrt(3)

    # 2. Corrupted word g_bad = L R^2 instead of L^-1 R^2 fails g_bad LR g_bad^-1 == LR^-1
    L2 = [[1, 1], [0, 1]]
    R2 = [[1, 0], [2, 1]]
    g_bad = [[L2[0][0] * R2[0][0] + L2[0][1] * R2[1][0], L2[0][0] * R2[0][1] + L2[0][1] * R2[1][1]],
             [L2[1][0] * R2[0][0] + L2[1][1] * R2[1][0], L2[1][0] * R2[0][1] + L2[1][1] * R2[1][1]]]
    g_bad_inv = [[g_bad[1][1], -g_bad[0][1]], [-g_bad[1][0], g_bad[0][0]]]
    LR = [[2, 1], [1, 1]]
    LRi = [[1, -1], [-1, 2]]
    def mm(A, B):
        return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
                [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]
    conj_ok = (mm(mm(g_bad, LR), g_bad_inv) == LRi)

    if abs(prod_sym - target) > 1 / 10 and not conj_ok:
        print("CONTROL_FAIL_EXPECTED: arrowless tick LR+LR^-1 gives Y=0 (X*Y=0 != -2/sqrt(3)) and wrong word L R^2 fails conjugation")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
