#!/usr/bin/env python3
"""Planted-Fault Failing Control for Peer Review of Q0190 (exits 1, zero stderr).

Plants three independent structural faults and confirms each breaks Q0190's invariants:
1. Fault 1 (Dropping surjectivity filter on pi_1(M) -> 2T): Counting all homomorphisms instead
   of surjective ones falsely admits every manifold via the trivial map (1199/1199 != 384/1199,
   and m006 jumps from 0 to >= 1).
2. Fault 2 (Corrupting hypercharge block exponents from (-2, 3) to (-1, 1)): Collapses the
   global group kernel from Z_6 (order 6) to the trivial group (order 1).
3. Fault 3 (Replacing diag(2, 2, 2, -3, -3) by non-traceless diag(1, 1, 1, -1, -1)): Violates
   Tr(Y) = 0 in sl_5 and shifts Tr_5(T_3^2) / Tr_5(Q^2) away from 3/8.
"""

from fractions import Fraction
import json
import pathlib
import sys

import verify_q0190 as vq


HERE = pathlib.Path(__file__).resolve().parent


def main() -> int:
    vq._check_ast_hygiene()
    snap_data = json.loads((HERE / "own_q0190_snappy332_le6.json").read_text(encoding="utf-8"))
    rows = snap_data["rows"]
    grp_2t = vq._build_cayley_sl2_f3()

    # Locate m006 (known from B993 to have 0 surjections onto 2T):
    m006_row = None
    for r in rows:
        if r[0] == "m006":
            m006_row = r
            break
    if m006_row is None:
        return 0

    # Fault 1: Omitting surjectivity requirement gives > 0 homomorphisms on m006:
    surj_m006 = vq.count_surjections(grp_2t, m006_row[2], m006_row[3], 1)
    hom_m006 = vq.count_surjections(grp_2t, m006_row[2], m006_row[3], 0)
    fault1_detected = (surj_m006 == 0) and (hom_m006 > 0)

    # Fault 2: Wrong block exponents (-1, 1) collapse kernel order from 6 to 1:
    ker_bad = []
    for al in (Fraction(0), Fraction(1, 3), Fraction(2, 3)):
        for be in (Fraction(0), Fraction(1, 2)):
            for m in range(6):
                q = Fraction(m, 6)
                d1 = (al - q) - ((al - q).__floor__())
                d2 = (be + q) - ((be + q).__floor__())
                if d1 == 0 and d2 == 0:
                    ker_bad.append((al, be, q))
    fault2_detected = len(ker_bad) == 1

    # Fault 3: Perturbed diagonal diag(1, 1, 1, -1, -1) breaks tracelessness and 3/8:
    y_bad = [Fraction(1), Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)]
    tr_bad = sum(y_bad)
    t3_diag = [Fraction(0), Fraction(0), Fraction(0), Fraction(1, 2), Fraction(-1, 2)]
    q_bad = [t3_diag[i] - y_bad[i] / 6 for i in range(5)]
    ratio_bad = sum(x * x for x in t3_diag) / sum(x * x for x in q_bad)
    fault3_detected = (tr_bad != 0) and (ratio_bad != Fraction(3, 8))

    if fault1_detected and fault2_detected and fault3_detected:
        print(
            f"CONTROL CAUGHT ALL 3 FAULTS: m006_hom={hom_m006}!=0, "
            f"bad_kernel_order={len(ker_bad)}!=6, bad_ratio={ratio_bad.numerator}/{ratio_bad.denominator}!=3/8"
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
