#!/usr/bin/env python3
"""Standalone 0-stderr failing control for Card A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK (0 of 19).

Plants two falsified hypotheses on the genuine binary octahedral spin cover 2O and spinorial
mod-27/mod-243 structure:
  1. That a 4-vs-4 quartic pair (u - 6)(u - 2) vs (u^2 - 8u + 3) matches the exact mod-243 r=10
     moment -34560 (it predicts -35280, off by 720!).
  2. That H_3^+(L_15) (where T^3 = +I in SL(2, F_3) = 2T) factors through 2O (where R = S C has order 8!).
Must exit 1 with zero stderr.
"""
import sys


def main() -> int:
    # Falsified check 1: power sum p_5 of 2*(6^5 + 2^5) - 2*(r1^5 + r2^5) for u^2 - 8u + 3 = 0
    s = [2, 8]
    for _ in range(4):
        s.append(8 * s[-1] - 3 * s[-2])
    quartic_pred_r10 = 2 * (6 ** 5 + 2 ** 5) - 2 * s[5]
    ok1 = (quartic_pred_r10 == -34560)

    # Falsified check 2: in 2O = <Q_S, Q_C>, check if (Q_S Q_C)^3 == +1 (required for 2T quotient!)
    # Represent Q_S Q_C = (-1 + i) / sqrt(2) = exp(3 pi i / 4): power k has angle 3 k pi / 4 mod 2 pi
    # (3 * k) % 8 == 0 iff 8 | k, so k = 3 gives 9 % 8 == 1 != 0!
    ok2 = ((3 * 3) % 8 == 0)

    print(f"CONTROL_FAIL: quartic_r10_match={ok1} order3_in_2O={ok2}")
    return 0 if (ok1 and ok2) else 1


if __name__ == "__main__":
    sys.exit(main())
