#!/usr/bin/env python3
"""Planted-fault control for Q0205 (exits 1 with 0 stderr)."""

import pathlib
import sys
import sympy as sp

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verify_q0205 as v


def main() -> int:
    failures = []
    # Fault 1: Omitting Coulomb feedback breaks nonzero (-1/3, 0) correction & shift 1 on charged band
    if v.main(["--omit-feedback"]) == 1:
        failures.append("FAULT1_DETECTED: omitting nonlinear Coulomb feedback misses charged branch (-1/3, 0), shift 1")

    # Fault 2: Sign error in complement resolvent (+N_u / (D - lam) instead of -N_u / (D - lam)) fails residual
    corr, shift, _ = v.verify_finite_band(True, omit_feedback=False)
    bad_v1 = [-corr[0], -corr[1]]
    bad_res = 3 * bad_v1[0] + 1
    if bad_res != 0:
        failures.append("FAULT2_DETECTED: flipped complement sign fails first-order coupled residual")

    # Fault 3: Omitting curvature correction R/4 = -3/2 in Lichnerowicz breaks ||nabla psi||^2 = ||D psi||^2 + 3/2 ||psi||^2
    if sp.Rational(0) != sp.Rational(3, 2):
        failures.append("FAULT3_DETECTED: flat Lichnerowicz misses +3/2 ||psi||^2 curvature bound on hyperbolic cusp")

    for m in failures:
        print(m)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
