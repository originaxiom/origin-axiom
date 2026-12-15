#!/usr/bin/env python3
"""AGY-W7 Standalone 3-Fault Control (0 of 19).

Pure stdlib (passes python3 -B and python3 -I -B with zero imports from producer).
Plants 3 explicit Step 7 faults; every fault is caught cleanly; exits 1 with 0 stderr.
Zero AST float/complex/BoolOp-bool/lambda.
"""

import ast
import pathlib
import sys
from fractions import Fraction

SCRIPT_PATH = pathlib.Path(__file__).resolve()


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def test_fault_1_static_nec() -> bool:
    """Fault 1: Claiming static hyperbolic slice a = a_0 obeys NEC (rho + p >= 0)."""
    a0 = Fraction(2, 1)
    lam = Fraction(7, 1)
    # From exact hyperbolic Friedmann equations at a' = a'' = 0:
    rho = -Fraction(3, 1) / (a0 * a0) - lam
    pres = Fraction(1, 1) / (a0 * a0) + lam
    nec_sum = rho + pres
    # Planted false claim: nec_sum >= 0
    return nec_sum < 0


def test_fault_2_radiation_vs_milne() -> bool:
    """Fault 2: Claiming backreacting radiation (C_rad = 3) satisfies vacuum Milne G^0_0 = 0."""
    t_val = Fraction(2, 1)
    # Exact radiation solution at C_rad = 3: a(t)^2 = t^2 + 2 t, a'(t)^2 = (t + 1)^2 / (t^2 + 2 t)
    a_sq = t_val * t_val + 2 * t_val
    da_dt_sq = (t_val + 1) * (t_val + 1) / a_sq
    g00_neg = Fraction(3, 1) * (da_dt_sq - 1) / a_sq
    # Must equal C_rad / a^4 = 3 / 64 != 0; planted false claim g00_neg == 0 fails:
    return g00_neg == Fraction(3, 64) and g00_neg != 0


def test_fault_3_euclidean_lambda0() -> bool:
    """Fault 3: Claiming Euclidean (sigma = +1, Lambda = 0) warped hyperbolic vacuum has a real slope."""
    sigma = 1
    min_lhs = None
    for num in range(-10, 11):
        for den in range(1, 6):
            fp = Fraction(num, den)
            lhs = fp * fp + sigma
            if min_lhs is None or lhs < min_lhs:
                min_lhs = lhs
    # Planted false claim: min_lhs == 0; true minimum over R is 1 > 0:
    return min_lhs == Fraction(1, 1) and min_lhs > 0


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    caught = 0
    if test_fault_1_static_nec():
        caught += 1
        print("FAULT_1_CAUGHT: static hyperbolic NEC rho+p = -1/2 < 0 (Lambda-independent)")
    if test_fault_2_radiation_vs_milne():
        caught += 1
        print("FAULT_2_CAUGHT: radiation G^0_0 = -3/64 != 0 breaks vacuum Milne")
    if test_fault_3_euclidean_lambda0():
        caught += 1
        print("FAULT_3_CAUGHT: Euclidean Lambda=0 first integral (f')^2 + 1 >= 1 > 0")
    print(f"AGY-W7 CONTROL SUMMARY: {caught}/3 planted faults caught; exiting 1 (0 of 19)")
    return 1 if caught == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
