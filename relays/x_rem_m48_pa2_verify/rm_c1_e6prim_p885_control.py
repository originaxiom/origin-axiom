#!/usr/bin/env python3
"""P-885 failing control for RM-C1: averaging over K_5 alone collapses lepton-down splitting to zero."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_rem_m48_pa2 as v


def main() -> int:
    m4 = v.run_rm_4()
    k5_tie = mp.mpf(m4["pc_rm_4_k5_only_tie_err"])
    threshold = v.q_mp(1, 20)
    if k5_tie < threshold:
        print(f"CONTROL FAILED AS EXPECTED: K_5 alone gives lepton-down split {mp.nstr(k5_tie, 4)} < 1/20 (exact E[5] tie)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
