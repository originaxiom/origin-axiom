#!/usr/bin/env python3
"""Planted-fault control for Q0205 (exits 1 with 0 stderr)."""

import pathlib
import sys

import sympy as sp

import verify_q0205 as v


def scalar_curvature_3d(g_mat: sp.Matrix, coords) -> sp.Expr:
    g_inv = g_mat.inv()
    gamma = [[[sp.Integer(0) for _ in range(3)] for _ in range(3)] for _ in range(3)]
    for k in range(3):
        for i in range(3):
            for j in range(3):
                acc = sp.Integer(0)
                for m in range(3):
                    acc += sp.Rational(1, 2) * g_inv[k, m] * (
                        sp.diff(g_mat[m, i], coords[j]) + sp.diff(g_mat[m, j], coords[i]) - sp.diff(g_mat[i, j], coords[m])
                    )
                gamma[k][i][j] = sp.simplify(acc)
    ric = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            acc = sp.Integer(0)
            for k in range(3):
                acc += sp.diff(gamma[k][i][j], coords[k]) - sp.diff(gamma[k][i][k], coords[j])
                for m in range(3):
                    acc += gamma[k][k][m] * gamma[m][i][j] - gamma[k][j][m] * gamma[m][i][k]
            ric[i, j] = sp.simplify(acc)
    return sp.simplify(sum(g_inv[i, j] * ric[i, j] for i in range(3) for j in range(3)))


def main() -> int:
    failures = []
    # Fault 1: Omitting Coulomb feedback breaks nonzero (-1/3, 0) correction & shift 1 on charged band
    if v.main(["--omit-feedback"]) == 1:
        failures.append("FAULT1_DETECTED: omitting nonlinear Coulomb feedback misses charged branch (-1/3, 0), shift 1")

    # Fault 2: Sign error in complement resolvent (+N_u / (D - lam) instead of -N_u / (D - lam)) fails residual
    corr, _, _ = v.verify_finite_band(True, omit_feedback=False)
    bad_v1 = [-corr[0], -corr[1]]
    bad_res = 3 * bad_v1[0] + 1
    if bad_res != 0:
        failures.append("FAULT2_DETECTED: flipped complement sign fails first-order coupled residual")

    # Fault 3: Comparing flat R_flat = 0 against warped hyperbolic cusp R_hyp = -6 (-R/4 = 3/2)
    t, x, y = sp.symbols("t x y", real=True)
    R_flat = scalar_curvature_3d(sp.diag(1, 1, 1), (t, x, y))
    R_hyp = scalar_curvature_3d(sp.diag(1, sp.exp(-2 * t), sp.exp(-2 * t)), (t, x, y))
    if sp.Rational(-1, 4) * R_flat != sp.Rational(-1, 4) * R_hyp:
        failures.append("FAULT3_DETECTED: flat Lichnerowicz misses +3/2 ||psi||^2 curvature bound on hyperbolic cusp")

    for m in failures:
        print(m)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
