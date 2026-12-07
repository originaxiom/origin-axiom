#!/usr/bin/env python3
"""Planted-fault control for Q0202 (exits 1 with 0 stderr)."""

import pathlib
import subprocess
import sys
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verify_q0202 as v


def main() -> int:
    failures = []
    # Fault 1: Omitting internal charge conjugation K_E flips J(I tensor T) sign to +1 instead of -1
    rc1 = v.main(["--omit-charge-conjugation"])
    if rc1 == 1:
        failures.append("FAULT1_DETECTED: omitting charge conjugation fails temporal-odd identity")

    # Fault 2: Real conjugation J_0 = I tensor K_E (without i sigma_2) gives J_0^2 = +I != -I and breaks c_j = i sigma_j commutation
    U_bad = sp.eye(4)
    c1 = sp.kronecker_product(sp.I * sp.Matrix([[0, 1], [1, 0]]), sp.eye(2))
    c1_conj = U_bad * c1.applyfunc(sp.conjugate) * U_bad
    if c1_conj != c1:
        failures.append("FAULT2_DETECTED: omitting i sigma_2 breaks spatial Dirac commutation")

    # Fault 3: Equal vs unequal occupation weights 1,2 produces nonzero net temporal source (-1 != 0)
    single = [(1, 0), (0, 0), (0, 0), (0, 0)]
    v_s = v.exact_two_charge_vector(single, False, apply_j=False)
    v_sm = v.exact_two_charge_vector(single, False, apply_j=True)
    jts, _ = v.expectation_pair(v_s)
    jtsm, _ = v.expectation_pair(v_sm)
    if (jts + 2 * jtsm) != 0:
        failures.append("FAULT3_DETECTED: unequal occupation 1,2 breaks temporal charge cancellation")

    for m in failures:
        print(m)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
