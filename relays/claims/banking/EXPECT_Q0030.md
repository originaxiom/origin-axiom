# Expectation, Q0030 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: the Klein-four Hensel section, the Legendre gap law and mod-2187 plateau, the diagonal Weil bundles (+6), and the
curved-Moser secular cancellation (agy/cusp-action-2026-11-20, 71a8e0c4449f), read alone as M71 allows: the claim card only.

This seat will compute, with its own code (relays/claims/banking/q0030_own.py):
- E1 in scaled coordinates: |G_2|; the layers L_k = ker(G_k -> G_{k-1}) for k = 3..7 by a random Schreier-Sims on numpy
  permutations (|O_{3^7}| = 472392), their F_3-dimensions, log_3 |K_k|, |G_7|; the cubing ranks (L_3 -> L_4, L_6 -> L_7);
  wake, naive_wake and gaps; the section S_k's size against 2 * 9^(k-2); the Hensel series Phi_eps to a stated degree and
  v_3 of its coefficients against |alpha| - 1. Expected [2, 2, 3, 7, 7], 24 * 3^21, (2, 7), [3, 5, 6, 8, 10, 11].
- E2 the grid (k, m) in {3, 4, 5} x {1, 2, 3}: |Fix C_tr|, |O_{3^k}|, the H_q dims by traces; on O_27 (x) Weil(N, 1), N = 3, 5:
  the commutators, the dims and the moments M_q (n = 1..4); r = 0, 2 on O_27 (x) Weil(3, r). Expected index +6,
  [72, 75, 69], [118, 121, 121], [78, 69, 69], [72, 69, 75].
- E3 the Moser maps at the fixed points of RL, RRLL, RRRLLL (the last from the Im w > 0 cycle): tr J, and the Wirtinger mixed
  derivatives of V_per o Phi_lin and V_per o Phi at 0, computed exactly through a xi-eta jet (D_BW's Wirtinger derivatives in
  closed form). Expected 5, 18, sil_lin = ln 2 (276 - 52 i), zeros for Phi, bronze > 1 and < 1e-45.
- E4 the neck fits on the neck-spliced branch: this seat expects the same obstacle as in Q0029 (the card gives the
  continuation but not how the k_0 orbit is found) and will say so if it cannot find it.
Failing control: Phi_{1,1} set to 0 (Phi = Phi_lin), which must leave sil's mixed derivative non-zero.
Expected verdict: ACCEPT if all reproduce; RETURN if E4's branch cannot be built from the card.
