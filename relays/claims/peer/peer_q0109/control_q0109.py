#!/usr/bin/env python3
"""Standalone failing control for Q0109 peer verification (exits 1 with no traceback; 0 of 19).

Computes all three pillars directly from the explicit symbolic matrices under one deliberate
mathematical perturbation per part:
  1. Cone-point Jacobian of T_{m+1} at (1, 1, 1) checked against unshifted (mu + 1)(mu^2 - (m^2 + 2) mu + 1);
  2. Six-cycle Jacobian J_{T_1^6} evaluated at shifted surface V = 1 (point (0, 0, sqrt(2))) checked against
     the V = 0 trace 1 + phi^6 + phi^(-6) = 19;
  3. Explicit 3x3 quaternion Yukawa matrix Y_S at alpha = 0 evaluated under flipped weight w_p = +1/8 instead
     of -1/8, breaking the closed-form exponent e12 - 2*e1 == 1/2.
Exits 1 cleanly with zero stderr when all three perturbations fail as required.
"""

import itertools
import sys
from fractions import Fraction

import sympy as sp


def cheb_u(n, var):
    if n == -2:
        return sp.Integer(-1)
    if n == -1:
        return sp.Integer(0)
    u0, u1 = sp.Integer(1), 2 * var
    if n == 0:
        return u0
    for _ in range(n - 1):
        u0, u1 = u1, sp.expand(2 * var * u1 - u0)
    return u1


def main():
    x, y, z, mu = sp.symbols("x y z mu")

    # 1. Perturbed T_{m+1} vs T_m at m = 1
    m_val = 1
    tm_pert = sp.Matrix([
        y,
        cheb_u(m_val, y) * z - cheb_u(m_val - 1, y) * x,
        cheb_u(m_val + 1, y) * z - cheb_u(m_val, y) * x,
    ])
    j_cone = tm_pert.jacobian([x, y, z]).subs({x: 1, y: 1, z: 1})
    cp_cone = sp.expand(j_cone.charpoly(mu).as_expr())
    want_cone = sp.expand((mu + 1) * (mu ** 2 - (m_val ** 2 + 2) * mu + 1))
    b1_ok = sp.expand(cp_cone - want_cone) == 0

    # 2. Perturbed V = 1 instead of V = 0 on T_1^6 at (0, 0, sqrt(1 + V))
    t1 = sp.Matrix([y, z, 2 * y * z - x])
    pt = sp.Matrix([0, 0, sp.sqrt(2)])
    jac6 = sp.eye(3)
    for _ in range(6):
        jac6 = sp.expand(t1.jacobian([x, y, z]).subs({x: pt[0], y: pt[1], z: pt[2]}) * jac6)
        pt = sp.Matrix([sp.expand(c) for c in t1.subs({x: pt[0], y: pt[1], z: pt[2]})])
    phi = (sp.Integer(1) + sp.sqrt(5)) / 2
    want_trace = sp.expand(1 + phi ** 6 + phi ** (-6))
    b2_ok = sp.expand(jac6.trace() - want_trace) == 0

    # 3. Perturbed w_p = +1/8 instead of -1/8 on explicit 3x3 matrix Y_S at alpha = 0
    i_u = sp.I
    q_j = sp.Matrix([[0, 1], [-1, 0]])
    q_i = sp.Matrix([[i_u, 0], [0, -i_u]])
    q_k = q_i * q_j
    basis = (q_j, q_i, q_k)
    s_v, p_v, r_v = sp.symbols("s p r")
    m00, m01, m10, m11 = sp.symbols("m00 m01 m10 m11")
    all_vars = (s_v, p_v, r_v, m00, m01, m10, m11)
    s_mat = sp.Matrix([[s_v, p_v], [r_v, -s_v]])
    m_grid = sp.Matrix([[m00, m01], [m10, m11]])
    y_mat = sp.Matrix(3, 3, lambda a, b: sp.expand(
        sum((basis[a].T * q_j * s_mat * basis[b])[u, v] * m_grid[u, v] for u in range(2) for v in range(2))
    ))
    vec_w = (
        Fraction(1, 8), Fraction(1, 8), Fraction(3, 8),
        Fraction(-1, 8), Fraction(1, 8), Fraction(1, 8), Fraction(3, 8),
    )
    e1_vals = []
    for a in range(3):
        for b in range(3):
            terms = sp.Poly(y_mat[a, b], *all_vars).terms()
            e1_vals.append(min(sum(k * w for k, w in zip(exps, vec_w)) for exps, c in terms if c != 0))
    e12_vals = []
    for rows in itertools.combinations(range(3), 2):
        for cols in itertools.combinations(range(3), 2):
            terms = sp.Poly(sp.expand(y_mat.extract(list(rows), list(cols)).det()), *all_vars).terms()
            nz = [sum(k * w for k, w in zip(exps, vec_w)) for exps, c in terms if c != 0]
            if nz:
                e12_vals.append(min(nz))
    m23_pert = min(e12_vals) - 2 * min(e1_vals)
    b3_ok = m23_pert == Fraction(1, 2)

    if b1_ok or b2_ok or b3_ok:
        print("CONTROL DID NOT FAIL: an intentional error went uncaught")
        return 0

    print(f"CONTROL FAILS AS REQUIRED: b1_ok={b1_ok}, b2_ok={b2_ok}, b3_ok={b3_ok} (m23_pert={m23_pert})")
    return 1


if __name__ == "__main__":
    sys.exit(main())
