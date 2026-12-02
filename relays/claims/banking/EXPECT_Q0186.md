# Expectation, Q0186 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0186.md on the queue's branch (fam3-v1-high-01; refiles Q0155, which main settled RETURNED at
deac53304 because k = 7..11 rested on a certificate not stated on the card; the refile states it inline). D8: B2006,
B2007, B2009, B2014; none is this seat's.

This seat will run its own Q0155 tower computation (relays/claims/banking/q0186_own.py: the Hensel-sheet series, a
polycyclic closure with Kempner layer vectors, Schreier-Sims on the orbits to k = 6), independent of the card's
certificate: d_3..d_11 (expected [2, 2, 3, 7, 7, 7, 12, 14, 14]), the cubing ranks, |G_11| = 24 * 3^68, 2278
commutators, and k = 3..6 directly. Where the inline certificate can be replayed with allowed packages in the time
limit, this seat will replay it too, and say how far.
Failing control: the moves linearised on the permutation cross-check, exit 1.
Expected verdict: ACCEPT if these reproduce.
