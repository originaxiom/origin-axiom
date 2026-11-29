#!/usr/bin/env python3
"""Standalone 0-stderr failing control for Card A2-GENUS15-RANK2-DUALITY (Split 2C, 0 of 19).

Computes exact Q[[q^{1/15}]] odd q-series A, B, C, D of L_15 and tests the falsified opposite-sign
determinant identity A*D - B*C = 0 (true identity is A*D + B*C = 0). Must exit 1 with zero stderr.
"""
import sys
from fractions import Fraction


def qseries_L15_odd(j: int, kmax: int = 30):
    coeffs = {}
    du = Fraction(8 * j, 15)
    dv = Fraction(-j, 15)
    du -= round(du)
    dv -= round(dv)
    for m in range(-6, 7):
        u = m + du
        for n in range(-4, 5):
            v = n + dv
            qexp = u * u + u * v + 4 * v * v
            if qexp <= Fraction(kmax, 15):
                k15 = int(qexp * 15)
                coeffs[k15] = coeffs.get(k15, Fraction(0)) + v
    return {k: v for k, v in sorted(coeffs.items()) if v != 0}


def smul(s1, s2, kmax: int = 30):
    out = {}
    for k1, v1 in s1.items():
        for k2, v2 in s2.items():
            if k1 + k2 <= kmax:
                out[k1 + k2] = out.get(k1 + k2, Fraction(0)) + v1 * v2
    return {k: v for k, v in sorted(out.items()) if v != 0}


def sadd(s1, s2, sgn=1):
    out = dict(s1)
    for k, v in s2.items():
        out[k] = out.get(k, Fraction(0)) + sgn * v
    return {k: v for k, v in sorted(out.items()) if v != 0}


def main() -> int:
    ser = {j: qseries_L15_odd(j) for j in range(1, 8)}
    A, B = ser[6], ser[3]
    C = sadd(ser[1], ser[4], -1)
    D = sadd(ser[7], ser[2], +1)
    wrong_det = sadd(smul(A, D), smul(B, C), -1)
    ok = len(wrong_det) == 0
    print(f"CONTROL_FAIL: wrong_sign_AD_minus_BC_zero={ok} nonzero_terms={len(wrong_det)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
