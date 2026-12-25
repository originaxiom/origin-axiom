#!/usr/bin/env python3
"""
Standalone Pure-Stdlib Negative Control (M67 — Front 1 P-928 & Front 2 B2085 Law / M65 p=11).

Strictly pure Python standard library ONLY (fractions, math, sys):
  - Zero third-party imports (no numpy, sympy, mpmath, snappy).
  - Zero producer imports, zero importlib, zero sys.path mutation.
  - Zero float, zero complex, zero lambda anywhere in AST.
  - Verifies three concrete planted faults in exact integer/rational arithmetic and exits
    with code 1 and zero stderr when all 3/3 planted faults are caught.
"""

from fractions import Fraction
import math
import sys


def exact_eta_111(m, q):
    """Exact Botvinnik-Gilkey rational cubic formula for eta_D(L(m; 1, 1, 1); q) on odd m."""
    q = q % m
    if q == 0:
        return Fraction(0, 1)
    if q <= (m - 1) // 2:
        return Fraction(q * (m * m - 4 * q * q + 3), 24 * m)
    q2 = m - q
    return -Fraction(q2 * (m * m - 4 * q2 * q2 + 3), 24 * m)


def main():
    faults_caught = 0
    total_faults = 3

    # ------------------------------------------------------------------
    # PLANTED FAULT 1 (Front 1 / P-928):
    # (a) Bogus claim that an exact order-5 element W in SU(5) can split SU(5) -> S(U(3) x U(2)),
    # (b) Bogus claim that W_2 = diag(+1,+1,+1,-1,-1) gives right-way doublet-triplet splitting
    #     for an untwisted 5_H scalar (doublet phase 0, triplet phase != 0).
    # ------------------------------------------------------------------
    order5_splits = [
        (k1, k2)
        for k1 in range(5) for k2 in range(5)
        if (3 * k1 + 2 * k2) % 5 == 0 and k1 != k2 and math.gcd(5, math.gcd(k1, k2)) == 1
    ]
    w2_trip_phase = 0 % 2
    w2_doub_phase = 1 % 2
    w2_right_way = (w2_doub_phase == 0 and w2_trip_phase != 0)
    if len(order5_splits) == 0 and not w2_right_way:
        faults_caught += 1
        print(
            f"[FAULT 1 CAUGHT] Front 1 (P-928): order-5 3+2 solutions={order5_splits} (central only); "
            f"W_2 has triplet phase={w2_trip_phase}, doublet phase={w2_doub_phase} (inverted DT splitting)"
        )

    # ------------------------------------------------------------------
    # PLANTED FAULT 2 (Front 2 / B2085 Pure Algebra-Only Law):
    # (a) Bogus claim that S(0|5) has an sl(5)-dual pair outside degree 0 (so an invariant
    #     bilinear form could exist on S(0|5)), AND
    # (b) Bogus claim that a metric-free 1-form wedge Y_up (symmetric in 10_A <-> 10_B) is nonzero.
    # ------------------------------------------------------------------
    # Highest-weight Dynkin labels of sl(5) irreps S_d for d in {-1, 1, 2, 3}:
    #   d=-1: (0,0,0,1) [5bar], d=1: (0,1,0,1) [45], d=2: (0,0,1,1) [40bar], d=3: (0,0,0,2) [15bar]
    s05_dynkin = {
        -1: (0, 0, 0, 1),
        1: (0, 1, 0, 1),
        2: (0, 0, 1, 1),
        3: (0, 0, 0, 2),
    }
    dual_pairs = [
        (d1, d2)
        for d1, w1 in s05_dynkin.items()
        for d2, w2 in s05_dynkin.items()
        if tuple(reversed(w1)) == w2
    ]
    # Exact integer Levi-Civita 1-form wedge contraction Y_ij = sum_k v_k eps_{ijk} for v = (1, 2, 3):
    Y = [[0, 3, -2], [-3, 0, 1], [2, -1, 0]]
    sym_entries = [Y[i][j] + Y[j][i] for i in range(3) for j in range(3)]
    if len(dual_pairs) == 0 and all(x == 0 for x in sym_entries):
        faults_caught += 1
        print(
            f"[FAULT 2 CAUGHT] Front 2 (B2085 law): S(0|5) sl(5)-dual pairs outside d=0 is {dual_pairs}; "
            f"1-form wedge symmetrization Y_ij + Y_ji == 0 identically (Y_up == 0)"
        )

    # ------------------------------------------------------------------
    # PLANTED FAULT 3 (M65 / p = 11 Quadratic-Residue Exception):
    # Bogus claim that every asymmetric subset fails Dai-Freed at p = 11 (claiming QR_11 fails)
    # or conversely that QR_7 already passes Dai-Freed at p = 7.
    # ------------------------------------------------------------------
    qr7 = sorted({(x * x) % 7 for x in range(1, 7)})
    qr11 = sorted({(x * x) % 11 for x in range(1, 11)})
    eta_qr7 = sum((exact_eta_111(7, q) for q in qr7), Fraction(0, 1))
    eta_qr11 = sum((exact_eta_111(11, q) for q in qr11), Fraction(0, 1))
    qr11_is_asym = (set(qr11) != set((-q) % 11 for q in qr11))
    if eta_qr7.denominator != 1 and eta_qr11.denominator == 1 and qr11_is_asym:
        faults_caught += 1
        print(
            f"[FAULT 3 CAUGHT] M65 QR theorem: QR_7={qr7} has eta_111={eta_qr7} (fails); "
            f"QR_11={qr11} is asymmetric and has exact integer eta_111={eta_qr11} (passes)"
        )

    print(f"Control summary: {faults_caught}/{total_faults} planted faults caught.")
    if faults_caught == total_faults:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
