# EXPECT — Q0205 (sm2), written before any run

The card claims, near each eigenvalue lambda of the joined free Dirac:
- small fixed-norm stationary states q exist, solving D q + eta N(q) = omega q with N = T(G rho(q)) q and eta = epsilon^2;
- the correction v is O(eta), and the reduced energy is lambda + eta C(u) + O(eta^2), with C = <rho, G rho>/2;
- charged states exist near the band iff some compressed pointwise charge matrix <u_i(x), T_b u_j(x)> is nonzero, and
  otherwise all local solutions are neutral free modes.
The analysis (cusp Sobolev, compact resolvent, implicit function) is the card's hand proof; its script tests only the
branch logic.

I will check:
- Lichnerowicz on hyperbolic 3-space: scal = -6, so ||nabla q||^2 = ||D q||^2 + (3/2)||q||^2;
- that N is the Wirtinger gradient of C (sympy, small case);
- polarization: C vanishes on M iff every compressed pointwise matrix vanishes (a neutral band span{chi ⊗ r}, r real, and a
  charged band);
- a finite model (numpy: 4 cells, C^2 ⊗ C^3 with so(3), G = (path Laplacian + 1)^-1 ⊗ I, D hermitian with a double
  eigenvalue). Maximize C on M, solve the full equation by Newton at eta = 0.02, 0.01, 0.005, and check:
  - residual below 1e-11;
  - ||v||/eta bounded and the energy minus (lambda + eta C(u)) of order eta^2;
  - a nonzero charge;
  - on the neutral band, q = u solving exactly with v = 0.

**Expected verdict: ACCEPT** if all of this holds. REFUSE if the branch logic fails.
