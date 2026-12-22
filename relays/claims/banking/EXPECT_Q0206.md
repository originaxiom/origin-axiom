# Expectation, Q0206 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0206.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05 at 5efbce0f7; on the
geometric Q0008 connection with antiperiodic meridian, charged stationary pure matter with zero integrated Gauss charge at
every small norm). D8: premises P-887 and Q0008; none is this seat's.

This seat will read the card and its named PROOF.md (relays/claims/physical_geometric_stationary_charge/PROOF.md at the
card's commit) and will not open the card's check.py or its output. Its own script relays/claims/banking/q0206_own.py will
compute, in finite models of its own construction:
1. The spectator constraint: for psi in H tensor C^2 with D = D13 tensor I_2, the integrated su(2) charges vanish and
   ||psi|| = epsilon iff psi = (epsilon/sqrt 2) q with q's two columns orthonormal (random frames, exact Gram identity).
2. The plane-graph kinetic trace tr[(I + L*L)^(-1)(D_S + L* D_perp L)]/2 and its Hessian D_perp L - L D_S: invertible on
   columns orthogonal to their own eigenspaces, kernel tangent to the critical manifold of planes with one line in each of
   two eigenspaces (checked by finite differences on a random Hermitian D with two degenerate eigenvalues).
3. The Hermitian frame multiplier splits into a common frequency plus a traceless part absorbed by a parallel temporal
   potential: the full constrained stationarity holds with that potential and fails without it.
4. The counting step: 129 vectors of equal nonzero norm cannot be pairwise orthogonal in C^128, so some pair of distinct
   eigenvalues gives a non-scalar pointwise Gram (the linear-algebra lemma checked, with the 128 taken from the card).
5. Small-eta reduced energy lambda_1/2 + lambda_2/2 + eta C + O(eta^2) by Newton in the finite model, with a charged maximum.
The analytic cusp estimates and Q0008's factorization are read or taken as premises, not recomputed; the verdict says so.
Expected verdict: ACCEPT if 1 to 5 hold and the proof reads without a gap; RETURN if an object the claim needs is
undefined or a finite check fails; REFUSE if the conclusion is false in the finite model.
Failing control (--control): the parallel temporal potential omitted, so stationarity fails at a charged frame; exit 1
with no traceback.
