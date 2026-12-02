# Expectation, Q0007 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0007.md on the queue's branch (fam1-v1-unset-01, main, 13977a25feb6; B2017, LISTENING 31), read with
its queue record. D8: it rests on B2011, B2014 and B2016, and touches P-882; none is this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0007_own.py), from the card's definitions alone: at
mod 27, 25, 5, 7, 11, 13 and 49, every orbit of L, R and their inverses on (Z/N)^3, grouped by leaf (x^2 + y^2 + z^2 - xyz
mod N); for every orbit up to 2400 points, W as the sum of the six moves, the neutral sector (W on the C-invariant
functions) and p_neutral, the charged sector q = 1 and S(x), exactly (S over GF(p), p == 1 mod 3, joined by CRT past
2 * 7^d_1), and the categories (a), (a'), (b), (c) as written; checks that C and X keep each orbit, and W's symmetry.
This seat computes exactly up to 2400 points, where the card is exact only to 1200 and in double precision above.
Expected: 417 orbits in all, 21 of them at mod 49 above 2400 points and left out; the halving, (a), (a') or (b), on
exactly three orbits, the three 72-point orbits on the cusp's leaf (k = 0) mod 27. If an orbit has no size-3 C-orbit
(S = 1), the card's (b) as written would hold for it trivially; this seat will report how many there are, and read them
as B2016's (c) does.
Failing control: W from five of the six moves (X^-1 left out), which must move the sisters out, exit 1.
Expected verdict: ACCEPT if the three sisters, and only they, hold the halving.
