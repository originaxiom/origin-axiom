#!/usr/bin/env python3
"""AGY-W2 Planted-Fault Control — Verifies 3 Independent Fault Detections (Exits 1, 0 stderr).

Tests three planted errors against the three arms of AGY-W2 (M44):
  Fault 1 (W1): Swapping the (-1)^m parity sign on P-self-dual threads breaks the individual
                P-even det(1 - L_3) and P-odd det(1 + L_3) Euler product match while leaving
                their product unchanged.
  Fault 2 (W2): Assuming every det = -1 square remains reciprocal past trace 50 fails at
                t = 12, square trace T = 146 ([1, 2, 3] and [1, 3, 2]).
  Fault 3 (W3): Dropping the central -I_2 twist on m207 (+(LR)^2 instead of -(LR)^2) loses
                Gamma(3) congruence triviality and drops Epi(pi_1, 2T) from 240 to 48.

0 of 19.
"""

import pathlib
import sys
import mpmath as mp

import w2_weave_parity_producer as prod

SCRIPT_PATH = pathlib.Path(__file__).resolve()


def main() -> int:
    ast_rep = prod.audit_ast_file(SCRIPT_PATH)
    if not ast_rep["clean"]:
        print(f"CONTROL_AST_ERROR: {ast_rep}")
        return 2

    failures = []

    # Fault 1: Swap (-1)^m parity sign between det(1 - L_3) and det(1 + L_3) on P-self-dual threads
    geos_50 = prod.enumerate_psl2_geodesics(50)
    d_even_3 = mp.re(prod.det_I_minus_sign_L(mp.mpf(3), sign=1, N=32, dps=36))
    d_odd_3 = mp.re(prod.det_I_minus_sign_L(mp.mpf(3), sign=-1, N=32, dps=36))
    pe_swapped, po_swapped = prod.parity_euler_products(geos_50, 50, 3, swap_self_dual_sign=True)
    rel_even_bad = abs(d_even_3 - pe_swapped) / abs(d_even_3)
    rel_odd_bad = abs(d_odd_3 - po_swapped) / abs(d_odd_3)
    if (rel_even_bad > mp.mpf(1) / mp.mpf(100)) and (rel_odd_bad > mp.mpf(1) / mp.mpf(100)):
        failures.append("FAULT1_DETECTED: swapped P-self-dual parity signs break individual det(1-+L_3) Euler products")

    # Fault 2: False assumption that all det = -1 squares remain reciprocal past T = 50
    det_m1_15 = prod.enumerate_det_minus1_geodesics(15)
    non_recip_squares = [r for r in det_m1_15 if not r["square_reciprocal"]]
    if len(non_recip_squares) > 0 and non_recip_squares[0]["square_trace"] == 146:
        failures.append("FAULT2_DETECTED: det=-1 reciprocity fails at t=12, square trace T=146 ([1,2,3], [1,3,2])")

    # Fault 3: Dropping -I_2 sign twist on m207 = -(LR)^2
    n2t, mul2t, inv2t, _ = prod.build_group_2T()
    c2t = prod.FastEpiCounter(n2t, mul2t, inv2t)
    epi_m207 = c2t.count_epi("LRLR", True)["total"]
    epi_unnegated = c2t.count_epi("LRLR", False)["total"]
    if (epi_m207 == 240) and (epi_unnegated == 48) and (epi_unnegated != epi_m207):
        failures.append("FAULT3_DETECTED: dropping -I_2 twist collapses m207 Gamma(3) lift from Epi(2T)=240 to 48")

    for msg in failures:
        print(msg)

    if len(failures) == 3:
        print("ALL_3_PLANTED_FAULTS_DETECTED_EXITING_1")
        return 1

    print(f"UNEXPECTED_CONTROL_COUNT: {len(failures)}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
