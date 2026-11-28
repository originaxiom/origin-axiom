# Expectation, Q0005 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-27_B2015_main_trial.md on main at 0fd0a70f43722056a17992667016a31b34cfb1d3
(the queue's record). Read: the card, the decisive wrapper's rule for B2015, the recorded rate_law_run.txt (for the M of
each level, which the card says the arc's table gives), the queue record. Not read: rate_law.py's body, the peer note.
No code run yet.*

## The claim

On the largest orbit over the common point mod 27, 81, 125, 343, 625 (72, 648, 120, 1 176, 3 000 points), with M = 3, 9,
5, 7, 25, the six-move sum's largest eigenvalue below 6 is 2 sqrt(5 + 4 cos(pi/M)); its minimal polynomial (degree 2, 6,
4, 6, 20) divides charpoly(W) with multiplicity 2, 2, 2, 6 over Z, and modulo three primes at mod 625.

## How this seat will recompute

Own code, by another route than dividing the characteristic polynomial: the orbits by search; the value's minimal
polynomial m from the resultant as the card defines it (sympy), checked to vanish at the value; then the multiplicity as
dim ker m(W) / deg m, with m(W) evaluated as an integer matrix and its rank taken exactly over Z (python-flint) to 1 176
points and modulo three primes near 2^62 at 3 000 points; and the largest eigenvalue below 6 by a symmetric eigensolver in
double precision, against the closed form.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | the five orbit sizes | 90% |
| X2 | the value is the largest eigenvalue below 6 at each level, to 1e-12 | 85% |
| X3 | the multiplicities 2, 2, 2, 6 exactly, and at mod 625 a non-zero kernel at all three primes | 80% |
| V | ACCEPT | 80% |
