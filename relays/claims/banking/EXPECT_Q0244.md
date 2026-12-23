# Expectation, Q0244 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0244.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05; new). It reached banking
with no peer note held. Read: the card, its queue record, P-887's row, the roadmap's step 3, Q0008's card. Not opened: check.py,
its output, PROOF.md (read after this commit; the card asks for a hand review), the refused peer note, any other seat's verdict.
D8: premises P-887 and Q0008; neither is this seat's.

This seat's script, relays/claims/banking/q0244_own.py, will compute, clause by clause:
1. Neutrality and the pair current. On the real 128 with so(16) acting, x real gives no charge and no spatial current; two copies
   f_1 x + f_2 y give 2 Im<f_1, S f_2> times <b, [x, y]>, so a pair is silent exactly when [x, y] = 0.
2. The joined register: H(mu)^5 = I x j = ad(b), and <b, [x, H(mu)^5 x]> = |ad(b) x|^2 > 0 for every x, so some power up to 5
   works for every real x; the delay is then of order 1/h = exp(-D), above and below.
3. The geometric register: the real vectors fixed up to sign by the whole peripheral image (expected dimension 8) are silent on
   every peripheral return; a return outside the cusp group has cosh d >= h^2 / 2, so d >= 2 D - O(1).
4. The upper bound D + O(1): no x is silent on every return, since its orbit would span an abelian subspace of V (dimension at most
   8, the rank) invariant under SL(2, F_25), whose modules with -I = -1 have dimension at least 12.
5. Sharp fronts: the kernel of cos(tD) on H^3 is supported on r = t (from the half-derivative form of the spinor kernel), and at a
   first contact the two fronts have opposite null symbols: no charge and a transverse current that is not zero.
By hand, against the proof: before tau - r the flat field with zero E is the exact solution; after it, zero energy would force the
free current to vanish, whatever epsilon is; ties and other fronts at the contact point; one residual set of f for all x at once;
the Cauchy problem. K9: "conditions" on steps 3 and 7 of P-887, in a supplied theory, with no selection claimed.
ACCEPT if every clause holds and the proof closes; RETURN if a step needs this seat's own argument or a clause overreaches;
REFUSE if a cusp bound or the pair current fails. Failing control: the sheet factor j removed from the joined transport, exit 1.
