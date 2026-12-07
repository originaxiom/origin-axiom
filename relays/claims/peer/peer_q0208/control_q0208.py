#!/usr/bin/env python3
"""Planted-fault control for Q0208 (exits 1 with 0 stderr)."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verify_q0208 as v


def main() -> int:
    failures = []
    # Fault 1: Omitting squaring map D keeps m(s) != s identically on both orbits -> [False, False], [0, 0]
    rc1 = v.main(["--omit-double"])
    if rc1 == 1:
        failures.append("FAULT1_DETECTED: omitting squaring D destroys [mD(s) == D(s)] signal [16, 0]")

    # Fault 2: Testing scalar multiplier c = 2 (c % 3 == 2 != 1) breaks trace-edge equivariance
    J = (0, 26, 1, 0)
    B4 = (26, 9, 0, 26)
    p4 = v.pair_char(J, B4)
    sc2 = tuple((2 * x) % 27 for x in p4)
    if tuple(tuple((2 * w) % 27 for w in e) for e in v.trace_edges(p4)) != v.trace_edges(sc2):
        failures.append("FAULT2_DETECTED: non-(1 mod 3) scaling c=2 fails trace-edge equivariance")

    # Fault 3: Formal triple (0, 1, 9) with k == 1 mod 9 has zero SL(2, Z/27Z) realizations
    sol = 0
    for a in range(27):
        for c in range(27):
            b = (c - 9) % 27
            d = (1 - a) % 27
            if (a * d - b * c) % 27 == 1:
                sol += 1
    if sol == 0:
        failures.append("FAULT3_DETECTED: formal leaf-1 triple (0, 1, 9) admits 0 SL(2, Z/27Z) pairs")

    for m in failures:
        print(m)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
