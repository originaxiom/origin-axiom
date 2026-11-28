#!/usr/bin/env python3
"""Standalone 0-stderr exit-1 failing control for Q0042: falsely asserting unit invariance 3*K == K fails immediately."""
import sys
from fractions import Fraction


def canon(a: Fraction, b: Fraction):
    a, b = a % 1, b % 1
    return min((a, b), ((-a) % 1, (-b) % 1))


def main() -> int:
    K = {canon(Fraction(2, 5), Fraction(k, 10)) for k in (1, 3, 5, 7, 9)}
    K3 = {canon(3 * a, 3 * b) for a, b in K}
    if K3 != K:
        print("CONTROL_FAIL_EXPECTED: unit multiplication u=3 maps K onto disjoint Galois twin K' (5/5 mismatches)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
