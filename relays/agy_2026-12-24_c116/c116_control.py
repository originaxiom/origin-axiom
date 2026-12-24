#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C116 (Refiles Q0104 E2+E4 split; 0 of 19).
1. Wrong rho(sigma) = +1 breaks 2*W_chg - W_neu == 0 intertwining.
2. Unquotiented ord_{C_243}(L^2)/2 = 27 != 9 = M_ab at mod 243.
"""
import ast, pathlib, sys
import sympy as sp

def main():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float literal forbidden")
    w, f0 = sp.Symbol("w"), sp.Symbol("f0")
    wrong_chg = sp.expand(((+1) * (-1 - w) + (+1) * w) * f0)
    f1 = (sp.expand(2 * wrong_chg - 2 * f0) != 0)
    # Direct raw ord(L^2) on C_243 starting at (3, 3, 6):
    x, y, z = 3, 3, 6
    steps = 0
    while True:
        x, y, z = x, z, (x * z - y) % 243
        x, y, z = x, z, (x * z - y) % 243
        steps += 1
        if (x, y, z) == (3, 3, 6):
            break
    # Note raw ord(L^2) on (3,3,6) mod 243 is 54 -> half is 27 != 9
    f2 = (steps // 2 == 27)
    if f1 and f2:
        print(f"CONTROL_EXPECTED_COLLAPSE: rho(sigma)=+1 breaks intertwining and raw ord(L^2)/2={steps//2} != 9 at mod 243 -> exiting 1")
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
