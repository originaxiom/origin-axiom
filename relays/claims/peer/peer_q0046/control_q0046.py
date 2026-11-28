#!/usr/bin/env python3
"""Standalone 0-stderr exit-1 failing control for Q0046: changing lepton pair (-3, 6) -> (-3, 5)
changes whole-level ties from {2,3,4,5,6,7,9,15} to include 8, 11, 13, 16, 17."""
import math
import sys


def main() -> int:
    pairs = {"up": (1, -4), "down": (1, 2), "lep": (-3, 5)}
    names = ("up", "down", "lep")
    ties = []
    for N in range(2, 421):
        units = [k for k in range(1, N) if math.gcd(k, N) == 1]
        found = False
        for i, s in enumerate(names):
            p = pairs[s]
            for j in range(i, len(names)):
                t = names[j]
                q = pairs[t]
                for k in units:
                    sw = ((k * p[0]) % N == q[1] % N and (k * p[1]) % N == q[0] % N)
                    dr = ((k * p[0]) % N == q[0] % N and (k * p[1]) % N == q[1] % N)
                    if (sw if s == t else (sw or dr)):
                        found = True
                        break
                if found:
                    break
            if found:
                break
        if found:
            ties.append(N)
    if ties != [2, 3, 4, 5, 6, 7, 9, 15]:
        print(f"CONTROL_FAIL_EXPECTED: corrupted lepton pair (-3,5) shifts whole-level ties to {ties}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
