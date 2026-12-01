# Expectation, Q0159 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0159.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 2448a7dfdeb2),
read alone as M71 allows: the claim card only, with its queue record.

The card bundles parts of different kinds; each is written out on it, so this seat will try to decide every one with its
own code (relays/claims/banking/q0159_own.py), exactly (sympy over Q(i), Q(omega), Q) where it can:
- the three spines' Euler characteristic 1 - 2 + 1 = 0 and the dimension counts; P_+- sigma P_+-^-1 = sigma^-1 on m004;
- anticommutant dimensions: Cl(3, 0) (Pauli) 0; Cl(1, 3) (the card's Weyl gammas) 1, unchanged under a fixed change of
  basis; omega_3 = -i sigma_1 sigma_2 sigma_3 = I_2;
- det(g X g^H) = det(X) for det g = 1 on Herm_2(C); the traceless commutant of Riley's A, B in M_2(Q(omega)): 0;
- the so(1, 3) relations' consistency in the defining 4 x 4 representation and the trace identity the card's argument uses;
- E_6 and E_8 from the Bourbaki Cartan matrices: root counts 72, 240; the 27 of E_6 as the Weyl orbit of omega_1; 2 J_3 =
  2 rho^vee . w even on all of 27, 78 (roots and Cartan), 248; the Chevalley e_6 with the card's Frenkel-Kac sign: Jacobi on
  all 76,076 basis triples; the Killing form on the card's compact basis negative definite (signature (0, 78)); the joint
  centralizer of the two commuting A_2 principal triples (dimension 8) and the 27's bi-weights (27 of 27 even);
- the 4D warped metric eps dtau^2 + a^2 gamma (K_3 = -1, Poincare chart): R_00 = -3 a''/a and R_ij as stated; unwarped
  not Einstein; a = tau flat for eps = -1, Kretschmann 48/tau^4 for eps = +1, and Ricci-flat in s with tau = exp(s);
  the first integral, and real solutions in exactly 4 of the 6 cells (cosh for eps = +1, Lambda < 0; sin, tau, sinh for
  eps = -1), each checked against R_mn = Lambda g_mn.
Failing control: the Frenkel-Kac sign without its Cartan term, which must break Jacobi, exit 1.
Expected verdict: ACCEPT if every part reproduces; RETURN naming any part that cannot be decided.
