#!/usr/bin/env python3
"""Standalone 3-fault negative control for PEER_Q0245 (exits 1, 0 stderr).

Injects three genuine operator-level faults with zero shared imports:
  F1: Omit parallel spinor rotation along the cusp meridian geodesic (alpha -> 0) => spatial trace drops 8 -> 0.
  F2: Replace sheet inverse j^-1 = -j by +j on mu^-1 => spatial sum cancels 8 -> 0 and temporal sum jumps 0 -> -8i.
  F3: Drop the H^3 Lichnerowicz spin-connection term (1/2) tanh^2(r/2) => exact polynomial heat PDE residual != 0.
Exits 1 cleanly (0 stderr) iff all three injected faults are caught loudly.
"""
from fractions import Fraction
import sys


def g_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def g_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def mat_mul_g(A, B):
    n = len(A)
    return [
        [
            (
                sum(g_mul(A[i][k], B[k][j])[0] for k in range(n)),
                sum(g_mul(A[i][k], B[k][j])[1] for k in range(n)),
            )
            for j in range(n)
        ]
        for i in range(n)
    ]


def mat_tr_g(A):
    return (sum(A[i][i][0] for i in range(len(A))), sum(A[i][i][1] for i in range(len(A))))


def kron_g(A, B):
    na, nb = len(A), len(B)
    out = []
    for i in range(na):
        for p in range(nb):
            row = []
            for j in range(na):
                for q in range(nb):
                    row.append(g_mul(A[i][j], B[p][q]))
            out.append(row)
    return out


def two_image_traces(drop_parallel_rot, flip_sheet_inv):
    i2 = [[(1, 0), (0, 0)], [(0, 0), (1, 0)]]
    s2 = [[(0, 0), (0, -1)], [(0, 1), (0, 0)]]
    j_mat = [[(0, 0), (-1, 0)], [(1, 0), (0, 0)]]
    i_j = [[g_mul((0, 1), x) for x in row] for row in j_mat]
    if drop_parallel_rot:
        u_sin_p = [[(0, 0), (0, 0)], [(0, 0), (0, 0)]]
        u_sin_m = [[(0, 0), (0, 0)], [(0, 0), (0, 0)]]
    else:
        u_sin_p = [[g_mul((0, 1), x) for x in row] for row in s2]
        u_sin_m = [[g_mul((0, -1), x) for x in row] for row in s2]
    j_inv = j_mat if flip_sheet_inv else [[(-x[0], -x[1]) for x in row] for row in j_mat]
    sp_v = kron_g(s2, i_j)
    tm_v = kron_g(i2, i_j)
    sp_sin = g_add(
        mat_tr_g(mat_mul_g(sp_v, kron_g(u_sin_p, j_mat))),
        mat_tr_g(mat_mul_g(sp_v, kron_g(u_sin_m, j_inv))),
    )
    tm_cos = g_add(
        mat_tr_g(mat_mul_g(tm_v, kron_g(i2, j_mat))),
        mat_tr_g(mat_mul_g(tm_v, kron_g(i2, j_inv))),
    )
    return sp_sin, tm_cos


def heat_pde_omit_lichnerowicz_term():
    # Evaluate exact rational residual of (d_s - d_r^2 - 2 coth r d_r - 3/2) k_s(r) / G
    # at rational point u = exp(r/2) = 2, r = 1, s = 1 (without the +(1/2) tanh^2(r/2) spin term!):
    # Since exact PDE with +(1/2) tanh^2(r/2) is identically 0, dropping it leaves residual = -(1/2) tanh^2(r/2) * A!
    # Compute full operator directly at (u=2, r=1, s=1) using exact rational derivatives of P/Q:
    def eval_poly_derivs(u_val, r_val, s_val):
        # P(u,r,s) = 2 u^2 (r(u^2+1) + s(u^2-1)), Q(u) = (u^2+1)(u^4-1), du/dr = u/2
        # Use dual/jet arithmetic (f, f_r, f_rr) over Fraction!
        def j_add(a, b):
            return (a[0] + b[0], a[1] + b[1], a[2] + b[2])

        def j_sub(a, b):
            return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

        def j_mul(a, b):
            return (
                a[0] * b[0],
                a[1] * b[0] + a[0] * b[1],
                a[2] * b[0] + Fraction(2) * a[1] * b[1] + a[0] * b[2],
            )

        def j_inv(a):
            inv0 = Fraction(1) / a[0]
            inv1 = -a[1] * inv0 * inv0
            inv2 = (Fraction(2) * a[1] * a[1] * inv0 - a[2]) * inv0 * inv0
            return (inv0, inv1, inv2)

        uj = (u_val, u_val / Fraction(2), u_val / Fraction(4))
        rj = (r_val, Fraction(1), Fraction(0))
        sj = (s_val, Fraction(0), Fraction(0))
        c1 = (Fraction(1), Fraction(0), Fraction(0))
        c2 = (Fraction(2), Fraction(0), Fraction(0))
        u2 = j_mul(uj, uj)
        u4 = j_mul(u2, u2)
        p_j = j_mul(j_mul(c2, u2), j_add(j_mul(rj, j_add(u2, c1)), j_mul(sj, j_sub(u2, c1))))
        q_j = j_mul(j_add(u2, c1), j_sub(u4, c1))
        a_j = j_mul(p_j, j_inv(q_j))
        # A_s = 2 u^2 (u^2 - 1) / Q
        a_s = (Fraction(2) * u_val * u_val * (u_val * u_val - Fraction(1))) / q_j[0]
        coth_r = (u4[0] + Fraction(1)) / (u4[0] - Fraction(1))
        # Operator WITHOUT +(1/2) tanh^2(r/2):
        res_bad = (
            a_s
            - a_j[0] / s_val
            - a_j[2]
            + (r_val / s_val) * a_j[1]
            - Fraction(2) * coth_r * (a_j[1] - (r_val / (Fraction(2) * s_val)) * a_j[0])
            - Fraction(3, 2) * a_j[0]
        )
        return res_bad

    return eval_poly_derivs(Fraction(2), Fraction(1), Fraction(1))


def main():
    sp_f1, _ = two_image_traces(True, False)
    caught_f1 = 1 if sp_f1 != (8, 0) else 0

    sp_f2, tm_f2 = two_image_traces(False, True)
    caught_f2 = 1 if (sp_f2 != (8, 0) and tm_f2 != (0, 0)) else 0

    res_f3 = heat_pde_omit_lichnerowicz_term()
    caught_f3 = 1 if res_f3 != Fraction(0) else 0

    print(
        f"CONTROL_Q0245: F1_no_spin_rot_spatial={sp_f1[0]} "
        f"F2_bad_sheet_inv_spatial={sp_f2[0]}_temporal_im={tm_f2[1]} "
        f"F3_no_lichnerowicz_res={res_f3} caught={caught_f1 + caught_f2 + caught_f3}/3"
    )
    if caught_f1 + caught_f2 + caught_f3 == 3:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
