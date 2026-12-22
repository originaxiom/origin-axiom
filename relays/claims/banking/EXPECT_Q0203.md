# Expectation, Q0203 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0203.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05, commit 9845665fb),
new: on complete m004 the Gauss problem for the real even adjoint has 3 global constraints for the geometric Q0008
connection and 0 for the joined one; a common local test source separates their solvability; the seam forms cannot
pull back injectively to Q0180's Hessians (nullities 12, 8). D8: premises P-887, Q0008, Q0180; none is this seat's work.

This seat's own script (relays/claims/banking/q0203_own.py, numpy, sympy and the standard library) will compute:
1. The tail estimate: with u = exp(t) v, exp(-2t)|u'|^2 + w^2 |u|^2 becomes |v'|^2 + |v|^2 + w^2 exp(2t)|v|^2 up to
   the total derivative (v^2)', which integrates to zero on zero-trace compactly supported tail fields (sympy, exact).
2. The geometric image: the even Weil module of SL(2, F_25) (F_25 = F_5[d]/(d^2 - 2)) of dimension 13 built from the
   card's U(v) weights Tr(2 v x^2) on x mod +-1 and a Weyl element; its commutant in M_13(C) has dimension 1
   (absolutely irreducible) and it carries a real structure; on 16 = 13 + 3 the centralizer of the image in so(16)
   then has dimension 3 (the so(3) of the trivial 3), computed as the null space of the commutator map.
3. The joined image: the sheet lift (r of order 5, j r j^-1 = r^-1, j^2 = -1) acting on the 3-block through Spin(3)
   times the geometric image; centralizer in so(16) of dimension 0. Every faithful placing of the lift in Spin(3) is
   tried; this seat reports whether 0 needs the lift to act faithfully, and whether Q0008 fixes that.
4. The pullback bound: for random positive semidefinite A with nullity 12 and 8 and random injective P, the nullity of
   P^T A P is at most that of A, and (12, 8) - (3, 0) = (9, 8).
5. The common test source: a bump times a geometric parallel generator is not orthogonal to K_geo (inner product
   nonzero), and K_joined = 0 makes it admissible there.
The analytic steps (Rellich compactness, Poincare inequality, Riesz) are read, not computed.
Expected verdict: ACCEPT if 1 to 5 hold; RETURN if the (3, 0) count needs an action of the sheet lift on the 3-block
that the card and Q0008 do not state, or another object is undefined; REFUSE if a count or the bound fails.
Failing control (--control): omit the sheet's inversion j from the joined image; the joined centralizer becomes 1, not
0, and the script exits 1 with no traceback.
