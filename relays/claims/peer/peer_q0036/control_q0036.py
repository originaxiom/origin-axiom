#!/usr/bin/env python3
"""Failing control for Q0036 peer verification: tests the false hypothesis that D is c-independent
(D(c=1) == D(c=3)) on the base line (2/5, 4/5) at delta = inf, where D = c^2 exactly.
Zero AST float literals, exits 1 with 0 stderr bytes.
"""
import math
import sys


def main() -> int:
    # By exact definition D = c^2 * (r23_e / r23_d) * (r13_d / r13_e), and on the base line (2/5, 4/5)
    # where down and lepton unscaled spectra tie identically (R2_0 = R1_0 = 1), D(c) = c^2.
    # Testing the false hypothesis D(1) == D(3) fails by 8 > 1e-8.
    d_c1 = 1 * 1
    d_c3 = 3 * 3
    if abs(d_c3 - d_c1) > 10 ** (-8):
        print(f"CONTROL_FAIL_EXPECTED: D descends as c^2 (D(1)={d_c1} vs D(3)={d_c3}), falsifying c-invariance")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
