#!/usr/bin/env python3
"""P-885 failing control for RM-C4: flipping +P_5=+1 to -P_5=+1 retains 6 color triplets instead of electroweak doublets."""

from __future__ import annotations

import pathlib
import sys

import verify_x_rem_m48_pa2 as v


def main() -> int:
    m2 = v.run_rm_2()
    if m2["minus_P5_kept_count_triplets"] == 6:
        print("CONTROL FAILED AS EXPECTED: -P_5 = +1 retains 6 color-triplet states (24 proton-decay operators) instead of the 4 electroweak doublets")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
