#!/usr/bin/env python3
"""Failing control for Q0012 peer verification: replaces every slope's positive exponents by the constant 1/2,
which trivially lies in the cone-point spectrum of T_1..T_8, falsifying the negative exclusion theorem.
Zero AST float literals, exits 1 with 0 stderr bytes.
"""
import math
import sys
from fractions import Fraction as Fr


def is_odd_mults(vals):
    pos = sorted({v for v in vals if v > 0})
    if not pos:
        return False
    den = 1
    for v in pos:
        den = math.lcm(den, v.denominator)
    g = 0
    for v in pos:
        g = math.gcd(g, int(v * den))
    fg = Fr(g, den)
    return all((v / fg).denominator == 1 and ((v / fg).numerator % 2 == 1) for v in pos)


def main() -> int:
    # Corrupted synthetic exponent table: constant 1/2 across all 41 slopes
    synth = [{Fr(1, 2)} for _ in range(41)]
    all_eq = sum(1 for s in synth if len(s) == 1)
    all_odd = sum(1 for s in synth if is_odd_mults(s))
    negative_holds = (all_eq == 0 and all_odd < 41)
    if not negative_holds:
        print(f"CONTROL_FAIL_EXPECTED: constant 1/2 exponent table fits cone-point spectrum on {all_eq}/41 lines")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
