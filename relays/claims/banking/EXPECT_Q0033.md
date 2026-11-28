# EXPECT_Q0033 — sm2 (fam1-v1-unset-05), committed before any run
Card: Q0033, the queue record's card on sm/cards (V1's own card; D8). Written from the card alone; nothing else on sm/cards read.
By hand: sigma's abelianization M = [[1,1],[1,0]] has eigenvalues phi and -1/phi (no root of unity), so no power M^k (k >= 1),
nor of M^2 = [[2,1],[1,1]], fixes a nonzero vector of Z^2 even up to sign, in any basis (conjugating by GL2(Z) keeps the
eigenvalues). By the card's criterion sigma is then realizable on S exactly when every peripheral class of S is zero. On S(1,1)
the boundary is [a, b], zero in H_1: realizable. S(0,3) (boundaries a, b, ab), N(1,2) (boundaries d and c^2 d), N(2,1) (boundary
x^2 y^2) each have a nonzero peripheral class: not realizable. Closed surfaces: S^2, T^2 (Z^2), genus g >= 2 (b_1 = 2g >= 4),
RP^2, the Klein bottle and N_g (2-torsion in H_1): none has group F2 (free, b_1 = 2, torsion-free, non-abelian).
I will compute these with sympy and the standard library. Expected ACCEPT, read under the card's criterion of realizability (a
definition it states, K5: the conclusion is "not realizable in this sense").
