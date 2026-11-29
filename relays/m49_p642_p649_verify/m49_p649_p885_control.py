#!/usr/bin/env python3
"""P-885 failing control for M49-P649: m003 at lambda=0 has trivial harmonic-spinor kernel (sigma_1 > 0.50)."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_m49_p642_p649 as v


def main() -> int:
    r2 = v.run_m49_2_m003_algebra_and_gates()
    ratio = mp.mpf(str(r2["min_dual_mu_ratio_m003_over_m004"]))
    if abs(ratio - 1) > v.q_mp(1, 2):
        print(f"CONTROL FAILED AS EXPECTED: m003 hexagonal cusp lattice has dual-frequency ratio {mp.nstr(ratio, 6)} != 1 over m004 (no shared cusp expansion)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
