#!/usr/bin/env python3
r"""
Pure-Stdlib Negative Control (M71 Suite — Fronts 1, 2, 3).

Imports strictly fractions.Fraction and sys (0 third-party libraries, 0 AST float/complex/lambda).
Computes exact rational witnesses across all three fronts and intentionally evaluates three
non-tautological planted mathematical faults, exiting with status 1 and 0 stderr bytes when
all 3 / 3 planted faults are detected.
"""

from fractions import Fraction
import sys


def mat_mul(left, right):
    n = len(left)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            acc = Fraction(0)
            for k in range(n):
                acc += left[i][k] * right[k][j]
            row.append(acc)
        out.append(row)
    return out


def mat_sub(left, right):
    n = len(left)
    return [[left[i][j] - right[i][j] for j in range(n)] for i in range(n)]


def mat_trace(mat):
    acc = Fraction(0)
    for i in range(len(mat)):
        acc += mat[i][i]
    return acc


def det3(m):
    t0 = m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
    t1 = m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
    t2 = m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    return t0 - t1 + t2


def eval_word_3(word, mat_a, mat_b):
    cur = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    for ch in word:
        cur = mat_mul(cur, mat_a if ch == "a" else mat_b)
    return cur


def rank_exact(rows):
    n_rows = len(rows)
    n_cols = len(rows[0])
    mat = [[Fraction(v) for v in r] for r in rows]
    piv = 0
    for col in range(n_cols):
        found = -1
        for r in range(piv, n_rows):
            if mat[r][col] != 0:
                found = r
                break
        if found == -1:
            continue
        if found != piv:
            mat[piv], mat[found] = mat[found], mat[piv]
        scale = mat[piv][col]
        for j in range(col, n_cols):
            mat[piv][j] /= scale
        for r in range(n_rows):
            if r != piv and mat[r][col] != 0:
                factor = mat[r][col]
                for j in range(col, n_cols):
                    mat[r][j] -= factor * mat[piv][j]
        piv += 1
        if piv == n_rows:
            break
    return piv


def fault_1_front1_chiral_seed_and_lp_covariance():
    """Planted fault: claim aababb vs aabbab vanishes on SL(3, Z) or is P-invariant."""
    mat_a = [
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(0)],
    ]
    mat_b = [
        [Fraction(1), Fraction(2), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(1)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    if det3(mat_a) != Fraction(1) or det3(mat_b) != Fraction(1):
        raise AssertionError("Witness matrices must lie in SL(3, Z)")
    comm = mat_sub(mat_mul(mat_a, mat_b), mat_mul(mat_b, mat_a))
    delta_w6 = mat_trace(
        mat_sub(eval_word_3("aababb", mat_a, mat_b), eval_word_3("aabbab", mat_a, mat_b))
    )
    if delta_w6 != -det3(comm):
        raise AssertionError("Exact M_3 Procesi-Sibirskii identity failed")
    delta_l = mat_trace(
        mat_sub(
            eval_word_3("aababb", mat_a, mat_mul(mat_a, mat_b)),
            eval_word_3("aabbab", mat_a, mat_mul(mat_a, mat_b)),
        )
    )
    delta_p = mat_trace(
        mat_sub(eval_word_3("aababb", mat_b, mat_a), eval_word_3("aabbab", mat_b, mat_a))
    )
    if delta_l != delta_w6 or delta_p != -delta_w6:
        raise AssertionError("Exact SL(3, Z) {L, P}-covariance failed")
    planted_claims_zero_or_p_invariant = (delta_w6 == Fraction(0)) or (delta_p == delta_w6)
    return not planted_claims_zero_or_p_invariant


def fault_2_front2_three_kind_two_round_cancellation():
    """Planted fault: claim two rounds of odd-swap F restore the 3-kind parity permutation."""
    m_odd = [
        [Fraction(0), Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
    ]
    ident = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)],
    ]
    m_odd_2 = mat_mul(m_odd, m_odd)
    m_odd_3 = mat_mul(m_odd_2, m_odd)
    m_odd_6 = mat_mul(m_odd_3, m_odd_3)
    if m_odd_3 != ident or m_odd_6 != ident:
        raise AssertionError("3-cycle parity action must have order 3 and divide 6")
    planted_claims_2round_restores_kinds = m_odd_2 == ident
    return not planted_claims_2round_restores_kinds


def fault_3_front3_e38_commuting_sl3_claim():
    """Planted fault: claim g_0 = sl_3 (+) sl_2 (+) gl_1 of E(3, 8) has kernel dim >= 8 on g_{-2}."""
    # Exact action of the 12 basis generators of g_0 on the 3-dim even translation space g_{-2} = C^3:
    # 8 basis elements of sl_3 act faithfully as 3x3 traceless matrices;
    # 3 basis elements of sl_2 act as 0; 1 grading element Z acts as -2 * I_3.
    cols = []
    # Off-diagonal sl_3 generators (6)
    for i in range(3):
        for j in range(3):
            if i != j:
                col = [Fraction(0)] * 9
                col[3 * i + j] = Fraction(1)
                cols.append(col)
    # Diagonal Cartan sl_3 generators (2)
    for i in range(2):
        col = [Fraction(0)] * 9
        col[3 * i + i] = Fraction(1)
        col[3 * (i + 1) + (i + 1)] = Fraction(-1)
        cols.append(col)
    # 3 sl_2 generators act trivially on g_{-2}
    for _ in range(3):
        cols.append([Fraction(0)] * 9)
    # Grading generator Z acts as -2 * I_3 on g_{-2}
    col_z = [Fraction(0)] * 9
    for i in range(3):
        col_z[3 * i + i] = Fraction(-2)
    cols.append(col_z)

    # Transpose to 9 x 12 matrix for exact rational rank
    rows = [[cols[c][r] for c in range(12)] for r in range(9)]
    rk = rank_exact(rows)
    ker = 12 - rk
    if rk != 9 or ker != 3:
        raise AssertionError("Exact rank/kernel of E(3, 8) g_0 on g_{-2} must be 9 / 3")
    planted_claims_commuting_sl3 = ker >= 8
    return not planted_claims_commuting_sl3


def main():
    checks = [
        ("fault_1_front1_chiral_seed_and_lp_covariance", fault_1_front1_chiral_seed_and_lp_covariance()),
        ("fault_2_front2_three_kind_two_round_cancellation", fault_2_front2_three_kind_two_round_cancellation()),
        ("fault_3_front3_e38_commuting_sl3_claim", fault_3_front3_e38_commuting_sl3_claim()),
    ]
    caught = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        tag = "CAUGHT" if ok else "MISSED"
        print(f"  [CONTROL] {name}: {tag}")
    print(f"M71 negative control summary: caught {caught}/{len(checks)} planted faults.")
    if caught == len(checks):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
