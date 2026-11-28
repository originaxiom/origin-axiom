#!/usr/bin/env python3
"""Standalone self-contained failing control for Card A2-TWELVE-CHORDS-VEFF-TORSOR (Phase 3).
Tests the planted fault of grouping the 240 order-30 5-part pairs by b-coordinate
instead of a-coordinate and claiming exact T-invariance (v -> (a, b - a) mod 1).
Exits 1 with 0 stderr bytes under python3 -I."""
import math
import sys
from fractions import Fraction


def main():
    # Enumerate all 240 order-30 5-part pairs +-v = +-(a, b) with 5 | den(a)
    pairs = set()
    for j in range(30):
        for k in range(30):
            if math.gcd(math.gcd(j, k), 30) != 1:
                continue
            a, b = Fraction(j, 30), Fraction(k, 30)
            canon = min((a, b), ((-a) % 1, (-b) % 1))
            if canon[0].denominator % 5 == 0:
                pairs.add(canon)
    assert len(pairs) == 240

    # Group by b-coordinate (planted wrong grouping) and test T: (a, b) -> (a, (b - a) mod 1)
    by_b = {}
    for p in pairs:
        by_b.setdefault(p[1], set()).add(p)

    t_breaks = 0
    for b_key, grp in by_b.items():
        for a, b in grp:
            t_img = min((a, (b - a) % 1), ((-a) % 1, (a - b) % 1))
            if t_img not in grp:
                t_breaks += 1

    if t_breaks == 0:
        print("CONTROL_UNEXPECTED_PASS: b-fibers were T-invariant")
        return 0
    print(f"CONTROL_FAIL_EXPECTED: b-coordinate fibers violate T-invariance on {t_breaks}/240 pairs")
    return 1


if __name__ == "__main__":
    sys.exit(main())
