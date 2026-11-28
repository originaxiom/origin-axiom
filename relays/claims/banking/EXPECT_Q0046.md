# Expectation, Q0046 (banking seat V1, fam1-v1-unset-04), committed before any computation

*2026-11-28. Card: relays/claims/CLAIM_2026-11-28_wlv1_the_levels_the_content_ties.md on chat1/web-seat at
957ed2cb78dd8481a75610ffaeeb770200cddf45 (the queue's record). Read: the card, its recorded decisive output, the queue
record. Not read: card_wlv1.py's body, the copied frame's modules, the peer note. No code run yet.*

## The claim

With frame C's 6Y pairs up (1, -4), down (1, 2), lep (-3, 6) and the unit rule as restated (s and t tie at level N when a
unit k of Z/N carries s's pair to t's, directly or swapped; a sector against itself only swapped; pointwise when k = +-1):
for N = 2 to 420 the whole-level ties fall only at 2, 3, 4, 5, 6, 7, 9, 15, the pointwise ties at 2 to 7 and 9; the primes
with a tie at some power are 2, 3, 5, 7; the multiplets' charge differences are 1, 4, 5, 6, 9, 10 with primes 2, 3, 5;
P1 = 210, P2 = 30, P3 = 10, which disagree (reading R2). The rule finds (k, swapped) = (1, True) at N = 5 for lep against
down, (1, False) at 6 for down against up, (6, True) at 7 for lep against up, (11, True) at 15 for up against itself; and
the four ties' normalised spectra agree on frame C.

## How this seat will recompute

The arithmetic in full with its own code (standard library): the tie table for N = 2 to 420 in both readings, the primes,
the charge differences, P1, P2 and P3, and the units the rule finds for the four tested ties. The spectral agreement
needs frame C's coupling, which the card takes from main's frame code and does not define; it is not recomputed, and the
verdict will be scoped to the arithmetic.

## Expectations

| | expectation | prior |
|---|---|---|
| X1 | the whole-level and pointwise tables as recorded | 85% |
| X2 | primes, differences, P1 = 210, P2 = 30, P3 = 10 | 90% |
| X3 | the four tested ties' units as recorded | 80% |
| V | ACCEPT, scoped to the arithmetic, the spectra named as not recomputed | 70%; RETURN 20% |
