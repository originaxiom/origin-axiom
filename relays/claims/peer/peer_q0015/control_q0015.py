#!/usr/bin/env python3
"""Standalone 0-stderr exit-1 failing control for Q0015: exponent 3s instead of 2s shifts L_{3s/2} < 1 everywhere on [0.80, 1.20]."""
import math
import sys

import mpmath as mp


def main() -> int:
    mp.mp.dps = 40
    N = 16
    comb = [[math.comb(k, m) for m in range(k + 1)] for k in range(N)]
    crossings = 0
    prev = None
    for num in range(80, 125, 5):
        s_bad = (mp.mpf(3) * mp.mpf(num)) / mp.mpf(200)
        two_s = 2 * s_bad
        zvals = [mp.zeta(two_s + r, 2) for r in range(2 * N)]
        M = mp.matrix(N, N)
        for j in range(N):
            sgn_j = 1 if (j % 2 == 0) else -1
            fj = mp.factorial(j)
            rf = []
            for m in range(N):
                p = mp.mpf(1)
                for t in range(j):
                    p *= (two_s + m + t)
                rf.append(p / fj)
            for k in range(N):
                acc = mp.mpf(0)
                for m in range(k + 1):
                    acc += (1 if (k - m) % 2 == 0 else -1) * comb[k][m] * rf[m] * zvals[m + j]
                M[j, k] = sgn_j * acc
        l1 = max(abs(z) for z in mp.eig(M, left=False, right=False))
        diff = l1 - 1
        if prev is not None and prev * diff <= 0:
            crossings += 1
        prev = diff
    if crossings == 0:
        print("CONTROL_FAIL_EXPECTED: corrupted 3s Mayer operator has 0 crossings of lambda_1=1 on [0.80, 1.20]")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
