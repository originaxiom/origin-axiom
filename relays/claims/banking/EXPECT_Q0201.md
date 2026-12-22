# Expectation, Q0201 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0201.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05; refiles Q0199).
D8: premises P-887 (main's roadmap) and Q0008 (fam2-v1-unset-01); neither is this seat's work.

Claim: on the complete hyperbolic figure-eight knot exterior, the Dirac operator twisted by the flat odd coefficient bundle
of each of Q0008's two flat connections (geometric, joined), for each of the two spin structures (both restrict to the
cusp with bounding longitude, differing on the meridian), is essentially self-adjoint on compactly supported smooth
sections; on the cusp dt^2 + exp(-2t) g_T, u = exp(-t) psi turns D into C (d_t + exp(t) A) with C^2 = -1, CA + AC = 0,
whose square is -d_t^2 + exp(2t) A^2 - exp(t) A; a tangential gap a gives the tail bound (a^2/2) exp(2R) for a exp(R) >= 2,
hence compact resolvent; a tangential zero gives Weyl sequences at every real lambda, hence essential spectrum R. With
Q0008's compensated zero counts [8, 0, 0, 0]: geometric periodic has essential spectrum R; the other three compact resolvent.

This seat's own script (relays/claims/banking/q0201_own.py, sympy and mpmath) will, by its own route:
1. Compute the Dirac operator of the warped metric dt^2 + exp(-2t)(dx^2 + dy^2) from the Levi-Civita spin connection in
   the frame (d_t, exp(t) d_x, exp(t) d_y) with 2 x 2 Clifford matrices, conjugate by exp(-t) (the density), and check it
   equals C (d_t + exp(t) A) with A the flat torus Dirac (twisted by a character), C^2 = -1, CA = -AC; then square it.
2. The tail bound: for every eigenvalue mu of A with |mu| >= a and a exp(t) >= 2, exp(2t) mu^2 - exp(t) |mu| >= (a^2/2)
   exp(2t), exactly (sympy), and its failure without the warp (the control).
3. Weyl sequences: for A v = 0 and C v = s i v, cutoffs chi_n(t) exp(-s i lambda t) v (moving out, normalized) have
   ||(D - lambda) u_n|| -> 0, computed at increasing n for three lambdas.
4. Spin restriction: from the figure-eight group's presentation, the longitude lies in the commutator subgroup (exponent
   sum 0) and the meridian generates H_1 = Z, so the two spin structures differ by the class nonzero on the meridian alone.
5. Essential self-adjointness and the compactness step are read (standard: completeness, Chernoff; Rellich), not computed.
Q0008's counts [8, 0, 0, 0] (as carried in Q0180) are verified premises, not recomputed here.
Expected verdict: ACCEPT if 1 to 4 reproduce and the four spectral cases follow from the counts; RETURN if the warped
operator or its square differs from the card's (a sign or a missing term), or a case's gap is misassigned; REFUSE if the
cusp operator has no linear warp term or the tail bound fails.
Failing control: the warp frozen (exp(t) -> 1); the linear term and the tail bound change, and the script exits 1 with
no traceback.
