#!/usr/bin/env python3
"""Standalone 0-stderr failing control for Card A2-LATTICE-WEIL-THETA-STABILIZATION (Split 2B, 0 of 19).

Evaluates genuine V_odd(tau) for L_15 and tests the falsified claim that L_15 peaks on the
fundamental-domain boundary omega_+ rather than in the strict interior y* ~= 2.2678.
Must exit 1 with zero stderr.
"""
import sys
from fractions import Fraction

import mpmath as mp


def v_odd_15(x: mp.mpf, y: mp.mpf) -> mp.mpf:
    I = mp.mpc(0, 1)
    alpha = mp.mpc(mp.mpf(1) / mp.mpf(2), mp.sqrt(15) / mp.mpf(2))
    two_pi_i_tau = 2 * I * mp.pi * mp.mpc(x, y)
    s2 = mp.mpf(0)
    for j in range(1, 8):
        du_f = Fraction(8 * j, 15)
        dv_f = Fraction(-j, 15)
        du_f -= round(du_f)
        dv_f -= round(dv_f)
        du = mp.mpf(du_f.numerator) / mp.mpf(du_f.denominator)
        dv = mp.mpf(dv_f.numerator) / mp.mpf(dv_f.denominator)
        s = mp.mpc(0)
        for m in range(-6, 7):
            u = m + du
            for n in range(-4, 5):
                v = n + dv
                s += (u + v * alpha) * mp.exp(two_pi_i_tau * (u * u + u * v + 4 * v * v))
        s2 += mp.mpf(2) * (abs(s) ** 2)
    return y * y * s2


def main() -> int:
    mp.mp.dps = 30
    v_om = v_odd_15(mp.mpf(1) / mp.mpf(2), mp.sqrt(3) / mp.mpf(2))
    v_int = v_odd_15(mp.mpf(0), mp.mpf(22678) / mp.mpf(10000))
    # Planted false hypothesis: boundary omega_+ dominates interior point y = 2.2678
    ok = v_om >= v_int
    print(f"CONTROL_FAIL: boundary_beats_interior={ok}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
