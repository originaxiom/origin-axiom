# Expectation, Q0093 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: the spin-structure bijection, global mixed-sign Markoff descent, Chowla-Selberg 432 law, E_2_hat(omega) = 0 and the
level-3 Wronskian (agy/cusp-action-2026-11-20, 2382cd55fc5a), read alone as M71 allows: the claim card only. Its premises
include B1607, which holds this seat's W26; main's M71 directs banking all the same, and the verdict will say so.

This seat will compute, with its own code (relays/claims/banking/q0093_own.py; mpmath at 80 digits, exact integer series):
- E1 A_0, B_0, K_bdry; the four spin lifts: tr[A, B] and the triples; the sign action of n_L, n_R and Phi's equivariance with
  theta_L, theta_R; the group they generate on the three mixed lifts (order 6); theta_[1,1](0) = 0 and the three even ones
  non-zero. The descent: the mod-3 table, the identity (3a - 2)(9b^2 - 3a - 2) = 27ab^2 - 9a^2 - 18b^2 + 4 and its integer
  solutions with 1 <= a <= b, the sign of P(b) = a^2 + (2 - 3a) b^2 for 1 <= a <= b < c, a brute-force count of the solutions in
  [-3000, 3000]^3, and the descent of every one of them into (3, 3, 3) or the three mixed triples cycled by C.
  Expected [70, 210, 280], all descend.
- E2 |theta_00| = |theta_01| = |theta_10| at omega; mu_L^2 - mu_L + 1; |eta(omega)| against 3^(1/8) Gamma(1/3)^(3/2) / (2 pi);
  the 432 cube; exp(-l_sys) = (7 - 3 sqrt 5)/2 and exp(-pi sqrt 3) to 10^-6 and their ratio; the p-series identity
  theta_00^4 theta_01^4 theta_10^4 = 16 p prod (1 - p^(2n))^12 through p^60. Expected as stated.
- E3 the y^1 coefficient of c_0(2; y)^2 with c_0 as the card writes it, symbolically; E_2(omega) against 2 sqrt 3 / pi and
  E_2_hat(omega); theta_00^4 - theta_01^4 - theta_10^4 through p^60. Expected non-zero, 0 and 0 (this seat will report the
  coefficient it finds, whether or not it is the card's 2 pi zeta(3) / 45).
- E4 det J_Theta against 2 u^2 theta_00(u^3) prod (1 - u^(6n))^8 through u^180; (|det J(omega)| / |eta|^9)^3; the singular
  value ratios and their 10^-6 brackets; drift under five random bi-unitary scramblings. Expected 16, [481251, 481252],
  [412668, 412669].
Failing control: E_2_hat without its -3/(pi Im tau) term, and the spin lift with tr(A B) of the wrong sign; the first must
not vanish at omega and the second must leave x^2 + y^2 + z^2 = x y z.
Expected verdict: ACCEPT if all reproduce.
