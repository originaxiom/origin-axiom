# Expectation, Q0111 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0111.md on the queue's branch (fam3-v1-high-03, agy-002/verify, ec556e7bc0d1; refiles Q0073), read
alone as M71 allows: the claim card only, with its queue record.

The card bundles statements of different kinds on one card: (i) the orders of the 3-adic tower groups and the W_6 trace
towers of the native bundles B_j and B_{j,m}; (ii) SL(2, Z)-intertwiner dimensions Hom(H_3^{+-}, B_j) over two primes;
(iii) the rank-2 discriminant -15 lattice series and their Weil factor; (iv) a "Three-Lock Chirality Theorem" for a
Jarlskog-type commutator invariant under chosen bridges at chosen tau. That is the defect main's settlement at 223abc58d
returned in Q0022 and Q0051 (bundled cards). This seat will recompute part of (i) with its own code
(relays/claims/banking/q0111_own.py), exactly where integer and to 1e-9 where numerical:
- |G_k| for k = 3, 4, 5 as the size of the orbit of the pair ((3,3,3), (3,3,6)) mod 3^k under C and sigma (the card says
  the action on that pair is faithful); expected 216, 1944, 52488; |O_{3^k}| expected 72, 648, 5832;
- on B_j = Ind_{<C>}^{G_k}(psi_j) at mod 27 and 81 (coset words from a spanning tree of O): sigma^2 = I, C^3 = I, and
  Delta_r = Tr_{q=1}(W_6^r) - Tr_{q=2}(W_6^r), r = 0..6; expected 0 for B_0 and +-[3, 0, 18, 0, 162, 0, 1458] for B_1, B_2;
- D_ch = F_3^H diag(0, 1, -1) F_3 = (+i/sqrt(3))(T_3 - T_3^-1), {D_ch, P_flip} = 0, [T_3, D_ch] = 0.
Not recomputed: the mod-243 curved bundles, (ii), (iii) and (iv).
Failing control: psi_j taken trivial for every j, which must make B_1 and B_2 lose their asymmetry, exit 1.
Expected verdict: RETURN (bundled), with the parts above reported as reproduced if they are.
