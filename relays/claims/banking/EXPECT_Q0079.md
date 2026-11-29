# Expectation, Q0079 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-24_p649_m003_dirac_control_and_dirac_laplace_check.md (refiles Q0061).
Read: the card, the queue record, and this seat's own verdict and script on Q0061.

This seat will compute, with its own code (relays/claims/banking/q0079_own.py):
- E exactly over Z[w]: det A_3 = det B_3 = 1; the m003 relator; the peripheral words lambda_3, mu_3^-1 on rho_1, rho_2
  against (+[[1, 2w], [0, 1]], -[[1, 2], [0, 1]]) and (-[[1, 2w], [0, 1]], -[[1, 2], [0, 1]]); the dual basis of 2 Z[w]
  and the shifted half-integer minima 1/(2 sqrt 3); m004's l_4 = -[[1, 2 + 4w], [0, 1]]; the ratio 2.0; Phi_3's identities
  g_3 conj(A_3) g_3^-1 = B_3(-A_3), g_3 conj(B_3) g_3^-1 = Y_2 and the inverse words. Expected as stated.
- D this seat's own Hejhal collocation for the Dirac operator as the card defines it: cusp modes psi_mu as written, mu
  over the shifted dual lattice the peripheral signs give, points on horoballs at the card's heights pulled into the
  Ford domain by group words, and the spinor law through conj(k(gamma, P)). Then sigma_1 at lambda = 0 on (m003, rho_1)
  and (m004, rho_1), the dips of sigma_1 near the card's m003 eigenvalues (and their negatives on rho_2), and m004's five
  Dirac eigenvalues, each at two heights.
- M the same for m004's scalar Maass cusp forms: the four r_n. Then the 140 gaps and the closest, against 0.00648875.
Expected: the exact parts as stated. The spectral parts are expected to reproduce if this seat's reading of the spinor
law and lattice shift is the card's. If this seat's collocation does not converge or certify, that will be said, and
the verdict will name what was and was not recomputed.
Failing control: the spinor law without conj (k in place of conj k), which must lose the dips.
