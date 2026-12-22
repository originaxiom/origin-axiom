# Expectation, Q0245 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0245.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05; new). Read: the card,
its queue record, Q0008's card text for the meridian, the Weil weights and the sheet lift. Not opened: check.py, its output,
PROOF.md (to be read after this commit, since the card rests its analytic steps on it), the peer's note.
D8: premises P-887, B285, B742, B1149 and Q0008; none credits this seat's work.

This seat's own script, relays/claims/banking/q0245_own.py, will compute clause by clause:
1. The heat kernel. K_s(p,q) = k_s(r) U(p,q) with k_s as on the card and U the spinor parallel transport, tested as a matrix
   function in the upper half-space frame against (d/ds + D^2) K = 0 for D = i sigma.nabla built from this seat's own spin
   connection, and the radial equation k' = k_rr + 2 coth r k_r + (3/2 - tanh^2(r/2)/2) k exactly.
2. The displacement of the unit parabolic at height h is 2 asinh(1/(2h)), the spinor holonomy half-angle is atan(1/(2h)).
3. The nearest images: for g in SL(2, Z[w]) with lower-left entry not 0, cosh d >= |c|^2 h^2 / 2, so mu and mu^-1 alone are
   nearest for h^2 > 1 + sqrt 2; the cusp lattice (1, 2 sqrt(-3)) gives no other of length 1.
4. The coefficient: the 64-dimensional spin lift of U(1) on the even Weil 13 with Q0008's weights Tr(2 x^2), its trace (expected
   +1 or -1), tensored with j; then the two-image trace with sigma(n) (expected 8 sin alpha up to one overall sign) and with the
   identity (expected 0), for both spin signs.
5. Both signs infinitely often. By hand: F and all its derivatives tend to 0 as s -> 0 although F is not zero, so sum lambda^k
   c_lambda = 0 for every k on the side of one sign (monotone convergence); finitely many terms of one sign bound the rest and
   force F = 0. The script checks only the derivative factor's flatness. Discreteness of D^2 comes from Q0008's zero counts.
6. Neutrality: J = J_s x K_E commutes with D and flips I x T, so tr((I x i ad b) P_lambda(p,p)) = 0 for every generator.
The clause "forces initial electric evolution" and the effect line are read against the proof and K9: "conditions", on steps 3
and 7 of P-887, must claim no selected band, no occupation law, and "each sign" only at fixed deep cusp points for one component.
ACCEPT if every clause holds and the effect claims no more; RETURN if a clause is false, undefined, or needs this seat's own
reading, naming it; REFUSE if the limit 8 sin alpha or the both-sign step fails.
Failing control: the image transport replaced by the identity (no spin holonomy), exit 1 with no traceback.
