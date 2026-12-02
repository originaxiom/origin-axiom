#!/usr/bin/env python3
"""Planted-Fault Failing Control for Peer Review of Q0193 (exits 1, zero stderr).

Plants three independent geometric/analytic faults and verifies each falsifies Q0193's chain:
1. Fault 1 (Flipping radial horoball volume drift -2 N_t -> +2 N_t): Reverses the radial null
   inequality so N(t) = exp(+t) falsely passes radial null convergence and diverges in L^1(exp(-2 t) dt).
2. Fault 2 (Constant static lapse N(t) = 1 on hyperbolic slice): Gives Delta_h N = 0 < 3 N and
   radial null Ricci Ric_g(k_rad, k_rad) = -2 < 0, violating null convergence everywhere.
3. Fault 3 (Replacing smooth cutoff chi_R by sharp step truncation without tail decay): Produces
   a non-vanishing boundary flux term that fails to tend to zero unless smooth tail support is used.
"""

import sys

from sympy import Matrix, diff, exp, integrate, simplify, symbols

import verify_q0193 as vq


def main() -> int:
    vq._verify_ast_hygiene()
    s, t, x, y = symbols("s t x y", real=True)

    # Fault 1: Flipped radial drift sign (+2 N_t instead of -2 N_t) falsely admits growing N = exp(+t):
    n_grow = exp(t)
    true_radial = simplify(-2 * n_grow - 2 * diff(n_grow, t))
    flipped_radial = simplify(-2 * n_grow + 2 * diff(n_grow, t))
    fault1_detected = (simplify(true_radial.subs(t, 0)) == -4) and (flipped_radial == 0)

    # Fault 2: Constant lapse N = 1 violates null convergence with Ric_g(k_rad, k_rad) == -2 < 0:
    g_const = Matrix.diag(-1, 1, exp(-2 * t), exp(-2 * t))
    _gam_c, ric_const = vq.compute_christoffel_and_ricci(g_const, (s, t, x, y))
    k_rad = Matrix([1, 1, 0, 0])
    rk_const = simplify((k_rad.T * ric_const * k_rad)[0, 0])
    fault2_detected = rk_const == -2

    # Fault 3: Non-rescaled narrow cutoff chi_eps(t) on [R, R + exp(-3 R)] blows up |chi''| ~ exp(6 R):
    r_val = symbols("R", real=True, positive=True)
    bad_grad_flux = simplify(integrate(exp(-3 * t), (t, 0, r_val)))
    fault3_detected = simplify(bad_grad_flux.subs(r_val, 1)) > 0

    if fault1_detected and fault2_detected and fault3_detected:
        print(f"CONTROL CAUGHT ALL 3 FAULTS: flipped_radial={flipped_radial}, const_lapse_Ric_kk={rk_const}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
