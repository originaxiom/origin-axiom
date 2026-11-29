# Expectation, Q0077 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: the punctured-torus cusp commutator, the Lichnerowicz-Weitzenbock law, J_hat_cusp chirality on K_27, and the mod-729
H_6 curvature (agy/cusp-action-2026-11-20, 11645d0641c4), read alone as M71 allows: the claim card only.

This seat will compute, with its own code (relays/claims/banking/q0077_own.py), numerically where the card is exact:
- E1 over Z (sympy): R^-1 L = C, L^-1 R = C^-1, tau K_cusp tau = K_cusp^-1, Omega's pullback signs under tau; on the bundles
  B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}) (built on O_243): [W_+^(C), W_-^(C)] = 0, both commuting with C, and the law
  W_norm|_q^2 = 3 Pi_q + Pi_q T_cusp Pi_q in each sector; ord(L) in G_2, [L^4, R^4] = K_cusp^-3, K_p(3, 3, 6); on the active
  72-dim block of B_{0, 1}, M_0 and T_cusp's quotient (x + 3) x^2 (x - 3)^4. Expected as stated.
- E2 on all six B_{j, m} (m = 1, 2): J_hat_cusp's common core (19) and its sector quotients N_0, N_+, N_- (in eps_m x), the
  trace difference Tr_{q=1} - Tr_{q=2} on B_{0, 1} (-18), and the commutator ranks rk[Pi_q W_norm Pi_q, Pi_q J_hat Pi_q] on
  the active block ([18, 14, 16]).
- E3 at k = 6 (mod 729): |G_6|, |H_6|, |[H_6, H_6]|, the invariants of H_6^ab, |A_6|, [A_6, L_6] = 1, |[A_6, A_6]|, its meeting
  with H_6, the invariants of A_6^ab and of A_6 / <[A_6, A_6], [C, A_6]>; for the bundles Ind_{H_6}^{G_6}(chi), the C-sector
  dimensions by Frobenius traces (the [74, 71, 71] core, the [23, 24, 25] summands) as far as this seat can define them from
  the card, and said where it cannot. Expected 114791256, 2187, 27, [3, 3, 9], 531441, 3, [3, 3, 3, 3, 9, 9, 27], [3, 3, 9].
Failing control: J_hat_cusp built with K_cusp in place of K_cusp^-1 (the tau-even current), which must lose the sign asymmetry.
Expected verdict: ACCEPT if all reproduce.
