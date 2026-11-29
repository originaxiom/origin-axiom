#!/usr/bin/env python3
"""Standalone 0-stderr failing control for Card A2-LEG5-WEIL-INTERTWINER (Split 2A, 0 of 19).

Constructs the genuine 6 x 6 PSL(2, F_5) central sum K_5 on Leg(5) and tests the falsified
claim that the P_a = (K_5 - (2 - 2 sqrt(5))I)/(4 sqrt(5)) triplet matches H_{5,1}^even
instead of H_{5,2}^even (which fails W_6 eigenvalue matching by 2 sqrt(5) + 2 sqrt(5) = 4 sqrt(5)).
Must exit 1 with zero stderr.
"""
import sys
from collections import deque

import mpmath as mp

LEG5_LINES = ((1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4))


def leg5_mat(M):
    res = mp.zeros(6, 6)
    leg = {1: 1, 4: 1, 2: -1, 3: -1}
    for j, (x, y) in enumerate(LEG5_LINES):
        nx = (M[0][0] * x + M[0][1] * y) % 5
        ny = (M[1][0] * x + M[1][1] * y) % 5
        for i, (lx, ly) in enumerate(LEG5_LINES):
            for s in (1, 2, 3, 4):
                if (s * lx) % 5 == nx and (s * ly) % 5 == ny:
                    res[i, j] = mp.mpf(leg[s])
                    break
    return res


def main() -> int:
    mp.mp.dps = 30
    def mul5(A, B):
        return (
            (A[0] * B[0] + A[1] * B[2]) % 5,
            (A[0] * B[1] + A[1] * B[3]) % 5,
            (A[2] * B[0] + A[3] * B[2]) % 5,
            (A[2] * B[1] + A[3] * B[3]) % 5,
        )
    def can5(M):
        a, b, c, d = M
        return min((a, b, c, d), ((-a) % 5, (-b) % 5, (-c) % 5, (-d) % 5))
    def inv5(M):
        a, b, c, d = M
        return (d, (-b) % 5, (-c) % 5, a)
    gL, gS = (1, 1, 0, 1), (0, 4, 1, 0)
    psl5 = {can5((1, 0, 0, 1))}
    dq = deque([can5((1, 0, 0, 1))])
    while dq:
        g = dq.popleft()
        for h in (gL, gS):
            gh = can5(mul5(g, h))
            if gh not in psl5:
                psl5.add(gh)
                dq.append(gh)
    clsL = {can5(mul5(mul5(g, gL), inv5(g))) for g in psl5}
    K5 = mp.zeros(6, 6)
    for a, b, c, d in clsL:
        K5 += leg5_mat([[a, b], [c, d]])
    s5 = mp.sqrt(5)
    P_a = (K5 - (mp.mpf(2) - mp.mpf(2) * s5) * mp.eye(6)) / (mp.mpf(4) * s5)
    L_leg = leg5_mat([[1, 1], [0, 1]])
    R_leg = leg5_mat([[1, 0], [1, 1]])
    Com = L_leg * R_leg.T
    W_L = L_leg + Com * L_leg * Com.T + (Com * Com) * L_leg * (Com * Com).T
    W_R = R_leg + Com * R_leg * Com.T + (Com * Com) * R_leg * (Com * Com).T
    W6_a = P_a * (W_L + W_R) * P_a
    tr_a = mp.re(mp.fsum(W6_a[i, i] for i in range(6)))
    # True trace on 3_a (H_{5,2}^even) is 2*phi^2 + 2*sqrt(5) > 9; planted swapped trace (H_{5,1}^even) is < 0!
    phi = (mp.mpf(1) + s5) / mp.mpf(2)
    planted_tr_b = mp.mpf(2) * (phi ** (-2)) - mp.mpf(2) * s5
    ok = abs(tr_a - planted_tr_b) < mp.mpf(1) / mp.mpf(10 ** 10)
    print(f"CONTROL_FAIL: swapped_triplet_trace_match={ok}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
