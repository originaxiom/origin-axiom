# Expectation, Q0086 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0086.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 4c3c3adc167c),
read alone as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0086_own.py), numerically to 1e-9 where the card is exact,
on Weil(N, r) as the card defines it, at its 24 levels (3, 9, 15, 21, 27, 33, 45, 63, 81, 99, 135, 189, 243; 5, 7, 11, 13, 17,
19, 23, 25, 29, 31, 43) and r = +-1 (48 pairs), with antiunitaries written T = V_T K:
- A = rho(S) K: A^2 = I, A rho(L) A^-1 = rho(R), A C_3 A^-1 = C_3^-1; Sigma = rho(L) A: Sigma^2 = rho(L) rho(R), phase +1;
- an explicit unitary U with U V_Sigma U^T = V_Sigma^T (this seat's construction: from Sigma^2's eigenspaces, swapping each
  pair E_lambda, E_conj(lambda) through Sigma, the identity on E_1 and i on E_-1), checked at all 48 pairs;
- the Weyl automorphism of Sigma, Sigma^-1 and the controls A (swap) and D K: tr_Cl = a + d mod N, expected +1, -1, 0, 0;
- (Tr[(Sigma C_3)^2], Tr[(Sigma C_3^-1)^2]) = (N, 1) and (1, N) for Sigma^-1; the controls equal;
- the sector overlaps Tr(Pi_p V conj(Pi_q) V^dag) of A (off-diagonal zero on q in {1, 2}) and of Sigma;
- the pick by (T K)^2 = I: C_3 for Sigma, C_3^-1 for Sigma^-1, and X(K) Im Tr(T^2 (Pi_1 + Pi_2)) = -2/sqrt(3) at the 26 pairs
  with 3 | N, 0 at the 22 others.
Failing control: Sigma built with rho(R) in place of rho(L) (V = rho(R) rho(S)), which must lose Sigma^2 = rho(LR), exit 1.
Expected verdict: ACCEPT if all reproduce.
