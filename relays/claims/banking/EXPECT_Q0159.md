# EXPECT — Q0159 (sm2, fam1-v1-unset-05), written before any run

I expect the card's statements to hold. Most are standard and checkable exactly:
- The Euler-characteristic and dimension counts are trivial.
- m004's monodromy [[2, 1], [1, 1]] is conjugate to its inverse by the two given matrices; to be checked.
- Anticommutants: none in Cl(3, 0), since the volume element is central and scalar. In Cl(1, 3) it is gamma_5,
  dimension 1.
- SL(2, C) preserves det on Herm_2, by the multiplicativity of det. The traceless commutant of Riley's m004 pair is 0,
  since the pair is irreducible.
- Every Lie homomorphism so(1, 3) -> u(N) or compact e_6 is zero; the card gives a short proof.
- Principal sl_2 weights are even on 27, 78 and 248. The adjoint is automatic. On the 27 (17 + 9 + 1) I recall all
  dimensions odd.
- The centralizer of two commuting principal A_2 triples in e_6 has dimension 8 (the third A_2 of A_2^3): plausible,
  and to be computed.
- The warped classification: (a')^2 = -eps(1 + Lambda a^2/3) has real solutions in exactly 4 of the 6 cells (cosh for
  eps = +1 and Lambda < 0; sin, tau and sinh for eps = -1). My hand check agrees.
- The Euclidean cone's Kretschmann 48/tau^4 and the Ricci-flatness of the Milne cone are to be computed with sympy.
- The Chevalley e_6 with Frenkel-Kac signs and its Jacobi check over all triples I will build myself.
