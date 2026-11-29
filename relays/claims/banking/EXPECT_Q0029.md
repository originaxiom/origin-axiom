# Expectation, Q0029 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: the non-commutative two-counts Weil unfolding, the Markoff tree Jacobian cubic and the P-775 step ratios
(agy/cusp-action-2026-11-20, c636884fabf0), read alone as M71 allows: the claim card only. D8: its premises include B1881,
which is main's verification of the web seat's relays, not this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0029_own.py), numerically where the card is exact
(numpy and mpmath, tolerances stated in the lines):
- A the Weil register at r = 1 as written for N in {3, 5, 7, 9, 15, 27} and the odd primes to 23: the relations of
  hom_comm_ok; the primes where H_1, H_2 pair iso-spectrally under W_hat_6, and the rest; tr C_3 and (d_0, d_1, d_2) for
  N = 3^k, k = 1..5; the eighteen sector spectra against the roots of the card's polynomials.
  Expected [5, 13, 17], [3, 7, 11, 19, 23], i sqrt 3 with d_1 - d_2 = 2, all eighteen matching.
- B the Jacobian of W_{6,tr} (sympy): the SOS form, the cubic identity and its peak value; the positive Markoff triples to
  Vieta depth 7 (count), those with a repeated eigenvalue, and the factored charpolys at (3, 3, 6) and (3, 6, 15).
  Expected 65 and [[3, 3, 3]].
- C the (u, v) chart: T_1, T_2 against F_L, F_R, the invariance of Omega, S^-1 (L^m R^m) S = (L^m R^m)^-1, m = 1..5.
- D closed orbits by Newton's method in mpmath: the LLRR shapes and V(LLRR) - 4 Catalan; the step ratios of the excess
  volume for the five (H, P) pairs at the card's k against lambda_+; the bronze trace polynomial from the fixed points of
  T_1^3 T_2^3, built numerically and rounded to integers, and its root in (54, 55).
  Expected as stated; if this seat cannot find the card's geometric orbits it will say so, not guess.
Failing control: W_hat_- built from R^T in place of R (which is not R's image under rho), which must break [W_hat_+, W_hat_-] = 0.
Expected verdict: ACCEPT if all reproduce.
