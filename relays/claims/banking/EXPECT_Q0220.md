# Expectation for Q0220 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0220.md on the queue's branch (refiling Q0147, which I banked RETURN: the 72 GL(3, C) transformations,
the ratio vectors and their > 17% shift, and the active-choice rule were undefined). Imports: none. I open none of the
producer's files.

The refile defines the 6-component ratio vector r(K_L, K_R) (s_2/s_1, s_3/s_1 of W_1, W_2, W_3), the flat reference
(K_0 = (tr K_L / 3) I_3, K_R = I_3), the GL(3, C)^5 action, and the active rule (||v(R_j) - v_base||_inf > 1e-4 on
v = (r, |B|)), with R1 to R4. It does not say how the 72 quintuples come from the seeds; invariance under the stated
action is exact algebra for any invertible matrices, so I use 72 quintuples of my own (deterministic) and the outcome does
not depend on that choice. It also does not say how the "> 17%" shift of the 6-vector is measured, and this decides the
claim: by my exploratory run the componentwise relative shifts are (0.046, 0.148, 0.024, 0.429, 0.024, 0.429), so the
largest (0.43) and the mean (0.18) exceed 17% while the smallest (0.024), ||r - r_0|| / ||r_0|| (0.035) and the
inf-norm ratio (0.045) do not.

My own code: Q0147's bank (my uniformising solver, density and polar nodes, psi_j, J_1, Szego, A_a^(s), K_R^(s), B),
plus L_2 from my end, the 1D and 2D roots, the ratio vectors, the toggles (R1: the pencils at 2 i, whitened with the
baseline K_L and K_R^(+1)), and the GL(3, C)^5 action in double precision and in 52-digit mpmath.

What I expect: everything carried over from Q0147 agrees (c_star, traces, Markoff, area 2 pi, K_L real and S_2
invariant, cond 2.09235291, commutator 0.96837555, B(+1) = -B(-1) = 2.0383938e-4, B(0) and the mirror-even pair zero by
structure); L_2 = 2.3137988; one root of Im tr(T_A T_B) on [0.689, 0.692]; the 2D root at 1/400 + 2 i sqrt(3) within 1e-5
of c_star; s_3/s_1 (2.22523e-4, 6.86593e-4, 7.13394e-4) and split 0.0390349; invariance under 72 GL(3, C)^5 quintuples
below 1e-14 (below 1e-34 at 52 digits); all four toggles active. Because the > 17% claim holds or fails according to an
unstated measure, I expect to RETURN, the rest carried over.
