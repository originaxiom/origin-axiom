#!/usr/bin/env python3
"""P-885 failing control for NH: spin-even (Z/18Z)^2 characters miss B1997's ninth-root rate 1.915298."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_ninth_roots_and_chirality as v


def main() -> int:
    nh1, pc1 = v.run_nh_1()
    lam_even = mp.mpf(nh1["even_spin_q2_lambda"])
    lam_odd = mp.mpf(nh1["odd_spin_q1_lambda_star"])
    if pc1 and lam_even < lam_odd:
        print(f"CONTROL FAILED AS EXPECTED: spin-even sector max |lambda|={mp.nstr(lam_even, 7)} < {mp.nstr(lam_odd, 7)} (misses B1997 ninth-root rate)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
