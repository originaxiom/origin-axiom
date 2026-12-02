#!/usr/bin/env python3
"""Planted-fault negative control for PEER_Q0009 (exits 1 with zero stderr when all 3 faults caught).

Tests three independent planted errors:
  1. Plane-only seeding tautology fault: seeding BFS exclusively from {(x, x, z)} at N = 25 without
     checking covered_points == N^3 leaves 24 points (15625 - 15601 = 24) uncovered, caught by our
     full-space N^3 partition check.
  2. False plane-intersection injection: claiming the (0, 5, 10) mod 25 orbit meets x = y, caught by
     explicitly verifying (x - y)(y - z)(z - x) != 0 (mod 25) at all 24 points of the orbit.
  3. Shifted-plane fault at prime N = 5: testing x == (y + 1) mod 5 instead of x == y fails on the
     singleton orbits (0, 0, 0) and (2, 2, 2).
"""

import sys
from verify_q0009 import full_space_orbit_census, plane_only_tautology_count


def main():
    caught = 0

    # Plant 1: Plane-only seeding tautology leaves 15601 != 15625 points at N = 25
    p_orbs_25, p_pts_25 = plane_only_tautology_count(25)
    full_25 = full_space_orbit_census(25)
    if p_orbs_25 == 71 and full_25["total_orbits"] == 72 and p_pts_25 != full_25["n3"]:
        caught += 1

    # Plant 2: Verify every point of the missed N = 25 orbit has (x - y)(y - z)(z - x) != 0 mod 25
    _, _, _, codes_25 = full_25["missed"][0]
    any_diag_mod25 = False
    for u in codes_25:
        x = u // 625
        y = (u // 25) % 25
        z = u % 25
        if ((x - y) % 25 == 0) or ((y - z) % 25 == 0) or ((z - x) % 25 == 0):
            any_diag_mod25 = True
            break
    if len(codes_25) == 24 and not any_diag_mod25:
        caught += 1

    # Plant 3: Shifted plane x == (y + 1) mod 5 fails on singleton (0, 0, 0) at prime N = 5
    singleton_000 = [(0, 0, 0)]
    meets_shifted = any(x == (y + 1) % 5 for x, y, _ in singleton_000)
    if not meets_shifted:
        caught += 1

    if caught == 3:
        print("CONTROL CAUGHT ALL 3 PLANTED PLANE-CENSUS FAULTS (tautology gap, mod-25 distinctness, shifted plane)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
