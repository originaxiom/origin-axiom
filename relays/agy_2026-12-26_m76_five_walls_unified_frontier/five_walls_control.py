#!/usr/bin/env python3
"""Pure-stdlib exact-rational negative control for the Five-Walls Unified Frontier Suite.

Uses ONLY fractions.Fraction and sys (0 float, 0 complex, 0 lambda in AST).
Plants 3 non-tautological exact-rational faults covering Wall 4, Wall 2, and Wall 1
and exits rc=1 iff all 3 are caught cleanly.
"""

from fractions import Fraction
import sys


def mat_mul(a, b):
    n = len(a)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            acc = Fraction(0, 1)
            for k in range(n):
                acc += a[i][k] * b[k][j]
            row.append(acc)
        out.append(tuple(row))
    return tuple(out)


def mat_trace(a):
    acc = Fraction(0, 1)
    for i in range(len(a)):
        acc += a[i][i]
    return acc


def check_wall4_a4_perm_rep(claimed_order_st):
    """Exact rational check of PSL(2, F_3) = A_4 action on P^1(F_3) = {0, 1, 2, inf}:
    T: (0 1 2)(inf), S: (0 inf)(1 2), so (S T)^3 == I.
    """
    # Permutation matrices 4x4 over Q
    zero = Fraction(0, 1)
    one = Fraction(1, 1)
    # T maps 0->1, 1->2, 2->0, 3->3
    t_mat = (
        (zero, zero, one, zero),
        (one, zero, zero, zero),
        (zero, one, zero, zero),
        (zero, zero, zero, one),
    )
    # S maps 0->3, 3->0, 1->2, 2->1
    s_mat = (
        (zero, zero, zero, one),
        (zero, zero, one, zero),
        (zero, one, zero, zero),
        (one, zero, zero, zero),
    )
    eye = (
        (one, zero, zero, zero),
        (zero, one, zero, zero),
        (zero, zero, one, zero),
        (zero, zero, zero, one),
    )
    st = mat_mul(s_mat, t_mat)
    cur = eye
    k = 0
    while k < claimed_order_st:
        cur = mat_mul(cur, st)
        k += 1
    if cur != eye:
        return 1
    # Also ensure strictly minimal order (not identity at step 1)
    if st == eye:
        return 1
    return 0


def check_wall2_zq_character_kernel(q_mod, claimed_same_val, claimed_diff_val):
    """Exact rational check of normalized orientation-symmetric Z_q character kernel K_q:
    For q >= 3, K_q(same +- mod q) == (q^2 - 2) / (2 * (q^2 - 1)), K_q(diff) == -1 / (q^2 - 1).
    """
    q2 = Fraction(q_mod * q_mod, 1)
    one = Fraction(1, 1)
    two = Fraction(2, 1)
    exact_same = (q2 - two) / (two * (q2 - one))
    exact_diff = -one / (q2 - one)
    if claimed_same_val != exact_same or claimed_diff_val != exact_diff:
        return 1
    return 0


def check_wall1_sl3_meeting_identity(a_mat, b_mat, claimed_c_d, claimed_c_f, claimed_c_ab):
    """Exact rational check of unique n=3 identity: 3 Tr(D^2) - Tr(F^2) == 2 Tr(A^2) Tr(B^2)."""
    n = 3
    ab = mat_mul(a_mat, b_mat)
    ba = mat_mul(b_mat, a_mat)
    tr_ab = mat_trace(ab)
    d_mat = []
    f_mat = []
    for i in range(n):
        d_row = []
        f_row = []
        for j in range(n):
            diag_corr = (Fraction(2, 3) * tr_ab) if i == j else Fraction(0, 1)
            d_row.append(ab[i][j] + ba[i][j] - diag_corr)
            f_row.append(ab[i][j] - ba[i][j])
        d_mat.append(tuple(d_row))
        f_mat.append(tuple(f_row))
    d_t = tuple(d_mat)
    f_t = tuple(f_mat)
    tr_d2 = mat_trace(mat_mul(d_t, d_t))
    tr_f2 = mat_trace(mat_mul(f_t, f_t))
    tr_a2 = mat_trace(mat_mul(a_mat, a_mat))
    tr_b2 = mat_trace(mat_mul(b_mat, b_mat))
    lhs = claimed_c_d * tr_d2 + claimed_c_f * tr_f2
    rhs = claimed_c_ab * tr_a2 * tr_b2
    if lhs != rhs:
        return 1
    return 0


def main():
    a_sl3 = (
        (Fraction(1, 1), Fraction(2, 1), Fraction(-1, 1)),
        (Fraction(3, 1), Fraction(-2, 1), Fraction(1, 1)),
        (Fraction(-1, 1), Fraction(4, 1), Fraction(1, 1)),
    )
    b_sl3 = (
        (Fraction(2, 1), Fraction(-1, 1), Fraction(3, 1)),
        (Fraction(1, 1), Fraction(0, 1), Fraction(-2, 1)),
        (Fraction(4, 1), Fraction(1, 1), Fraction(-2, 1)),
    )
    # Clean baseline must pass all 3 with 0 errors
    clean_errs = (
        check_wall4_a4_perm_rep(3)
        + check_wall2_zq_character_kernel(3, Fraction(7, 16), Fraction(-1, 8))
        + check_wall1_sl3_meeting_identity(a_sl3, b_sl3, Fraction(3, 1), Fraction(-1, 1), Fraction(2, 1))
    )
    if clean_errs != 0:
        sys.exit(2)

    # Plant 3 non-tautological exact-rational faults:
    # Fault 1 (Wall 4): wrong order 2 instead of 3 for S*T in A_4
    f1 = check_wall4_a4_perm_rep(2)
    # Fault 2 (Wall 2): wrong Z_3 same-class weight 1/2 instead of 7/16
    f2 = check_wall2_zq_character_kernel(3, Fraction(1, 2), Fraction(-1, 8))
    # Fault 3 (Wall 1): wrong coefficient 2 instead of 3 on Tr(D^2) in n=3 meeting identity
    f3 = check_wall1_sl3_meeting_identity(a_sl3, b_sl3, Fraction(2, 1), Fraction(-1, 1), Fraction(2, 1))

    if f1 + f2 + f3 == 3:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
