#!/usr/bin/env python3
"""Pure-stdlib exact-rational negative control for M74 (P-961).

Uses ONLY fractions.Fraction and sys (0 float, 0 complex, 0 lambda in AST).
Plants 3 non-tautological exact-rational faults and exits rc=1 iff all 3 are caught.
"""

from fractions import Fraction
import sys


def mat_mul_2x2(a, b):
    return (
        (a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]),
        (a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]),
    )


def cf_matrix(a_int):
    return (
        (Fraction(a_int, 1), Fraction(1, 1)),
        (Fraction(1, 1), Fraction(0, 1)),
    )


def lr_pair_matrix(a_int, b_int):
    l_pow = ((Fraction(1, 1), Fraction(a_int, 1)), (Fraction(0, 1), Fraction(1, 1)))
    r_pow = ((Fraction(1, 1), Fraction(0, 1)), (Fraction(b_int, 1), Fraction(1, 1)))
    return mat_mul_2x2(l_pow, r_pow)


def check_cf_lr_identity(syllables, claimed_trace):
    """Check prod L^{a_{2k-1}} R^{a_{2k}} == prod C(a_j), det == 1, trace == claimed."""
    m_cf = ((Fraction(1, 1), Fraction(0, 1)), (Fraction(0, 1), Fraction(1, 1)))
    for aj in syllables:
        m_cf = mat_mul_2x2(m_cf, cf_matrix(aj))
    m_lr = ((Fraction(1, 1), Fraction(0, 1)), (Fraction(0, 1), Fraction(1, 1)))
    idx = 0
    while idx < len(syllables):
        m_lr = mat_mul_2x2(m_lr, lr_pair_matrix(syllables[idx], syllables[idx + 1]))
        idx += 2
    if m_cf != m_lr:
        return 1
    det_val = m_cf[0][0] * m_cf[1][1] - m_cf[0][1] * m_cf[1][0]
    if det_val != Fraction(1, 1):
        return 1
    tr_val = m_cf[0][0] + m_cf[1][1]
    if tr_val != claimed_trace:
        return 1
    return 0


def check_gauss_conditional_cdf(y_frac, k_max, claimed_cdf):
    """Exact rational telescoping check: sum_{a=1}^K (1+y)/((a+y)(a+1+y)) == K/(K+1+y)."""
    total = Fraction(0, 1)
    one = Fraction(1, 1)
    a = 1
    while a <= k_max:
        fa = Fraction(a, 1)
        total += (one + y_frac) / ((fa + y_frac) * (fa + one + y_frac))
        a += 1
    if total != claimed_cdf:
        return 1
    return 0


def check_rademacher_and_mod2_orbit(syllables, claimed_psi, claimed_end_state):
    """Exact rational check of B2112 signed linking excess Psi and B2102 mod-2 parity orbit."""
    psi = Fraction(0, 1)
    idx = 0
    while idx < len(syllables):
        if idx % 2 == 0:
            psi += Fraction(syllables[idx], 1)
        else:
            psi -= Fraction(syllables[idx], 1)
        idx += 1
    if psi != claimed_psi:
        return 1
    p_m, q_m, r_m, s_m = 1, 0, 0, 1
    for aj in syllables:
        am = aj % 2
        p_m, q_m, r_m, s_m = (p_m * am + q_m) % 2, p_m, (r_m * am + s_m) % 2, r_m
    if (p_m, r_m) != claimed_end_state:
        return 1
    return 0


def main():
    sylls = (2, 1, 3, 2)
    # Exact check on clean baseline first (must pass all 3 with 0 faults):
    # C(2)C(1)C(3)C(2) = [[3,2],[1,1]] * [[7,3],[2,1]] = [[25,11],[9,4]], trace = 29,
    # Psi = 2 - 1 + 3 - 2 = 2, and [[25,11],[9,4]] mod 2 = [[1,1],[1,0]] -> first col (1, 1).
    clean_state = (1, 1)

    y_rat = Fraction(3, 7)
    k_val = 9
    exact_cdf = Fraction(k_val, 1) / (Fraction(k_val + 1, 1) + y_rat)

    clean_errs = (
        check_cf_lr_identity(sylls, Fraction(29, 1))
        + check_gauss_conditional_cdf(y_rat, k_val, exact_cdf)
        + check_rademacher_and_mod2_orbit(sylls, Fraction(2, 1), clean_state)
    )
    if clean_errs != 0:
        sys.exit(2)

    # Plant 3 non-tautological exact-rational faults:
    # Fault 1: Off-by-one trace mutation (30 instead of 29)
    f1 = check_cf_lr_identity(sylls, Fraction(30, 1))
    # Fault 2: Wrong Gauss conditional denominator K/(K + y) instead of K/(K + 1 + y)
    wrong_cdf = Fraction(k_val, 1) / (Fraction(k_val, 1) + y_rat)
    f2 = check_gauss_conditional_cdf(y_rat, k_val, wrong_cdf)
    # Fault 3: Sign-flipped Rademacher linking excess (-2 instead of +2)
    f3 = check_rademacher_and_mod2_orbit(sylls, Fraction(-2, 1), clean_state)

    caught = f1 + f2 + f3
    if caught == 3:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
