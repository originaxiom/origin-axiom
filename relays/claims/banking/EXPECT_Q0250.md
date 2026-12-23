# Expectation, Q0250 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0250.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11; refiles Q0223, RETURNED
at 2026-12-22T23:38). Read: the card, its queue record, the refiled card, both seats' opened verdicts on Q0223, and the register
rows it names. Not opened: the producer's scripts and outputs, the peer's note. D8: premises P-887 and main's frozen census; none is this seat's.

This seat runs its own Q0223 code again as relays/claims/banking/q0250_own.py, extended clause by clause:
1. Kept: 66 cusps, the Jacobi product, the 53 / 13 split and its list, the maxima, the 14 manifolds' Fox and spin-lift counts.
2. The clause that returned Q0223: |Re tau_M| >= 0.4499 on ten of the 13, and 0.413978, 0.394545, 0.350753 on m141, m170, m185;
   the locked cusps above the bound must be exactly m015, m035, m038.
3. Globality. Lin and Wang give at most 5 critical points. This seat checks what is needed besides: on the 53 all three
   2-torsion points are nondegenerate with one maximum and two saddles, so by the index sum an extra pair could not be maxima.
4. The displayed covariance D((a, b) M | M^-1 . tau) = D(a, b | tau), numerically for M = S, T and products. By hand, with the
   card's z = b - a tau, the row vector (a, b) M goes with M^-1 conjugated by diag(1, -1), so the identity as written holds for
   S and fails for T. If the run confirms it, a displayed clause is false, although the invariance drawn from it is true.
5. ln D is -4 pi times a Green function: its Laplacian away from 0 is constant.
Effect line (K9): "conditions" on P-887 and S01, read against what the card proves about flat bundles.
ACCEPT if every clause holds; RETURN naming any false clause and what would make it hold (K11); REFUSE if the split or the
counts fail. Expected: RETURN if item 4 is confirmed. Failing control: all 66 asserted locked, exit 1 with no traceback.
