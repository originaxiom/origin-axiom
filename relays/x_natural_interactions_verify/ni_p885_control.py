#!/usr/bin/env python3
"""P-885 failing control for NI: single-cube Q_8 collisions miss cross-cube golden bound-state fusion channels."""

from __future__ import annotations

import pathlib
import sys

import verify_x_natural_interactions as v


def main() -> int:
    ni3, pc3 = v.run_ni_3()
    q8_keys = sorted(ni3["Q8_collision_counts_576"].keys())
    if pc3 and len(q8_keys) == 2:
        print(f"CONTROL FAILED AS EXPECTED: single-cube Q_8 collisions populate only {q8_keys} (missing 4 of 6 two-body 2I channels)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
