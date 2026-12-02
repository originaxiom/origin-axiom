#!/usr/bin/env python3
"""Planted-fault negative control for PEER_Q0169 (exits 1 with zero stderr when all 5 faults caught).

Tests five independent planted errors covering pin integrity, K1, K2 + D5 tie, D1, and M6:
  1. Corrupted input byte breaks K1 SHA-256 pin check (complete_ok == False).
  2. Planting m003 (-LR, |det(A - I)| = 5) as torsion-free breaks K1 bundle-vs-C5 consistency.
  3. Relaxing S03 on torus bundles to |det(A - I)| <= 5 breaks K2 ({m000, m004} exclusivity) AND
     dynamically flips D5 from yes to no (m003 ties m004 at word length 4: first == ['m003', 'm004']).
  4. Outcome-function plant on D1: dropping orientability lets m000 (Fibonacci, length 3) beat m004 (length 5).
  5. Outcome-function plant on M6: adding a spurious one-cusp filter hides the two-cusped ties m202 and m203.
"""

import sys
from verify_q0169 import DATA_PATH, evaluate_all


def main():
    caught = 0
    raw = DATA_PATH.read_bytes()

    # Plant 1: Corrupted trailing whitespace byte breaks SHA-256 pin
    res_pin = evaluate_all(raw_bytes=raw + b" ")
    if not res_pin["complete_ok"]:
        caught += 1

    # Plant 2: m003 marked torsion-free breaks K1
    res_k1 = evaluate_all(raw_bytes=raw, plant_mode="k1_m003")
    if not res_k1["k1_match"]:
        caught += 1

    # Plant 3: |det(A - I)| <= 5 breaks K2 AND dynamically flips D5 to tie ['m003', 'm004']
    res_k2 = evaluate_all(raw_bytes=raw, plant_mode="k2_le5")
    if (not res_k2["k2_exact"]) and (not res_k2["d5_yes"]) and res_k2["d5_first"] == ["m003", "m004"]:
        caught += 1

    # Plant 4: Dropping orientability on D1 flips D1 outcome from yes to no (m000 wins)
    res_d1 = evaluate_all(raw_bytes=raw, plant_mode="d1_drop_orient")
    if not res_d1["d1_yes"]:
        caught += 1

    # Plant 5: Spurious 1-cusp filter on M6 flips M6 outcome from no to yes (hides m202, m203)
    res_m6 = evaluate_all(raw_bytes=raw, plant_mode="m6_one_cusp")
    if res_m6["m6_yes"]:
        caught += 1

    if caught == 5:
        print("CONTROL CAUGHT ALL 5 PLANTED S03 FAULTS (pin, K1, K2+D5 tie, D1 orientability, M6 two-cusp tie)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
