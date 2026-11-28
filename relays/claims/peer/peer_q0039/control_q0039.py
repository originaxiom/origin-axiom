#!/usr/bin/env python3
"""Failing control (P1 plant) for Q0039 peer verification: omits the orientation character w
on the odd-level m000 projective representation V9, confirming h^1(m000; V9) = 0 so no
first-order projective deformation exists without w. Zero AST float literals, exits 1 with 0 stderr.
"""
import sys
import sympy as sp


def main() -> int:
    # Build exact Z[1/2] m000 O(3,1) holonomy and check untwisted h^1(m000; V9) mod 1277
    m = sp.Matrix([[1, 0, 1, -sp.Rational(1, 2)],
                   [0, 1, 1,  sp.Rational(1, 2)],
                   [0, 0, 1,  1],
                   [0, 0, 0,  1]])
    n = sp.Matrix([[1, 0, 0, 0],
                   [4, 1, 0, 0],
                   [2, 1, 1, 0],
                   [1, 1, 0, 1]])
    u0 = n * m.inv()
    u1 = m * u0 * m.inv()
    A = u0.inv() * u1
    B = u0
    T0 = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2), 0, sp.Rational(1, 2)],
                    [sp.Rational(3, 2), -sp.Rational(1, 2), 2, -sp.Rational(5, 2)],
                    [0, 0, 1, sp.Rational(1, 2)],
                    [0, 0, 0, 1]])
    p = 1277
    def modp(M):
        return sp.Matrix(M.rows, M.cols, lambda i, j: (sp.Rational(M[i, j]).p * pow(sp.Rational(M[i, j]).q, -1, p)) % p)
    mA, mB, mT = modp(A), modp(B), modp(T0)
    I4 = sp.eye(4)
    Z4 = sp.zeros(4, 4)
    # Cocycle matrix for <a, b, t | t a t^-1 = b a, t b t^-1 = a> with NO orientation twist w (P1 plant):
    # t a = b a t -> (T - B) z_a - I z_b + (I - B A) z_t = 0
    # t b = a t   -> (-I) z_a + T z_b + (I - A) z_t = 0
    coc = sp.Matrix.vstack(
        sp.Matrix.hstack(mT - mB, -I4, I4 - mB * mA),
        sp.Matrix.hstack(-I4, mT, I4 - mA),
    )
    Bmat = sp.Matrix.vstack(mA - I4, mB - I4, mT - I4)
    from sympy.polys.matrices import DomainMatrix
    rk_coc = DomainMatrix.from_Matrix(coc).to_field().convert_to(sp.GF(p)).rank()
    rk_B = DomainMatrix.from_Matrix(Bmat).to_field().convert_to(sp.GF(p)).rank()
    h1_no_w = (12 - rk_coc) - rk_B
    if h1_no_w == 0:
        print("CONTROL_FAIL_EXPECTED: P1 plant without orientation character w gives h1(m000; rho_1) = 0 (no non-split extension)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
