#!/usr/bin/env python3
"""Standalone 0-stderr exit-1 failing control for Q0033: swapping substitution tau(a)=b, tau(b)=a has M^2 = I_2,
fixing nonzero peripheral classes on all 4 surfaces (breaking uniqueness of S(1,1))."""
import sys

import sympy as sp


def main() -> int:
    M_swap = sp.Matrix([[0, 1], [1, 0]])
    det_m2_minus_i = int((M_swap * M_swap - sp.eye(2)).det())
    if det_m2_minus_i == 0:
        print("CONTROL_FAIL_EXPECTED: swap automorphism has det(M^2 - I) = 0, failing S(1,1) uniqueness obstruction")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
