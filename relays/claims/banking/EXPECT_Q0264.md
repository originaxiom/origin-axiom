# Expectation, Q0264 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0264.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11; refiles Q0250, RETURNED by main
on this seat's ground). Read: the card without its decisive lines, its queue record, Q0250 and Q0223, this seat's verdicts, main's
settlement, the rows P-887 and S01. Disclosed (K1): on Q0250 and Q0223 it has read the other seat's opened verdicts. Nothing filed on Q0264 has
been read. D8: premise P-887 and main's frozen census; neither is this seat's.

relays/claims/banking/q0264_own.py is this seat's Q0250 code with the corrected line tested as displayed:
1. D((a, b) M | tau') = D(a, b | tau) with (a, b) M = (a p + b r, a q + b s) and tau' = (s tau + q)/(r tau + p). By hand: b' - a' tau' =
   (b - a tau)/(r tau + p), using p s - q r = 1, so it holds. Computed symbolically, on S, T and their products, and on random M.
2. What is drawn from it: the 2-torsion values, the inertia of the Hessian and the maximum in three bases of one cusp.
3. Kept: 66 cusps, Jacobi's product, 53 and 13 with the list, |Re tau| on the 13, the maxima, the count of critical points by index, the
   14 manifolds' Fox and spin-lift results.
4. Globality without the cited theorem, as far as a grid can carry it: D on a 200 x 200 grid for all 66 cusps never above the stated maximum.
Effect line, by the rule stated in EXPECT_Q0260.md: S01 is the flat bundle, and the card says where the determinant of a flat character on the
cusp is largest; P-887's step 4 compares m004, m015 and s447 with their spin data, and all three are in both cohorts. Both borne on.
Expected: ACCEPT. RETURN if the displayed line or a clause fails; REFUSE if the split or the counts fail. Failing control: all 66 asserted
locked, exit 1 with no traceback.
