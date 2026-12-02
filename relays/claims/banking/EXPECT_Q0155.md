# Expectation, Q0155 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0155.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, 3a69f2e973d5; refiles
Statement 1 of Q0051, which this seat accepted), read alone as M71 allows: the claim card only, with its queue record.
D8: it rests on B2006, B2007, B2009 and B2014 and touches P-630, P-882; none is this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0155_own.py, the E1 part of its own q0051_own.py, from
the card's definitions): the sheets' integral series for L, R and their inverses on S_k, with v_3(c_{r,s}) >= r + s - 1;
a polycyclic closure of the Schreier generators of K under cubes, conjugates and commutators, with Kempner residues as
layer vectors; then d_3..d_11 (expected [2, 2, 3, 7, 7, 7, 12, 14, 14]), the cubing ranks (expected [2, 2, 3, 7, 7, 7, 12,
14]), log_3 |K_11| = 68, |G_11| = 24 * 3^68 = 6675081346648644270174858629562264 and 2278 basis-pair commutators; and the
ranks for k = 3..6 by Schreier-Sims on the literal orbits up to O_729's 52488 points (expected [2, 2, 3, 7]).
The producer's frozen SLP and RREF certificate file is not opened; its hash and node count are not checked.
Failing control: the moves linearised (the Vieta product term dropped) on the permutation cross-check, which must move
the k = 3..6 ranks, exit 1.
Expected verdict: ACCEPT if these reproduce.
