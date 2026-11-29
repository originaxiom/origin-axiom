#!/usr/bin/env python3
"""P-885 failing control for WI: omitting parallel link transport fails 72-matrix local U(3) Haar invariance."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_whole_instrument as v


def main() -> int:
    _, p96_orbits = v.run_wi_1()
    wi2, _ = v.run_wi_2(p96_orbits)
    s_err = mp.mpf(wi2["pc_wi_3_unshifted_S_ratio_rel_err"])
    if s_err > v.q_mp(1, 20):
        print(f"CONTROL FAILED AS EXPECTED: omitting +ln|C*tau+D| breaks S-covariance by {mp.nstr(s_err, 5)} > 0.05")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
