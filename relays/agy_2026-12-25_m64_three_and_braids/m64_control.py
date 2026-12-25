#!/usr/bin/env python3
"""
Standalone Pure-Stdlib Negative Control (M64 — Fronts A, B, C).

Strictly pure Python standard library ONLY (fractions, sys):
  - Zero third-party imports (no numpy, sympy, mpmath, snappy).
  - Zero producer imports, zero importlib, zero sys.path mutation.
  - Zero float, zero complex, zero lambda anywhere in AST.
  - Verifies three concrete planted faults (one per front) in exact integer/rational
    arithmetic and exits with code 1 and zero stderr when all 3/3 planted faults are caught.
"""

from fractions import Fraction
import sys


def exact_eta_111(m, q):
    """Exact Botvinnik-Gilkey / Hsieh rational cubic formula for eta_D(L(m; 1, 1, 1); q) on odd m."""
    q = q % m
    if q == 0:
        return Fraction(0, 1)
    if q <= (m - 1) // 2:
        return Fraction(q * (m * m - 4 * q * q + 3), 24 * m)
    q2 = m - q
    return -Fraction(q2 * (m * m - 4 * q2 * q2 + 3), 24 * m)


def mat_mul_2x2(A, B):
    return [
        [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
        [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
    ]


def poly_mod_phi3(coeffs):
    """Exact integer remainder of polynomial (highest-degree first) modulo z^2 + z + 1."""
    rem = list(coeffs)
    while len(rem) >= 3:
        lead = rem.pop(0)
        rem[0] -= lead
        rem[1] -= lead
    return rem


def main():
    faults_caught = 0
    total_faults = 3

    # ------------------------------------------------------------------
    # PLANTED FAULT 1 (Front A — P-912 / P-919):
    # (a) Bogus claim that the 2-version subset {0, +1} at p = 3 is anomaly-free, AND
    # (b) Bogus claim that the linear-IR-clean subset {1, 2, 4} at p = 7 is Dai-Freed clean.
    # ------------------------------------------------------------------
    subset_p3 = (0, 1)
    su5_anom_p3 = (4 * sum(subset_p3)) % 3
    subset_p7 = (1, 2, 4)
    ir_p7 = (4 * sum(subset_p7)) % 7
    df_p7 = 15 * sum(exact_eta_111(7, q) for q in subset_p7)
    df_p7_nonzero_mod1 = (df_p7.numerator % df_p7.denominator) != 0
    if su5_anom_p3 != 0 and ir_p7 == 0 and df_p7_nonzero_mod1:
        faults_caught += 1
        print(
            f"[FAULT 1 CAUGHT] Front A: p=3 {{0,1}} has Z_3-SU(5)^2={su5_anom_p3} (mod 3) != 0; "
            f"p=7 {{1,2,4}} passes linear IR ({ir_p7} mod 7) but fails Dai-Freed 15*eta={df_p7} != 0 (mod 1)"
        )

    # ------------------------------------------------------------------
    # PLANTED FAULT 2 (Front B — P-910 Center of B_3 & L^6 P vs L^2 P L P L P):
    # (a) Bogus claim that B(Delta^2)(-1) = +I_2 (instead of half-turn h = -I_2), AND
    # (b) Bogus claim that L^6 P has finite 3-fold cyclic branched cover (Phi_3 does not divide P).
    # ------------------------------------------------------------------
    B1_m1 = [[1, 1], [0, 1]]
    B2_m1 = [[1, 0], [-1, 1]]
    Delta_m1 = mat_mul_2x2(mat_mul_2x2(B1_m1, B2_m1), B1_m1)
    Delta2_m1 = mat_mul_2x2(Delta_m1, Delta_m1)
    I2 = [[1, 0], [0, 1]]
    # Exact reduced Burau polynomial of L^6 P = [1^6, -2^6] = (z^5 - z^4 + z^3 - z^2 + z - 1)^2
    p_l6p = [1, -2, 3, -4, 5, -6, 5, -4, 3, -2, 1]
    rem_l6p = poly_mod_phi3(p_l6p)
    # Exact reduced Burau polynomial of L^2 P L P L P = 8^3_6 = (z - 1)^2 (z^2 - z + 1)^2
    p_836 = [1, -4, 8, -10, 8, -4, 1]
    rem_836 = poly_mod_phi3(p_836)
    if Delta2_m1 != I2 and rem_l6p == [0, 0] and rem_836 != [0, 0]:
        faults_caught += 1
        print(
            f"[FAULT 2 CAUGHT] Front B: B(Delta^2)(-1)={Delta2_m1} != +I_2; "
            f"P_(L^6 P) mod Phi_3={rem_l6p} (b1>0) while P_(8^3_6) mod Phi_3={rem_836} != 0"
        )

    # ------------------------------------------------------------------
    # PLANTED FAULT 3 (Front C — P-906 & B2074 Half-Turn Lift on 3-Fold Cover):
    # Bogus claim that the half-turn lift h_tilde on the 3-fold cover acts trivially
    # (3 even, 0 odd) or is self-cancelling in a single B2074 version (SU(3)^3 = 0).
    # ------------------------------------------------------------------
    # Exact 3x3 permutation matrices of D_3 = S_3 on the 3 sheets {0, 1, 2}:
    # tau: s -> (s + 1) mod 3; h_tilde: s -> (-s) mod 3 (fixes sheet 0, swaps sheets 1 and 2).
    h_perm = [[1 if j == (-i) % 3 else 0 for j in range(3)] for i in range(3)]
    tau_perm = [[1 if j == (i + 1) % 3 else 0 for j in range(3)] for i in range(3)]
    # Check exact dihedral law h * tau * h == tau^2 = tau^-1 on 3x3 matrices!
    def mul3(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    h_sq = mul3(h_perm, h_perm)
    I3 = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    dihedral_ok = mul3(mul3(h_perm, tau_perm), h_perm) == mul3(tau_perm, tau_perm)
    tr_h = h_perm[0][0] + h_perm[1][1] + h_perm[2][2]
    # Since h^2 = I_3, eigenvalues are in {+1, -1}: n_+ + n_- = 3 and n_+ - n_- = tr(h) = 1 => n_+ = 2, n_- = 1!
    n_even = (3 + tr_h) // 2
    n_odd = (3 - tr_h) // 2
    single_version_su3_cubed = 2 * (n_odd - n_even)
    if h_sq == I3 and dihedral_ok and (n_even, n_odd) != (3, 0) and single_version_su3_cubed != 0:
        faults_caught += 1
        print(
            f"[FAULT 3 CAUGHT] Front C: D_3 lift has tr(h_tilde)={tr_h} -> "
            f"(n_even={n_even}, n_odd={n_odd}) != (3, 0), single-version SU(3)^3={single_version_su3_cubed} != 0"
        )

    print(f"Control summary: {faults_caught}/{total_faults} planted faults caught.")
    if faults_caught == total_faults:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
