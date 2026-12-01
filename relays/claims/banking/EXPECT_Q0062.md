# Expectation, Q0062 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0062.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35),
read alone as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0062_own.py), what the card defines exactly:
- the axis of L R with L = [[1, 0], [1, 1]], R = [[1, 1], [0, 1]] as a geodesic of H: its end points and highest point,
  expected y = sqrt(5)/2; det(L R - I_2), expected -1;
- the constant 2 pi ln(2 / pi), expected -2.837378.
It will then check each of the six parts for what the card leaves undefined. Expected: V_1(x, y) (the rho_1-twisted 6D
potential), the 96 points of P30 on E_tau[30], the two-loop V_2, frame C's weight-3/2 Petersson norm ||c||_Pet, the
representation of pi_1(m004) in which bABaaBAb has cusp height 2 sqrt(3), and the 4D supergravity Kahler potential and
superpotentials (288 Gamma_0(2), 68 CM) are given by name or by reference only, so susy_2d_minima, frozen_x0_saddles,
v2_over_v1, b1974_pet_inc, m004_cusp_y, pure_sym_sv_roots and schur_tachyon_caught cannot be recomputed cold.
The card also bundles six statements of different kinds (potential minima, two-loop scaling, analytic monotonicity,
hyperbolic geometry, supergravity spectra), the defect main's settlement at 223abc58d returned in Q0022 and Q0051.
Failing control: L R replaced by L R^2 (trace 4), whose axis rises to sqrt(3), above sqrt(5)/2, exit 1.
Expected verdict: RETURN.
