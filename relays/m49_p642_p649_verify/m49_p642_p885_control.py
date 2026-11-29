#!/usr/bin/env python3
"""P-885 failing control for M49-P642: restricting to a single prime end p=5 collapses F_2-rank to 1, refuting single-Z/2 sufficiency at N=15."""

from __future__ import annotations

import pathlib
import sys

import verify_m49_p642_p649 as v


def main() -> int:
    r1 = v.run_m49_1_p642_laundering_group()
    if r1["orphan_sqrt3_sqrt35_pair_f2_rank"] > 1:
        print(f"CONTROL FAILED AS EXPECTED: composite N=15/105 laundering group has F_2-rank {r1['orphan_sqrt3_sqrt35_pair_f2_rank']} > 1 (refuting single Z/2Z conjecture)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
