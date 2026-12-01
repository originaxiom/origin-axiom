# Expectation for Q0116 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0116.md on the queue's branch (queue record commit e53d0303ad); routed to me in V1's place (M5).

What I will compute, with my own code (standard library, numpy, scipy, sympy for permutation-group orders), from the
card's definitions: the orbit O of (3, 3, 3) mod 3^k (k = 3, 4, 5) under C and sigma; G_k as the permutation group they
generate on O (its order independently, and whether it acts regularly on the orbit of the pair ((3,3,3),(3,3,6))); the
pullback tilde_G_k in G_k x 2O with 2O as unit quaternions; |tilde_G_k|, z, K_k = the kernel to 2O/{+-1}, |tilde_H_k|,
K_p's image of (3,3,6); the induced bundles tilde_B_{j,m} with a BFS transversal; tilde_C, tilde_sigma, D_sigma,
tilde_W_+, tilde_W_6, tilde_W_ch, M_gold, T_cat, Gamma, U_M; the identities of S2 and S3 as matrix residuals; the
sector kernels and indices; the trace towers Delta_r on all nine mod-243 bundles; the spectra of D_sigma^2 on the
q = 1 and q = 2 sectors of tilde_B_{0,1} and their unmatched parts; the 2O-spinor multiplicities by Frobenius
reciprocity on tilde_H_k; and the structural S1 argument's inputs (K_k a normal 3-group with G_k / K_k = S_4).

What I expect, from the card: orders (432, 3888, 104976), |tilde_H_k| = (6, 6, 18), |K_k| = (9, 81, 2187); the S2
identities; Gamma bipartite with index [+2, -1, -1] shifted by j; T^2 = +I; Delta_r = [3, 0, 18, 0, 90, 0, 486] for
D_sigma and [3, 0, 54, 0, 810, 0, 13122] for tilde_W_6 at m = 0; the listed Delta_r of tilde_B_{0,1}, tilde_B_{1,1},
tilde_B_{1,2}; 1,935 matched eigenvalues and unmatched (u^2 - 6u + 6)^2 vs u(u - 3)(u^2 - 9u + 12); kappa = -3/19.

What the card gives by reference only: H_3^+ (the Weil doublet of L_15 / L'_15), the map by which SL(2, Z) acts on the
bundles, and C_spin's definition. S1's zero Hom then rests on H_3^+'s projective image being A_4, a premise I name
(K4); I check the group-theoretic part. C_spin I compare only where the listed Delta_r fix it.

What would count as the card not holding: any order, identity, index, trace or polynomial different from the filed one.
