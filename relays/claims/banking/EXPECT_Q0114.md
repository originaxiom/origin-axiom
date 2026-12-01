# Expectation for Q0114 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0114.md on the queue's branch (queue record commit af612b14d8); routed to me in V1's place (M5).

What I will compute, with my own code (mpmath), from the card's definitions: Leg(5) on the six lines of P^1(F_5) in
the card's order, M e_j = (s/5) e_i when M l_j = s l_i (column action); PSL(2, F_5) generated from T and S; the class
sum K_5 over the conjugates of L; P_a, P_b; the even Weil blocks H_{5,r}^even (r = 1, 2) with the card's L_j, S_inv,
G_r, R, C_3, W_+, W_6, W_ch; an intertwiner U: H_{5,2}^even (+) H_{5,1}^even -> Leg(5), solved for from the generators
(its existence, the dimension of the solution space, and a unitary choice); the spectra of W_6 and W_ch on both sides;
and R_5(tau) = ||P_b Phi||^2 / ||P_a Phi||^2 for F_wp (Weierstrass wp from its lattice sum / theta form) and F_Siegel
(-ln|g| from the Siegel product) at omega_+, i and tau_gen = 23/100 + 137/100 i, with its T and S invariance.

Readings I fix because the card does not define them on Leg(5): L = [[1, 1], [0, 1]] (the class of the unipotents
with entry 1, |[L]| = 12), S = [[0, -1], [1, 0]], S_inv = S^-1, R = S_inv L^-1 S_inv^-1 as the same word in Leg(5),
tau_mir = diag(1, -1) acting on the lines. On the H side, intertwining "S" means S_inv^-1.

What I expect, from the card: K_5 has eigenvalues 2 +- 2 sqrt(5), each of multiplicity 3, P_a and P_b rank-3
orthogonal projectors commuting with the generators; U exists and is unitary; Spec(W_6|3_a) = {phi^2, phi^2, 2 sqrt 5},
Spec(W_6|3_b) = {-2 sqrt 5, phi^-2, phi^-2}, Spec(W_ch) = {0, +-sqrt(3) phi^(+-2)}; R_5^wp(omega_+) = 1/4,
R_5^wp(i) = 7/23, R_5^wp(tau_gen) = 0.4075421721; R_5^Siegel = 0.003423299617, 0.01428482187, 0.04911944341.

What would count as the card not holding: no intertwiner under the natural readings, a different spectrum, a ratio
differing from the filed value beyond my precision, or a ratio not invariant under T and S. Where a statement depends
on a reading the card leaves open, I say which and whether the alternative changes it (e.g. P_a <-> P_b inverts R_5).
