#!/usr/bin/env python3
"""P-885 failing control for RM-C3: abelian cyclic 5-fold cover fails to produce 3 cusps or b_1 = 3."""

from __future__ import annotations

import pathlib
import sys

import verify_x_rem_m48_pa2 as v


def main() -> int:
    m1 = v.run_rm_1()
    c5 = m1["cyclic_5fold_abelian_control"]
    if c5["b1_rank"] != 3 or c5["cusp_degrees"] != [1, 2, 2]:
        print(f"CONTROL FAILED AS EXPECTED: abelian 5-fold cover gives b1_rank={c5['b1_rank']} cusps={c5['cusp_degrees']} != (3, [1, 2, 2])")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
