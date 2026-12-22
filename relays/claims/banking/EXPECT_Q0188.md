# Expectation, Q0188 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0188.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05, new): a
distributed cylinder current loads the banked seam through the Poisson pairing. Read with its queue record and, for its
imported data, the cards Q0173, Q0180, Q0183 and Q0184 it names. D8: premises P-887, Q0008, Q0173, Q0180, Q0183,
Q0184 (queue cards this seat banked, not produced); none is this seat's work.

This seat's own script (relays/claims/banking/q0188_own.py; sympy, exact, mpmath for quadrature cross-checks) will:
1. Solve -u'' + w^2 u = C exp(-beta t), u(0) = phi, finite energy: check the stated zero-trace solutions at w > 0,
   beta != w; at beta = w; and at w = 0 (C(1 - exp(-beta t))/beta^2, flux C/beta, finite Dirichlet energy), and
   -u'(0) = w phi - C/(w + beta) in each case.
2. The pairing p = int_0^inf exp(-wt) j dt = C/(w + beta) (also at w = 0 with the constant solution).
3. On a 3-site model with S a Schur complement of K = 6I - W built from a positive core form with 1^T K = 0 (this
   seat builds its own instance; Q0173's banked core is not frozen on the card), check 1^T S = 0, 1^T J_eff =
   1^T J_core, the compatibility condition at w = 0 and invertibility of S + wI at w > 0.
4. The energy: (1/2) J_B^T K_BB^-1 J_B + (1/2) sum int j G_D j + (1/2)(J_eff + p)^T (S + wI)^+ (J_eff + p) equals
   (1/2) times the total pairing at the stationary solution (checked exactly on the model); the one-site zero-trace
   term C^2/(4 beta (w + beta)^2), by direct integration.
5. At w = pi, from Q0183's decaying amplitudes exp(-2 pi |a| t): total absolute momenta 1 and 2 give beta = 2 pi and
   4 pi and transfer factors 1/(3 pi) and 1/(5 pi); the (1/4, -1/4) pair has zero overlap (taken from Q0183, banked).
6. The scaling: a load quadratic in amplitudes gives an energy of degree four.
Expected verdict: ACCEPT if 1 to 6 hold; RETURN if an item needs Q0173's core data not stated on the card and the claim
depends on its values (only the structural identities are checked otherwise), or if a formula fails; REFUSE if the
flux or energy law is false.
Failing control (--control): the flux sign reversed (-u'(0) = w phi + C/(w + beta)), so item 1 fails; exit 1, no
traceback.
