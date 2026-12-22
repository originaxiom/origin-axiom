# EXPECT — Q0201 (sm2), written before any run

The card claims that on complete m004, twisted by Q0008's flat registers:
- Dirac is essentially self-adjoint;
- the geometric periodic case has essential spectrum R, through a zero mode of the torus operator A;
- the other cases have compact resolvent, through a gap of A.

The checkable content is the cusp's differential expression and the two estimates, plus the spin-structure statement. I
will check:
- the conjugation: on dt^2 + e^(-2t) g_T the Dirac C(d_t + (1/2)(log vol)') + e^t A_0, conjugated by u = e^(-t) psi, is
  C(d_t + e^t A);
- the square, -d_t^2 + e^(2t) A^2 - e^t A, symbolically with C^2 = -1 and CA = -AC, and the warp term lost when the warp is frozen;
- the tail bound e^(2t) mu^2 - e^t mu >= (a^2/2) e^(2R) for |mu| >= a, t >= R and a e^R >= 2, and its failure without the condition;
- the Weyl sequence: for A v = 0 and C v = s i v, ||(D - lambda) u_n||/||u_n|| -> 0 for escaping radial cutoffs, at several lambda;
- spin: in m004's Z[omega] holonomy (a = [[1,1],[0,1]], b = [[1,0],[-omega,1]]) a conjugating word takes a to b, so the
  meridian class mod 2 is a well-defined homomorphism; it is 1 on the meridian and 0 on the longitude bAB a^2 BA b.

Q0008's flat connections, their semispin grading, the compensated counts 8, 0, 0, 0 and the 120 even coefficients I take
as premises, not recomputed. The global functional analysis is the card's cited argument.

**Expected verdict: ACCEPT** if all of this holds. REFUSE if the square or an estimate fails.
