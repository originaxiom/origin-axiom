#!/usr/bin/env python3
"""Standalone failing control for Card AGY-C73 (0 AST floats/complex; exits 1 with 0 traceback).

Applies two deliberate mathematical mutations to C73's algebraic claims:
  1. Replaces the mixed-sign cycling word M = L^-1 o R with L o R on (3, -3, -3) in E1;
  2. Replaces cos(pi/25) (T_5(v) - 16) with cos(2*pi/25) (T_5(v) + 16) in P_{5,4}(x) in E3, checking the top-root bracket.
"""
import sys
import sympy as sp


def main():
    # Mutation 1: L(R(3, -3, -3)) instead of L^-1(R(3, -3, -3))
    x0, y0, z0 = (3, -3, -3)
    rx, ry, rz = (z0, y0, y0 * z0 - x0)
    mut_m = (rx, rz, rx * rz - ry)
    cycle_ok = mut_m == (-3, 3, -3)

    # Mutation 2: T_5(v) + 16 instead of T_5(v) - 16 for the mod-625 top eigenvalue bracket
    t_sym = sp.Symbol("x")
    v_expr = t_sym**2 + sp.Rational(4, 1) / (t_sym**2) - 1
    t5_v = v_expr**5 - 20 * v_expr**3 + 80 * v_expr
    mut_poly = sp.Poly(sp.expand((t_sym**20) * ((t5_v + 16) ** 2 - 1280)), t_sym, domain=sp.ZZ)
    lo = sp.Rational(1989420, 10**6)
    hi = sp.Rational(1989421, 10**6)
    bracket_ok = mut_poly.eval(lo) * mut_poly.eval(hi) < 0

    verdict = cycle_ok and bracket_ok
    print("CONTROL_FAILED: mutated C73 claims evaluated to cycle_ok=%s, bracket_ok=%s" % (cycle_ok, bracket_ok))
    return 0 if verdict else 1


if __name__ == "__main__":
    sys.exit(main())
