#!/usr/bin/env python3
"""Standalone 3-Fault Negative Control for AGY-W8 (B2031 F(tau) - 4 A(tau) Closed Form & kappa = 1).

100% pure Python stdlib. Zero shared imports with producer or countercheck.
Zero floats, zero complex literals, zero lambdas.
Plants 3 concrete faults against AGY-W8 and verifies each is caught from explicit matrix/algebraic
constructions (Guardrail 2 compliant), exiting with code 1 and 0 stderr bytes:
  - Fault 1: Omitting the |a_0|^2 e^{-2 L_2} cusp term from the j, k Kahler cross-term coefficient
    introduces a relative shift of (4 pi^2 / 25) e^{-2 L_2} > 1/100 at L_2 = 2 (proved via pure-Fraction
    bounds on pi > 314/100 and e^4 < 55).
  - Fault 2: Setting kappa = 2 instead of kappa = 1 in the explicit 5 x 5 matrix operator O_2 built
    over sparse Z[zeta_5] (all 25 Weyl-Heisenberg matrices D_5(a, b) constructed explicitly!) breaks
    Plancherel isometry ((1/5) tr(O_2 O_2^dag) - 25 == 3 != 0), breaks Weyl inversion ((1/5) tr(O_2) - 1 == 1 != 0),
    and leaves a nonzero explicit matrix trace tr(P_odd @ row_2) == 2 != 0 on the odd 2-block!
  - Fault 3: Claiming pure holomorphic theta b-sums on channels j, k survive at E = 1/10 or E = 1/5
    is refuted by exact integer modular congruence: 0 of 8 modes survive in Z[zeta_5].
"""

from fractions import Fraction
import sys


def sd_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, Fraction(0)) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def sd_mul(a, b):
    out = {}
    for ea, va in a.items():
        for eb, vb in b.items():
            e = (ea + eb) % 5
            out[e] = out.get(e, Fraction(0)) + va * vb
    return {k: v for k, v in out.items() if v != 0}


def sd_conj(a):
    return {(-e) % 5: v for e, v in a.items()}


def sd_scale(a, q):
    fq = Fraction(q)
    if fq == 0:
        return {}
    return {e: v * fq for e, v in a.items()}


def sd_as_rational(a):
    """Reduce sparse dict mod 1 + z + z^2 + z^3 + z^4; raise if non-rational."""
    c4 = a.get(4, Fraction(0))
    vals = [a.get(k, Fraction(0)) - c4 for k in range(4)]
    if any(v != 0 for v in vals[1:]):
        raise RuntimeError(f"Expected rational cyclotomic reduction, got {vals}")
    return vals[0]


def build_explicit_D5_sparse(a, b):
    """Explicit 5 x 5 matrix D_5(a, b) = zeta_5^{3 a b} X^a Z^b using sparse dict Q(zeta_5) entries."""
    M = [[{} for _ in range(5)] for _ in range(5)]
    for y in range(5):
        x = (y + a) % 5
        M[x][y] = {(3 * a * b + b * y) % 5: Fraction(1)}
    return M


def mat5_mul(A, B):
    out = [[{} for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for k in range(5):
            if not A[i][k]:
                continue
            for j in range(5):
                if B[k][j]:
                    out[i][j] = sd_add(out[i][j], sd_mul(A[i][k], B[k][j]))
    return out


def mat5_dag(A):
    return [[sd_conj(A[j][i]) for j in range(5)] for i in range(5)]


def mat5_tr(A):
    acc = {}
    for i in range(5):
        acc = sd_add(acc, A[i][i])
    return sd_as_rational(acc)


def main():
    caught = 0

    # Fault 1: Omitting |a_0|^2 e^{-2 L_2} at L_2 = 2 changes c_jk by (4 pi^2 / 25) e^{-2 L_2} > 1/100!
    fact = 1
    e_hi = Fraction(1)
    for k in range(1, 8):
        fact *= k
        e_hi += Fraction(1, fact)
    e_hi += Fraction(1, fact * 7)
    e4_hi = e_hi ** 4
    pi_lo = Fraction(314, 100)
    rel_shift_lo = Fraction(4, 25) * (pi_lo * pi_lo) / e4_hi
    f1_caught = (e4_hi < Fraction(55) and rel_shift_lo > Fraction(1, 100))
    if f1_caught:
        caught += 1

    # Fault 2: Explicit 5 x 5 matrix construction of O_2 (kappa = 2), row_2, and P_odd = (I - P)/2!
    O2 = [[{} for _ in range(5)] for _ in range(5)]
    row2 = [[{} for _ in range(5)] for _ in range(5)]
    for a in range(5):
        for b in range(5):
            Dab = build_explicit_D5_sparse(a, b)
            wt = Fraction(2) if (a == 0 and b == 0) else Fraction(1)
            for i in range(5):
                for j in range(5):
                    if Dab[i][j]:
                        O2[i][j] = sd_add(O2[i][j], sd_scale(Dab[i][j], wt))
                        if a == 0:
                            row2[i][j] = sd_add(row2[i][j], sd_scale(Dab[i][j], wt))
    # Explicit odd projector P_odd = (I_5 - P_5) / 2
    P_odd = [[{} for _ in range(5)] for _ in range(5)]
    for x in range(5):
        P_odd[x][x] = sd_add(P_odd[x][x], {0: Fraction(1, 2)})
        P_odd[x][(-x) % 5] = sd_add(P_odd[x][(-x) % 5], {0: Fraction(-1, 2)})

    planch_defect = mat5_tr(mat5_mul(O2, mat5_dag(O2))) / Fraction(5) - Fraction(25)
    rec0_defect = mat5_tr(O2) / Fraction(5) - Fraction(1)
    odd_row_trace = mat5_tr(mat5_mul(P_odd, row2))
    f2_caught = (planch_defect == Fraction(3) and rec0_defect == Fraction(1) and odd_row_trace == Fraction(2))
    if f2_caught:
        caught += 1

    # Fault 3: Claim pure holomorphic theta b-sum survives at E = 1/10 or E = 1/5 on channels j, k!
    surv_1_10_or_1_5 = 0
    checked_modes = 0
    for a in (1, 2, 3, 4):
        for n1 in range(-4, 5):
            for n2 in range(-4, 5):
                m1 = Fraction(5 * n1 + 3 * a, 5)
                m2 = Fraction(5 * n2 - a, 5)
                E = Fraction(1, 2) * (m1 * m1 + m2 * m2)
                if E in (Fraction(1, 10), Fraction(1, 5)):
                    checked_modes += 1
                    kb = Fraction(-a) + 3 * m1 - m2
                    if int(kb) % 5 == 0:
                        surv_1_10_or_1_5 += 1
    f3_caught = (checked_modes > 0 and surv_1_10_or_1_5 == 0)
    if f3_caught:
        caught += 1

    print(f"F1_omit_a0_term_rel_shift_lo={rel_shift_lo}_gt_1pct={f1_caught}")
    print(f"F2_explicit_5x5_kappa2_planch_defect={planch_defect}_rec0_defect={rec0_defect}_odd_row_trace={odd_row_trace}_caught={f2_caught}")
    print(f"F3_holomorphic_jk_modes_at_1_10_or_1_5={checked_modes}_surviving={surv_1_10_or_1_5}_caught={f3_caught}")
    print(f"AGY_W8_CONTROL_CAUGHT={caught}/3")
    sys.exit(1 if caught == 3 else 0)


if __name__ == "__main__":
    main()
