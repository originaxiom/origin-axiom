# EXPECT — Q0198 (sm2), written before any run

The card claims that zero-mode boundary graphs which are self-adjoint and covariant under the full Spin(3) acting on
K ⊗ C^2 (dim K = 4) are U = A ⊗ I_2 with A in U(4), real dimension 16. Under the diagonal torus only the dimension is 32;
with no constraint it is 64 (U(8)).

I will check exactly (sympy rationals):
- the nullity of the commutator equations [U, I ⊗ s] = 0 on End(C^8) for s = sigma_1, sigma_3 and i sigma_2: 16;
  for sigma_3 alone: 32; with none: 64. These are complex dimensions, equal to the real dimensions of the unitary groups
  of these *-closed algebras.
- the commutant is exactly {A ⊗ I_2};
- a 2 x 2 matrix commuting with sigma_1 and sigma_3 is scalar.

On the Green form <,>_+ - <,>_- on V_+ ⊕ V_- (8 + 8):
- a maximal isotropic subspace meets V_- trivially, so it is a graph;
- the graph of U is isotropic exactly when U is unitary;
- covariance of the graph under g ⊕ g is the intertwining of U;
- A = I and A = -I give distinct graphs.

I take as premises, not recomputed: dim K = 4, Spin(3) as the centralizer (Q0008), Q0180's Green form, and the "zero of
nineteen" count for the other cases.

**Expected verdict: ACCEPT** if the dimensions are 16, 32 and 64 and the graph statements hold. REFUSE otherwise.
