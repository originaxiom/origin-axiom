#!/usr/bin/env python3
"""Standalone Pure-Stdlib Failing Control for Card AGY-C116 (Refiles Q0104 E2+E4 split; 0 of 19).

1. Wrong rho(sigma) = +1 (in place of -1) breaks the Z[omega] intertwining identity
   2 * W_chg - W_neu == 0 (gives (-4, 0) != (0, 0) in Z[omega] = Z + Z * omega).
2. Unquotiented ord_{C_243}(L^2) / 2 = 27 != 9 = M_ab on C_243 at mod 243.
"""
import ast
import pathlib
import sys


def main():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float literal forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda literal forbidden")
    # Exact Z[omega] arithmetic as (a, b) = a + b*omega (omega^2 = -1 - omega):
    # Under true rho(sigma) = -1: W_chg coeff = (-1)*(-1 - omega) + (-1)*omega = (1, 0) => 2*(1,0) - (2,0) = (0,0).
    # Under perturbed rho(sigma) = +1: W_chg coeff = (+1)*(-1 - omega) + (+1)*omega = (-1, 0).
    wrong_chg = (-1 + 0, -1 + 1)
    diff_zomega = (2 * wrong_chg[0] - 2, 2 * wrong_chg[1])
    f1 = (diff_zomega != (0, 0))
    # Direct raw ord(L^2) on C_243 starting at (3, 3, 6):
    x, y, z = 3, 3, 6
    steps = 0
    while True:
        x, y, z = x, z, (x * z - y) % 243
        x, y, z = x, z, (x * z - y) % 243
        steps += 1
        if (x, y, z) == (3, 3, 6):
            break
    # Raw ord(L^2) on (3, 3, 6) mod 243 is 54 -> half is 27 != 9
    f2 = (steps // 2 == 27)
    if f1 and f2:
        print(f"CONTROL_EXPECTED_COLLAPSE: rho(sigma)=+1 gives 2W_chg-W_neu={diff_zomega}!=(0,0) and raw ord(L^2)/2={steps//2} != 9 at mod 243 -> exiting 1")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
