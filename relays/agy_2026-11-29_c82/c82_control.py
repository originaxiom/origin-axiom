#!/usr/bin/env python3
"""Standalone Self-Contained Failing Control for Card AGY-C82 (Zero sys.path / Sibling Imports):
Tests the flat-stabilizer mutation (m = 0, K_p -> +1) on the mod-27 Markoff cusp orbit O_27 (72 points):
Constructs Y_1 = W_+^(C) + K_cusp^(C) and Y_2 = W_-^(C) + K_cusp^(C) directly on flat O_27 (without curved
mod-243 K_p holonomy) and checks whether K_skew = (2 omega + 1)[H_1, H_2] achieves the non-zero cubic anomaly
-3^12 = -531441. On flat O_27, [H_1, H_2] == 0 identically (cubic trace 0 != -531441), printing to stdout and exiting 1.
"""

from collections import deque
import sys
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix


def main():
    mod = 27
    seed = (3, 3, 3)
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for w in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)

    def pmat(fn):
        rows = [[ZZ.zero] * 72 for _ in range(72)]
        for c, pt in enumerate(pts):
            rows[idx[fn(pt)]][c] = ZZ.one
        return DomainMatrix(rows, (72, 72), ZZ)

    L = pmat(lambda t: (t[0], t[2], (t[0] * t[2] - t[1]) % mod))
    R = pmat(lambda t: (t[2], t[1], (t[1] * t[2] - t[0]) % mod))
    Li = pmat(lambda t: (t[0], (t[0] * t[1] - t[2]) % mod, t[1]))
    Ri = pmat(lambda t: ((t[0] * t[1] - t[2]) % mod, t[1], t[0]))
    X = pmat(lambda t: (t[1], (t[1] * t[2] - t[0]) % mod, t[2]))
    Xi = pmat(lambda t: ((t[0] * t[2] - t[1]) % mod, t[0], t[2]))
    C = pmat(lambda t: (t[1], t[2], t[0]))
    C2 = C * C
    Kc = Ri * Li * R * L
    Kc_C = Kc + C * Kc * C2 + C2 * Kc * C

    Y1 = (L + X + Ri) + Kc_C
    Y2 = (R + Li + Xi) + Kc_C
    H1 = Y1 * Y1.transpose()
    H2 = Y2 * Y2.transpose()
    comm_H = H1 * H2 - H2 * H1
    comm_zero = comm_H.is_zero_matrix
    c3_rows = (comm_H * comm_H * comm_H).to_list()
    tr3_val = sum(int(c3_rows[i][i]) for i in range(72))
    verdict = (tr3_val == -(3 ** 12))
    print(f"CONTROL_FAILED: flat_O27_comm_zero={comm_zero} cubic_trace={tr3_val} verdict={verdict}")
    sys.exit(0 if verdict else 1)


if __name__ == "__main__":
    main()
