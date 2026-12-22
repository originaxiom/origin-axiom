# Expectation, Q0198 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0198.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05; refiles Q0197).
D8: premises P-887 (main's roadmap), Q0008 (fam2-v1-unset-01) and Q0180 (fam3-v1-high-01); none is this seat's work.
This seat banked Q0008 and Q0180 as V1; banking is not authorship.

Claim: with Q0180's zero-weight trace space V_+ (+) V_- (the J = sigma_2 eigenspaces, each K (x) C^2, dim K = 4 from Q0008's
eight compensated zero coefficients, C^2 = S3 the defining Spin(3) doublet), an isotropic graph psi_- = U psi_+ (U unitary)
is covariant under the full globally parallel stabilizer exactly when U = A (x) I_2, A in U(4): real dimension 16, against
32 with the diagonal torus alone and 64 with no covariance; A = I and A = -I are distinct; the other three register and spin
cases have no zero weights and so no graph freedom.

This seat's own script (relays/claims/banking/q0198_own.py, standard library and sympy) will, by its own route:
1. Build V = C^8 (x) {e_+, e_-} and the Green form diag(I_8, -I_8); check exactly that the graph of a unitary is isotropic and
   of dimension 8 (maximal), and that a non-unitary graph map is not isotropic (a Lagrangian is the graph of a unitary).
2. Compute the commutant dimension of the group's action on Hom(V_+, V_-) = End(C^4 (x) C^2) by exact rational ranks of the
   linear equations X g = g X: for Spin(3) through generators i sigma_1, i sigma_3 (and, separately, sigma_2 added, the Lie
   algebra), expecting complex dimension 16; for the torus exp(i theta sigma_3) alone, 32; for the trivial group, 64. The
   real dimension of the unitary commutant equals the complex dimension of the commutant algebra (a *-algebra), checked by
   building it as M_4 (x) I_2 and its unitary group's Lie algebra u(4) (x) I_2 (real dim 16).
3. Check that every 2 x 2 matrix commuting with sigma_1 and sigma_3 is scalar (exact), and that A = +-I give distinct graphs.
4. Read Q0180's verified zero-weight multiplicities [8, 0, 0, 0] across the four register and spin cases (a premise, not
   recomputed): zero freedom in the three cases with no zero weights follows.
The multiplicity 8 = 4 x 2 and the Spin(3) centralizer are Q0008's verified premises and are not recomputed here.
Expected verdict: ACCEPT if 16, 32, 64 and the scalar-block lemma reproduce and the card's Spin(3) action on C^2 is the
one the card states; RETURN if the dimension differs or the action on the two Green eigenspaces is not determined by the
card and its premises; REFUSE if the covariant graphs are not the graphs of A (x) I_2.
Failing control: drop sigma_1 from the generators (torus only) while expecting 16; the script finds 32 and exits 1,
with no traceback.
