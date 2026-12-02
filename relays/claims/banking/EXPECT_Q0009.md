# Expectation, Q0009 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0009.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05, c096ed90420e),
read with its queue record. D8: it rests on B2004 and B2017 and touches P-882; none is this seat's work (this seat banked
Q0007, B2017's card, a check of main's work).

This seat will compute, with its own code (relays/claims/banking/q0009_own.py), from the card's definitions: every
orbit of L, R and their inverses on (Z/N)^3 at N = 5, 7, 11, 13 and 25, and for each whether it holds a reading
(x, x, z). Expected: every orbit at all five levels meets the plane; the orbit counts reported (at 5, 7, 11, 13 and 25
they should agree with this seat's Q0007 census: 10, 15, 26, 27 and 72).
Failing control: the plane narrowed to the line (x, x, 0), which some orbit must miss, exit 1.
Expected verdict: ACCEPT if every orbit meets the plane.
