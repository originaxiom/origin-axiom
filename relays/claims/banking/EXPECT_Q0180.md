# Expectation, Q0180 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0180.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, 700f75395bc3), read
alone as M71 allows: the claim card only, with its queue record. D8: it rests on B1966, B2004, B2007, B2011, B2014 and
Q0008 (fam2-v1-unset-01's) and touches A07, A08, C05, C07, P-630, P-876, P-882, P-887, S01; none is this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0180_own.py, reusing its own Q0173 construction of
O_27, O_81, K_27, Q_216 and the Fix(C) Schur complements), from the card's definitions:
- E1: k = F_5[d]/(d^2 - 2), reps_13, w, periph, planes (6), spin_64, vec_16(r), the 120 even and 128 odd weights; for
  (r, eps_mu) in ((0, +1), (0, -1), (1, +1), (1, -1)) the odd weights with a zero mode (xi = 0) (expected [8, 0, 0, 0]),
  d^2 (expected [64, 0, 0, 0]), and the least non-zero |xi| with its multiplicity (expected [0, 1/10, 1/20, 1/20] and
  [8, 12, 6, 6], read here as the least |xi| over every weight and mode and the number of weights attaining it, d's
  weights counting at 0); the Lagrangian domain read from the card's own argument, not re-proved;
- E2: omega_w^(r) for the 120 even weights in both registers; the zero-mode channels (expected [12, 8]); the 360 x 360
  Hessian blocks H_kin(omega_w) = Sigma_DN(6I - W_6) + omega_w I_3 on O_27, O_81 and Q_216 with nullities [12, 8] and
  ranks [348, 352]; the least positive omega_w / 2 pi (expected [1/5, 1/10]) and the positive channels ([108, 112]);
  1_3^T J_F^eff = 1^T J_core for W_6 and Y_1 (exactly, with rational sources); the Gauss test on the four sheet-lifted
  channels as the card states it, where this seat can read which channels these are;
- E3: M_hat(0) on 1_3^perp: on O_27 its eigenvalue (expected 948519/620512, twice) and zero skew part on O_27 and O_81;
  on Q_216 the skew part's eigenvalues and the card's zero-frequency ratio 81352950437731118226128 /
  1977993448647072314681363; |mu_hat_1| = |mu_hat_2|.
Not recomputed: E4's Haar scrambling.
Failing control: the sheet lift dropped from vec_16 (r = 1 read as r = 0), which must move E1's and E2's counts, exit 1.
Expected verdict: ACCEPT if these reproduce; any item whose reading the card leaves open will be named.
