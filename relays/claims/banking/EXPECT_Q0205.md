# Expectation, Q0205 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0205.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05 at 18f3c708b; small
fixed-norm stationary matter near each eigenvalue of the joined Q0008 Dirac operator, and the pointwise charge-matrix
criterion). D8: premises P-887 and Q0008 (a verified queue card, not this seat's work); none is this seat's.

This seat will read the card and its named PROOF.md (relays/claims/physical_stationary_band/PROOF.md at the card's commit)
and will not open the card's check.py or its output. Its own script relays/claims/banking/q0205_own.py will compute:
1. Lichnerowicz on the hyperbolic 3-frame: scalar curvature of H^3 (sympy, from the metric) is -6, so with the flat twist
   ||nabla q||^2 = ||D q||^2 + (3/2)||q||^2 (the card's constant).
2. A finite model of the reduction, by its own construction: Hermitian D on C^n with a degenerate eigenvalue lambda
   (multiplicity m >= 2), pointwise Hermitian vertices T_b on a finite set of points, a positive definite G, rho(q) the
   pointwise charges, C(q) = <rho, G rho>/2. (a) The complement derivative formula against finite differences. (b) For
   small eta, fixed-norm stationary solutions found by Newton from eigensphere extrema: energy = lambda + eta C(u) + O(eta^2)
   (the eta^2 coefficient bounded across a decade of eta), v = O(eta). (c) Polarization: C vanishes on M iff every
   <u_i(x), T_b u_j(x)> vanishes, tested on a charged band and on a band built neutral; on the neutral band the solution is
   v = 0 and uncharged; on the charged band the maximiser carries nonzero charge.
3. The analytic steps (cusp graph estimates, L6/L4 bounds, Gauss inverse, implicit function theorem on the graph
   complement) are read, not recomputed; the verdict will say so.
Expected verdict: ACCEPT if 1 and 2 hold and the proof's reduction reads without a gap (decisive lines print residual
bounds, not raw residuals); RETURN if a step the claim needs is undefined on the card or proof or a finite check fails;
REFUSE if the criterion is false in the finite model.
Failing control (--control): the feedback term N(q) dropped from the complement equation, so the eta-coefficient no longer
equals C(u); exit 1 with no traceback.
