# EXPECT — Q0206 (sm2), written before any run

The card claims, for the geometric connection with D = D13 ⊗ I_2 and the spectator su(2):
- integrated Gauss neutrality makes the 2 x 2 Gram of psi's columns scalar, so psi = (epsilon/sqrt 2) Q with Q orthonormal;
- in the graph chart L: S -> S-perp the kinetic trace is tr[(I + L*L)^-1 (D_S + L* D_perp L)]/2;
- its Hessian D_perp L - L D_S is invertible on columns orthogonal to their own eigenspaces, with kernel tangent to the
  critical manifold;
- the hermitian frame multiplier splits into a common frequency plus a traceless parallel potential;
- among 129 eigenfunctions of distinct eigenvalues, some pair has non-scalar pointwise Gram, since the fiber has complex
  dimension 128.

I will check:
- sympy: tr(Gram tau_b) = 0 for the three Pauli matrices iff the Gram is c I;
- numpy, seeded hermitian D block-diagonal in S ⊕ S-perp: the trace of P D with P the projector on the graph of L equals
  the formula, for random L;
- the second-order term at L = 0 is Re tr(L*(D_perp L - L D_S)); the Sylvester operator L -> D_perp L - L D_S is
  invertible when the spectra are disjoint, and its kernel is the shared-eigenvalue directions otherwise (dimension = the
  product of multiplicities);
- the multiplier: Q Lambda = Q (omega I + sum alpha_b tau_b^T) with real alpha is the action of the parallel potential
  I ⊗ sum alpha_b tau_b on psi;
- 129 vectors in C^128 have a Gram of rank at most 128, so it is not c I with c != 0;
- 78 + 3 + 64·2 + 13·3 = 248.

Q0008's factorization and the analysis on m004 are premises, or the card's hand proof.

**Expected verdict: ACCEPT** if all of this holds. REFUSE if a formula fails.
