# Expectation, Q0083 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_2026-11-26_exhaustive_pure_listening_pro3_tower_chirality_and_boundary.md (refiles Q0066). Read: the card,
the queue record, and this seat's own verdict on Q0066.

What this seat will compute with its own code (relays/claims/banking/q0083_own.py):
- S the step kernels K_m = ker(G_m -> G_{m-1}) for m = 3..9, exactly, by its own method (not the card's jet recipe):
  G_2 from its Schreier relators; K_m is the normal closure in G_m of the relators of G_{m-1}. Each generator is checked
  to translate every fibre of O_{3^m} -> O_{3^(m-1)}, so K_m is elementary abelian and its rank is the F_3-dimension of
  the conjugation-closed span of the translations. A presentation of G_m is carried up to the next level. Expected ranks
  [2, 2, 3, 7, 7, 7, 12] and |G_9| = 24 * 3^40, if the runner's memory and time allow level 9. Otherwise the ranks
  through level 8.
- C the C = R^-1 L sectors on O_729. Expected 17 498 and 17 495, as already banked in this seat's Q0066 verdict.
- W the top eigenvalue below 6 of the six-move sum on the card's five seeds: (3,3,3) mod 27 and 81; (0, 5, 5 r_5) mod 125
  and, reading the same seed, mod 625; (7, 14, 7 r_7) mod 343. Expected 2 sqrt(5 + 4 cos(pi/M)) at each, as in this
  seat's Q0005 verdict on the largest orbits. Also the mod-243 freeze (5.67208641029 < 5.91904400495).
- X on X_omega: z(w) from the q-series of eta^4 (based at the cusp 0 as the card writes), Psi_q and D_+-, the quadratic norm
  and g_{4,+-}(q) by quadrature over the six translates of F. Expected 8 pi^2 / sqrt(3) for every q, by the conformal
  argument, if z maps X_omega onto a hexagonal torus with Omega_LR = 1. Expected [8.0897, 50.2550, 55.1418] if the
  basepoint reading matches the card's. Less certain: a different reading moves the quartic values.
- The overlap maxima as arithmetic on these numbers.
Not decidable as filed, expected: the Clifford certificate (H_m, L_m, b_4, y_3 and Phi are not defined on the card), the
2I leaves (A_1, B_2, the 9 leaves and non_cusp_halving are not defined), and quad_wake_k9 ("non-affine vector fields"
without coordinates).
Expected verdict: RETURN for those undefined parts, with everything above recomputed. ACCEPT only if those parts turn
out to rest on premises this seat may read.
Failing control: the step recursion with one relator of G_2 dropped, which must break the count (|G_m| no longer equal
to the product), or a planted second-period lattice for X.
