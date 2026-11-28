# Expectation, Q0004 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-27_B2014_main_trial.md on main at 0fd0a70f43722056a17992667016a31b34cfb1d3
(the queue's record). Read: the card, the decisive wrapper's rule for B2014, the recorded walks_run.txt it selects from,
the queue record. Not read: walks.py's body, the peer note. No code run yet.*

## The claim

S1: W+ = L + X + R^-1 and W- = R + L^-1 + X^-1 commute, C W+ C^-1 = W+, W+ + W- is the six-move sum and W- = W+^T, on the
orbit of (3,3,3) mod 27, 81, 243 (72, 648, 5 832 points) and the largest orbit on the leaf k = 5 mod 7 (64 points). S2:
Pi_q W+ Pi_q = 3 w^-q Pi_q sigma Pi_q and Pi_q W- Pi_q = 3 w^q Pi_q sigma Pi_q (both 3 Pi_0 sigma Pi_0 at q = 0), mod 27 and
81. S3: the cusp's leaf mod 27 has 243 residues, all divisible by 3, in orbits of sizes 72, 72, 72, 12, 8, 6, 1; the sisters
(3,3,15) and (3,3,12) are not the orbit of (3,3,3), with kappa = x^2 + y^2 + z^2 - xyz = 108 and 54. On (3,3,15): C fixes
nothing, neutral and charged dimensions 24 and 24, p_neutral(2x)/2^d = S exactly, and x S_(3,3,15) = (x^2 - 9) S_(3,3,3).
S5: fixed-point counts at mod 27 of {0: 310, 3: 890} over the producer's elements, unchanged at mod 3^4 to 3^8.

## How this seat will recompute

Own code: the orbits by breadth-first search; the walks as sparse push-forward matrices; the commutator and the sector
law exactly over Z[w] (as pairs of integer matrices, w^2 = -1 - w), not in floating point; the sectors' characteristic
polynomials exactly over Z with python-flint where the sector matrix is integral, and modulo several primes p = 1 mod 3
for the charged sector. S5 on this seat's own elements: all 216 elements of G_3 by shortest words in C and sigma, and 1 000
random words of its own seed; the counts at mod 27 will differ from the producer's tally, which belongs to its own
elements, and what is banked is that no element's count changes up to mod 3^8 (the orbit mod 6561 by direct search).

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | S1 exactly on the four orbits | 90% |
| X2 | S2 exactly, with W+ on w^-q and W- on w^q | 80% |
| X3 | S3's census and kappa values | 90% |
| X4 | the (3,3,15) halving with nothing left out, and its relation to (3,3,3)'s S | 80% |
| X5 | no fixed-point count changes up the tower on this seat's elements | 80% |
| V | ACCEPT | 75% |
