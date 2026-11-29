# Expectation, Q0092 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: the quadratic fixed-point amplification on O_{3^k} (x) Weil(N, r) (agy/cusp-action-2026-11-20, fae8c86065b8), read
alone as M71 allows: the claim card only. Its premises include B1607, which holds this seat's W26; main's M71 directs
banking all the same, and the verdict will say so.

This seat will compute, with its own code (relays/claims/banking/q0092_own.py), numerically in double precision where the
card works exactly (tolerances stated in the lines):
- E1 (P R)^2 = L R, P (L R) P = R L, P C P = C^-1, g^4 = I, g (L R) g^-1 = (L R)^-1, g C g^-1 = [[-5, -3], [7, 4]]; the
  picks for L R, (L R)^-1, R L; on Weil(N, r) (Gauss-sum normalisation as written), r = +-1, at fourteen odd levels of
  this seat's choosing, sqrt(3) X_reg Y_reg(T = rho(L) rho(R), K = C_3). Expected -2 for 3 | N, 0 otherwise.
- E2 the orbits O_{3^k}, k = 2..6 (sizes 8, 72, 648, 5832, 52488); F_k = |Fix(p_C)|; |Fix(p_{LR} p_C)| and
  |Fix(p_{LR} p_C^-1)|; with the bundle traces factored as base fixed counts times fibre traces, sqrt(3) X_b Y_b for the
  picked and the unpicked K, N in {3, 9, 27, 81, 243, 15, 5, 13}, r = +-1. Expected F = 2, 3, 3, 3, 3; picked -8 at k = 2
  and -18 for k >= 3 when 3 | N; 0 at N = 5, 13.
- E3 on O_27 (x) Weil(3, +-1) (216): J_P^2 = I, J_P L J_P^-1 = R, J_P C J_P^-1 = C^dag, U_g^4 = I, U_g T U_g^dag = T^-1;
  [X, sqrt(3) Y, sqrt(3) X Y] = [6, -3, -18], and after J_P, r -> -r, U_g and a random unitary scrambling.
  Expected [-6, 3, -18], [-6, 3, -18], [6, -3, -18], [6, -3, -18].
- E4 on O_243: A_243 = the kernel of the action on O_27, its order; K_27 = <[p_C, a] : a in A_243>, its order, normality in
  <p_L, p_R>, its 216 orbits, the image of A_243 on them (order 3, a deck shift), and the deck-shift fixed counts of p_C
  and p_{LR} p_C, giving tr_{B_0}, tr_{B_1}, tr_{B_2}. Expected 243, 27, normal, 216, 3, [3, 3, 3], 3, 0, 0.
Failing control: g replaced by L R^2, which must break g^4 = I and the picked value -18 on O_27 (x) Weil(3, 1).
Expected verdict: ACCEPT if all reproduce.
