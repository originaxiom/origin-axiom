# Expectation, Q0089 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-29_ul8_route1_mostow_boundary_cusp_jacobi_hierarchy_and_torsor_readout.md (new).
Read: the card and the queue record. Derivation only: no value is compared with a measured one.

This seat will compute, with its own code (relays/claims/banking/q0089_own.py), at 50 digits (mpmath):
- R Riley's relation, the longitude l = [[-1, -2 - 4w], [0, -1]], [a, l] = I, tau_c = 2 + 4w = 2 i sqrt 3, tau_c^2 = -12, exactly.
- Y psi_j and the Szego kernel as written, reading theta_1(z|tau) with period 1 in z (jtheta(1, pi z, e^(i pi tau))).
  Constants cancel in every ratio and in J. The wall: |det(-i[H_u, H_d])| below 1e-40 on the imaginary points. For
  s = +-1: ranks [3, 3, 3], s3/s1 against [0.0002680, 0.0004929, 0.0005132], the e-d split against 0.0412, |J(+1)|
  against 0.01145556, J(+1) + J(-1) below 1e-40.
- H 72 Haar U(3)^5 scramblings, read as Y_u -> U_Q Y_u V_u, Y_d -> U_Q Y_d V_d, Y_e -> U_L Y_e V_e (five unitaries): drift
  of the ratios and J, expected below 1e-12.
- F the F_3-averaged H_f: its ratios against [0.2013, 0.1102, 0.1102]. Whether 's3/s1' there is sqrt(lambda_min /
  lambda_max) or lambda_min / lambda_max is uncertain.
Failing control: J_H^(s) with exp(-2 pi i s / 3) in place of exp(2 pi i s / 3) for s = -1 only, which must break the
torsor.
Expected verdict: ACCEPT if the values reproduce under the period-1 theta reading; a convention mismatch would be
reported.
