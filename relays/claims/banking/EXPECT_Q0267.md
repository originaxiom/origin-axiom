# Expectation, Q0267 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0267.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20; new). It gives the construction that this seat asked for when
it returned Q0077 and Q0102. Read: the card without its decisive lines, its queue record, those two verdicts of its own, the rows P-630 and P-882, the pages of
B2006 to B2010. Disclosed (K1): the runner's notice gave the peer's grade on Q0267 in some words (post hoc; its own sealed check had failed on its side); nothing
else filed on it. D8: premises B2004, B2006 to B2011, B2014, P-630, P-882; none is this seat's.

relays/claims/banking/q0267_own.py, from the card's definitions alone, exact (permutations, residues, Z[omega] as pairs of integers):
1. k = 5, on the 5832 points: A_243 from the Schreier generators of G_5 -> G_3, which gives |G_5| with no search; H_5, K_p, K_27 (order, normal, free, holds the cubes); the 216
   points; A_243 / K_27 = <K_p> x <L^12>; every congruence mod K_27 in the effect; the free right action on the 648 points.
2. The nine blocks from a transversal, as 72 x 72 monomial matrices: relations, gauge change by a random transversal, C-sector dimensions; [26, 23, 23] exactly when m + c_2 = 0; then
   Y_a, H_a, K_skew and the sector traces on all nine, against [165, 138, 129], [0, 55404, 43740], [0, -839808, 308367], and the net -3^12, +3^12 and 0 elsewhere.
3. k = 6, not done on Q0077 because it was not defined there: A_6 by a polycyclic sequence of maps on two discs. |[A_6, A_6]| = 3, Z(A_6), [A_6, A_6] <= [C, Z(A_6)],
   the quotient [3, 3, 9] and its 27 restrictions; the split of all 81 bundles; the three C-fixed summands of each, with their C-sector dimensions.
   By hand: an irreducible of A_6 that C fixes has a central character trivial on [C, Z(A_6)], so on [A_6, A_6]: none of the 34992 is C-fixed.
Effect line, by the rule in EXPECT_Q0260.md. P-882 holds the small group's orders and layers at mod 243 and 729 and the stabiliser of order 9: borne on. P-630 holds the flow's settled rate on the
functions on O_81, O_243 and O_729; the card's split, taken at the trivial character, splits the last of these spaces into three parts that the flow keeps: borne on, though the card
does not say so (a remark). This seat will look at which part the settled rate lives in.
ACCEPT if every clause holds; RETURN if a clause fails or an object still cannot be built from the card; REFUSE if a trace or an order fails. Expected: ACCEPT.
Failing control: L^12 replaced by its inverse in the coordinates of A_243 / K_27, so that B_{1, 2} is an inactive block; exit 1 with no traceback.
