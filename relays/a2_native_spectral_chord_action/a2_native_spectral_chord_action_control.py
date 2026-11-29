#!/usr/bin/env python3
"""Standalone failing control for Card A2-NATIVE-SPECTRAL-CHORD-ACTION (fam3-v1-high-03, 0 of 19).
Tests the false hypothesis that native SM-15 Ray-Singer analytic torsion cusp slopes C_j are
C_4 Galois-invariant on the u = 3 twin pair {j = 6 (a = 1/5), j = 12 (a = 2/5)}.
Pure stdlib, zero AST floats, exits 1 with 0 stderr bytes.
"""
import math
import sys
from fractions import Fraction as Fr


def B2(x: Fr) -> Fr:
    r = x - math.floor(x)
    return r * r - r + Fr(1, 6)


def main() -> int:
    sm15 = ((6, 1), (3, -4), (3, 2), (2, -3), (1, 6))
    c6 = sum(nf * B2(qf * Fr(6, 30)) for nf, qf in sm15)
    c12 = sum(nf * B2(qf * Fr(12, 30)) for nf, qf in sm15)
    if c6 != c12:
        print(f"CONTROL_FAIL_EXPECTED: native SM-15 Ray-Singer cusp slope breaks u=3 Galois invariance (C_6={c6} vs C_12={c12})")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
