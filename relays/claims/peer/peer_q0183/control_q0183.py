#!/usr/bin/env python3
"""Standalone Planted-Fault Negative Control for Peer Verification of Card Q0183 (0 of 19).

Verifies three independent counterfactual collapses on the sheet-doublet spinor current law
(exits 1 with 0 stderr bytes when all three planted faults trigger as expected):
1. Fault 1 (Erasing sigma_3 L^2 polarization): Assigning a momentum-independent constant spinor
   polarization to both p = +1/4 and q = -1/4 yields nonzero temporal matrix element 1 != 0 on the
   lowest pair and lowers the nu = +1/2 minimum |p| + |q| from 2 down to 1/2.
2. Fault 2 (Dropping Z_4 sheet lift): Untwisted periodic momenta p = m, q = n give meridian character
   +1 != -1 (failing to match the half-integral lifted sheet root) and hit zero momentum at m = n = 0.
3. Fault 3 (Chirality-flipping vertex sigma_1 instead of temporal identity I_2): Replacing I_2 by
   sigma_1 gives u(-1/4)^dagger sigma_1 u(+1/4) = 1 != 0 on the lowest pair (1/4, -1/4).
"""

import ast
from fractions import Fraction
import pathlib
import sys


def _verify_ast_hygiene() -> int:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    bad = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad += 1
        if isinstance(node, ast.BoolOp):
            for val in node.values:
                if isinstance(val, ast.Constant) and isinstance(val.value, bool):
                    bad += 1
        if isinstance(node, ast.Lambda):
            bad += 1
    return bad


def main() -> int:
    if _verify_ast_hygiene() != 0:
        return 0

    # Fault 1: Erasing sign(a) polarization gives u_const = (1, 0) for all momenta:
    u_const = (1, 0)
    fault1_lowest_overlap = u_const[0] * u_const[0] + u_const[1] * u_const[1]
    fault1_min_pos_half = min(
        abs(Fraction(4 * m_v + 1, 4)) + abs(Fraction(4 * m_v - 1, 4))
        for m_v in range(-10, 11)
        if fault1_lowest_overlap != 0
    )

    # Fault 2: Untwisted periodic momenta p = m, q = n have meridian multiplier (+1)^* (+1) = +1 != -1:
    untwisted_phase = 1 * 1
    untwisted_has_zero_mode = any(m_v == 0 for m_v in range(-2, 3))

    # Fault 3: Replacing I_2 by sigma_1 = [[0, 1], [1, 0]] between u(-1/4) = (0, 1) and u(+1/4) = (1, 0):
    u_up = (1, 0)
    u_dn = (0, 1)
    sig1_u_up = (u_up[1], u_up[0])
    fault3_sig1_overlap = u_dn[0] * sig1_u_up[0] + u_dn[1] * sig1_u_up[1]

    if (
        fault1_lowest_overlap == 1
        and fault1_min_pos_half == Fraction(1, 2)
        and untwisted_phase != -1
        and untwisted_has_zero_mode
        and fault3_sig1_overlap == 1
    ):
        print(
            f"CONTROL_EXPECTED_COLLAPSE: erased-polarization overlap={fault1_lowest_overlap} (min={fault1_min_pos_half} < 2), "
            f"untwisted phase={untwisted_phase} (!= -1), sigma_1 overlap={fault3_sig1_overlap} (!= 0) -> exiting 1"
        )
        return 1

    print("UNEXPECTED: counterfactual controls did not trigger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
